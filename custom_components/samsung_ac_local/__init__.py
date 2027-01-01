"""
Samsung AC Local integration.

Controls Samsung OCF air conditioners locally via DTLS/CoAP,
bypassing the Samsung SmartThings cloud.
"""

from typing import TYPE_CHECKING

from homeassistant.const import Platform
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import device_registry as dr

from .api import SamsungACClient, SamsungACConnectionError
from .cert import CERT_PEM, KEY_PEM
from .config_flow import CONF_HOST, CONF_POLL_INTERVAL, CONF_PORT
from .const import CONF_DEVICE_ID, DOMAIN, LOGGER
from .coordinator import DEFAULT_POLL_INTERVAL, SamsungACCoordinator
from .data import SamsungACConfigEntry, SamsungACData

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.core import HomeAssistant

    from .api import DeviceInfo

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.CLIMATE,
    Platform.SENSOR,
    Platform.SWITCH,
]


async def async_setup_entry(hass: HomeAssistant, entry: SamsungACConfigEntry) -> bool:
    """
    Set up Samsung AC Local from a config entry.

    Establishes the DTLS connection using the bundled certificate,
    fetches device info, and starts the polling coordinator.
    """
    host = entry.data[CONF_HOST]
    port = (
        entry.options.get(CONF_PORT)
        if CONF_PORT in entry.options
        else entry.data.get(CONF_PORT)
    )
    client = SamsungACClient(host, CERT_PEM, KEY_PEM, port=port)
    try:
        await hass.async_add_executor_job(client.connect)
        device_info = await hass.async_add_executor_job(client.get_device_info)
    except SamsungACConnectionError as err:
        await hass.async_add_executor_job(client.disconnect)
        msg = f"Failed to connect to Samsung AC at {host}"
        raise ConfigEntryNotReady(msg) from err

    device_id = _resolve_device_id(hass, entry, device_info)
    if device_id is None:
        await hass.async_add_executor_job(client.disconnect)
        msg = f"Could not read the MAC address of the Samsung AC at {host}"
        raise ConfigEntryNotReady(msg)
    if CONF_DEVICE_ID not in entry.data:
        hass.config_entries.async_update_entry(
            entry, data={**entry.data, CONF_DEVICE_ID: device_id}
        )

    poll_interval = entry.options.get(CONF_POLL_INTERVAL, DEFAULT_POLL_INTERVAL)
    coordinator = SamsungACCoordinator(hass, client, poll_interval)
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = SamsungACData(
        client=client,
        coordinator=coordinator,
        device_info=device_info,
        device_id=device_id,
    )

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_async_options_updated))

    return True


def _resolve_device_id(
    hass: HomeAssistant, entry: SamsungACConfigEntry, device_info: DeviceInfo
) -> str | None:
    """
    Return the unit's device ID, or None when it cannot be decided yet.

    The ID is decided once and then read from the entry: choosing it again
    after a failed MAC read would register the unit a second time.
    """
    if stored := entry.data.get(CONF_DEVICE_ID):
        return stored

    host = entry.data[CONF_HOST]
    # Entries from before the ID was stored: keep the ID they registered. A
    # MAC wins over the host, which a failed read may have added later.
    registered = {
        identifier[1]
        for device in dr.async_entries_for_config_entry(
            dr.async_get(hass), entry.entry_id
        )
        for identifier in device.identifiers
        if identifier[0] == DOMAIN
    }
    if registered:
        return next((i for i in sorted(registered) if i != host), host)

    if device_info.mac_wifi:
        return device_info.mac_wifi
    if device_info.wireless_info_answered:
        return host
    return None


async def async_remove_config_entry_device(
    _hass: HomeAssistant, entry: SamsungACConfigEntry, device: dr.DeviceEntry
) -> bool:
    """Let the user delete a leftover duplicate, but not the unit itself."""
    device_id = entry.data.get(CONF_DEVICE_ID)
    return device_id is not None and (DOMAIN, device_id) not in device.identifiers


async def async_unload_entry(hass: HomeAssistant, entry: SamsungACConfigEntry) -> bool:
    """Unload a config entry and disconnect from the AC."""
    unloaded = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unloaded:
        await hass.async_add_executor_job(entry.runtime_data.client.disconnect)

    return unloaded


async def _async_options_updated(
    hass: HomeAssistant, entry: SamsungACConfigEntry
) -> None:
    """Reload the integration when options change."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_migrate_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """
    Migrate config entry to a new version.

    v1 -> v2: Removed cert_path and key_path (now using bundled certificate).
    """
    if entry.version == 1:
        LOGGER.debug("Migrating config entry from version 1 to 2")
        new_data = {CONF_HOST: entry.data[CONF_HOST]}
        hass.config_entries.async_update_entry(entry, data=new_data, version=2)

    return True
