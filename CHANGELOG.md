# Changelog

## [1.6.0](https://github.com/holli73/ha-samsung-ac-local-AR60F/compare/v1.5.1...v1.6.0) (2027-01-01)


### Features

* merge the parent repository up to its release 1.4.3 (requires Home Assistant 2026.11): reconnect after timeouts, tolerate packet loss, show an unreachable unit as unavailable, correct the outdoor temperature, remove the AI temperature sensor


### Bug Fixes

* keep one device ID per unit when the MAC read fails ([f645ab2](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/f645ab2), [05ce303](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/05ce303))
* allow deleting a leftover duplicate device ([f645ab2](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/f645ab2))

## [1.5.1](https://github.com/holli73/ha-samsung-ac-local-AR60F/compare/v1.5.0...v1.5.1) (2026-12-16)


### Bug Fixes

* show 0 W for the standby step while a unit is off ([5406226](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/5406226))

## [1.5.0](https://github.com/holli73/ha-samsung-ac-local-AR60F/compare/v1.4.0...v1.5.0) (2026-12-16)


### Features

* support 2025 WindFree AR60F units: room temperature from `temperatures/vs/0`, power sensor from `instantaneousPower`, status polling via the `device/0` collection ([f2a47fc](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/f2a47fc))
* rename to Samsung AC Local holli to tell the fork apart ([58bfb29](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/58bfb29))

## [1.4.3](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.4.2...v1.4.3) (2026-12-27)


### Bug Fixes

* correct outdoor temperature and remove AI temperature sensor ([#32](https://github.com/thomas3650/ha-samsung-ac-local/issues/32)) ([e1c67af](https://github.com/thomas3650/ha-samsung-ac-local/commit/e1c67af3174be893460d4c82ef93e2e2fabec988)), closes [#31](https://github.com/thomas3650/ha-samsung-ac-local/issues/31)

## [1.4.2](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.4.1...v1.4.2) (2026-12-27)


### Bug Fixes

* tolerate transient UDP packet loss and brief drops ([#28](https://github.com/thomas3650/ha-samsung-ac-local/issues/28)) ([0d4f0fa](https://github.com/thomas3650/ha-samsung-ac-local/commit/0d4f0faca2b21f2d329ff7fdea92603e777f2e7e))
* use native climate temperature attributes (requires Home Assistant 2026.11) ([#30](https://github.com/thomas3650/ha-samsung-ac-local/issues/30)) ([6cd008b](https://github.com/thomas3650/ha-samsung-ac-local/commit/6cd008b1e5a661e33ab68cfe5ec2976776eca97c))

## [1.4.1](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.4.0...v1.4.1) (2026-12-18)


### Bug Fixes

* recover stale DTLS session on timeouts and mark entities unavailable ([#25](https://github.com/thomas3650/ha-samsung-ac-local/issues/25)) ([0441875](https://github.com/thomas3650/ha-samsung-ac-local/commit/0441875d0dafd50f01195c957ddf308c87350cc1))

## [1.4.0](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.3.1...v1.4.0) (2026-12-10)


### Features

* create entities only for what the unit reports ([#20](https://github.com/thomas3650/ha-samsung-ac-local/issues/20)) ([83fba5a](https://github.com/thomas3650/ha-samsung-ac-local/commit/83fba5a582a79d0fd4f287458a3af5adcf0a7e91))

## [1.3.1](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.3.0...v1.3.1) (2026-12-10)


### Bug Fixes

* follow block-wise /oic/res replies in DTLS port discovery ([#16](https://github.com/thomas3650/ha-samsung-ac-local/issues/16)) ([72a9522](https://github.com/thomas3650/ha-samsung-ac-local/commit/72a95226196e3cbb695764ee7d612fb88cf86dae))

## [1.3.0](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.2.0...v1.3.0) (2026-12-10)


### Features

* add DTLS port auto-discovery, compat fixes, and repo standards ([#3](https://github.com/thomas3650/ha-samsung-ac-local/issues/3)) ([4784f8a](https://github.com/thomas3650/ha-samsung-ac-local/commit/4784f8aa3ddcba98b1274cdc775b74bbeb45ee73))
