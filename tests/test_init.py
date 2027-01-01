"""Tests for the config entry setup and the device ID it decides."""

from unittest.mock import MagicMock, patch

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.samsung_ac_local import async_remove_config_entry_device
from custom_components.samsung_ac_local.api import DeviceInfo
from custom_components.samsung_ac_local.const import CONF_DEVICE_ID, DOMAIN

HOST = "192.168.1.100"
MAC = "AA:BB:CC:DD:EE:FF"


async def _setup(
    hass: HomeAssistant, client: MagicMock, device_id: str | None = None
) -> MockConfigEntry:
    """Set up an entry, optionally with a device ID stored by an earlier setup."""
    data = {"host": HOST}
    if device_id is not None:
        data[CONF_DEVICE_ID] = device_id
    entry = MockConfigEntry(domain=DOMAIN, data=data, version=2)
    entry.add_to_hass(hass)
    with patch("custom_components.samsung_ac_local.SamsungACClient") as mock_cls:
        mock_cls.return_value = client
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
    return entry


def _identifiers(hass: HomeAssistant, entry: MockConfigEntry) -> list[set]:
    """Return the identifiers of every device of the entry."""
    devices = dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)
    return [device.identifiers for device in devices]


def _unique_ids(hass: HomeAssistant, entry: MockConfigEntry) -> set[str]:
    """Return the unique IDs of every entity of the entry."""
    entities = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
    return {entity.unique_id for entity in entities}


async def test_mac_is_stored_as_device_id(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """The reported MAC becomes the device ID and is stored."""
    entry = await _setup(hass, mock_client)

    assert entry.state is ConfigEntryState.LOADED
    assert entry.data[CONF_DEVICE_ID] == MAC
    assert _identifiers(hass, entry) == [{(DOMAIN, MAC)}]


async def test_failed_read_after_restart_keeps_entities(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """A failed MAC read on a later setup adds no second device or entity."""
    entry = await _setup(hass, mock_client)
    before = _unique_ids(hass, entry)
    assert before

    mock_client.get_device_info.return_value = DeviceInfo()
    with patch(
        "custom_components.samsung_ac_local.SamsungACClient", return_value=mock_client
    ):
        await hass.config_entries.async_reload(entry.entry_id)
        await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.LOADED
    assert _unique_ids(hass, entry) == before
    assert _identifiers(hass, entry) == [{(DOMAIN, MAC)}]


async def test_failed_read_without_stored_id_retries(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """Setup retries, registers nothing and frees the DTLS session."""
    mock_client.get_device_info.return_value = DeviceInfo()
    entry = await _setup(hass, mock_client)

    assert entry.state is ConfigEntryState.SETUP_RETRY
    assert CONF_DEVICE_ID not in entry.data
    assert _identifiers(hass, entry) == []
    assert _unique_ids(hass, entry) == set()
    mock_client.disconnect.assert_called_once()


async def test_unit_without_mac_uses_host(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """A unit that answers without a MAC gets the host as its device ID."""
    mock_client.get_device_info.return_value = DeviceInfo(wireless_info_answered=True)
    entry = await _setup(hass, mock_client)

    assert entry.state is ConfigEntryState.LOADED
    assert entry.data[CONF_DEVICE_ID] == HOST
    assert _identifiers(hass, entry) == [{(DOMAIN, HOST)}]


async def test_only_leftover_device_can_be_removed(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """A duplicate left by an earlier version is removable, the unit is not."""
    entry = await _setup(hass, mock_client)
    registry = dr.async_get(hass)
    (unit,) = dr.async_entries_for_config_entry(registry, entry.entry_id)
    leftover = registry.async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={(DOMAIN, HOST)}
    )

    assert await async_remove_config_entry_device(hass, entry, leftover)
    assert not await async_remove_config_entry_device(hass, entry, unit)


async def test_no_device_removable_without_stored_id(
    hass: HomeAssistant, mock_client: MagicMock
) -> None:
    """Before the device ID is known, no device can be told to be a leftover."""
    mock_client.get_device_info.return_value = DeviceInfo()
    entry = await _setup(hass, mock_client)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={(DOMAIN, HOST)}
    )

    assert not await async_remove_config_entry_device(hass, entry, device)
