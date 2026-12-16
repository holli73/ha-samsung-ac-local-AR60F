# Notes

Working inbox for unsettled notes and renewal dates.

## Dates to renew

| Item | Renewal date |
|---|---|
| Interaction limits (`collaborators_only`, 6 months) | 2027-06-10 |

## Protocol observations (AR60F, TP1X Wi-Fi module)

- `temperature/current/0` returns 4.04; the room temperature is `current` in the first item of `temperatures/vs/0`.
- `humidity/vs/0` can answer 5.00 when read on its own, while the same rep is served inside `device/0`.
- `device/0` is a collection with the rep of nearly every resource (not `rm/wifi/vs/0`); the reply spans several Block2 blocks. Status polling reads it first and falls back to one GET per resource.
- `energy/consumption/vs/0` sends `instantaneousPower` only while the compressor runs. It is labelled W but counts in 10 W steps: raw 57-77 while an external meter showed 610 W and the energy counter rose by about 607 W on average.
- A switched-off unit reports `instantaneousPower` 1 (one 10 W step) while its real standby is about 3-4 W (five units: 50 W reported, 18 W on the meter). The integration shows 0 W for raw values up to 1 while the unit is off.
