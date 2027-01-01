# Plan: stable device ID

Builds [the spec](../specs/2027-01-01-stable-device-id.md). Test first in each task.

## Task 1: Tell a failed read from a missing MAC

Review: yes

- `tests/test_api.py`: spec test 5.
- `api.py`: add `wireless_info_answered: bool = False` to `DeviceInfo`, and set it in `get_device_info()`. `_get()` keeps its signature for its other callers.

## Task 2: Decide and store the device ID

Review: yes

- `tests/test_init.py` (new): spec tests 1 to 4, 6 and 7, through a real config entry setup with a mocked client.
- `tests/conftest.py`: the `DeviceInfo` fixture sets the new flag.
- `const.py`: `CONF_DEVICE_ID = "device_id"`.
- `data.py`: `device_id: str` on `SamsungACData`.
- `__init__.py`: the helper, the write to `entry.data` before the update listener is added (so it does not trigger a reload), and the disconnect before `ConfigEntryNotReady`.
- `__init__.py`: `async_remove_config_entry_device`.
- `climate.py`, `sensor.py`, `binary_sensor.py`, `switch.py`, `button.py`: use `data.device_id`.

## Task 3: Docs

Review: no

- `decisions.md`: D8, the device ID is decided once and stored, and why.
- `domain-language.md`: a row for "Device ID", and the stored ID in "Config entry".
- `architecture.md`: the config entry row in "Where data lives" gains the device ID (a MAC, which stays inside the user's Home Assistant).

## Finish

1. `scripts/check` passes.
2. `full-reviewer` reads the branch until it is ready.
3. The PR `fix: keep one device ID per unit when the MAC read fails` is marked ready.
4. After the release is installed: restart Home Assistant and confirm that no new device appears and that the leftover device can be deleted.
