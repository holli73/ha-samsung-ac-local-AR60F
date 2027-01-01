# Stable device ID

Serves **R11** in [`requirements.md`](../../requirements.md), added with this spec.

## Problem

Every entity and the device take their identity from `device_info.mac_wifi or client.host`. The MAC is read once per setup. When that one read fails, setup continues with the host as identity. Home Assistant then registers a second device with a full second set of entities, and the real entities become unavailable. The next setup that reads the MAC swaps them back and leaves the second set unavailable for good.

Seen on a unit with a weak Wi-Fi link: one failed read, 29 duplicate entities.

## Cause

`SamsungACClient._get()` returns `None` both when a read fails (timeout, lost connection) and when the unit does not serve the resource (`4.04`). Setup cannot tell "no MAC right now" from "this unit has no MAC".

## Design

The **device ID** is decided once per config entry and stored in `entry.data["device_id"]`. Setup picks it in this order:

| Situation | Device ID | Stored |
|---|---|---|
| The entry has a stored device ID | The stored one | Already |
| The entry already has a registered device | That device's ID; with several, the MAC rather than the host | Yes |
| The unit reports its Wi-Fi MAC | The MAC | Yes |
| The unit answered and has no MAC (`4.04`, or a reply without the field) | The host | Yes |
| The read failed (no answer, no usable payload, or any other error code) | None: setup raises `ConfigEntryNotReady` and Home Assistant retries | No |

- `DeviceInfo` gets a flag that says whether the unit answered the wireless info read. `api.py` sets it, so CoAP codes stay inside the client.
- One helper picks the device ID in `async_setup_entry`. `SamsungACData` carries it, and all five platforms use it in place of their own `mac_wifi or host`.
- When setup gives up, it closes the DTLS session first, because a unit is assumed to allow only one (C2).

## Existing installs

- No migration and no entry version bump. The first setup after the update finds no stored ID and takes the one already registered, whatever this read returns.
- IDs keep their present format, so entity IDs, names and history stay.
- A unit registered only under its host keeps the host-based ID, also when it reports a MAC later.
- Duplicates left by earlier versions are not deleted automatically, in line with D3. Home Assistant offers no delete for them today, because the integration does not say which devices may go. `async_remove_config_entry_device` allows it for every device of the entry except the one with the stored device ID, so the user deletes the leftover device, with its entities, in one step.

## Out of scope

- Setup stops without a retry on a raw `OSError`, such as a failed hostname lookup.
- `get_status()` hides a lost connection, so entities turn unknown instead of unavailable.

Both are separate bugs with their own behaviour change.

## Tests

1. MAC reported: the MAC is the device ID and is stored.
2. Stored ID, read fails: same entity unique IDs, no new device.
3. No stored ID, read fails: the entry is in `SETUP_RETRY`, nothing is registered, and the client is disconnected.
4. No stored ID, unit answers without a MAC: the host is the device ID and is stored.
5. Client: the flag is true for `2.05` and `4.04`, and false for a timeout and `5.00`.
6. A leftover device can be removed; the unit's own device cannot, and none can while no device ID is stored.
7. Existing installs without a stored ID: MAC and host devices registered gives the MAC, and only a host device gives the host, whatever the read returns.
