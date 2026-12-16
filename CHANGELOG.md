# Changelog

## [1.5.1](https://github.com/holli73/ha-samsung-ac-local-AR60F/compare/v1.5.0...v1.5.1) (2026-12-16)


### Bug Fixes

* show 0 W for the standby step while a unit is off ([5406226](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/5406226))

## [1.5.0](https://github.com/holli73/ha-samsung-ac-local-AR60F/compare/v1.4.0...v1.5.0) (2026-12-16)


### Features

* support 2025 WindFree AR60F units: room temperature from `temperatures/vs/0`, power sensor from `instantaneousPower`, status polling via the `device/0` collection ([f2a47fc](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/f2a47fc))
* rename to Samsung AC Local holli to tell the fork apart ([58bfb29](https://github.com/holli73/ha-samsung-ac-local-AR60F/commit/58bfb29))

## [1.4.0](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.3.1...v1.4.0) (2026-12-10)


### Features

* create entities only for what the unit reports ([#20](https://github.com/thomas3650/ha-samsung-ac-local/issues/20)) ([83fba5a](https://github.com/thomas3650/ha-samsung-ac-local/commit/83fba5a582a79d0fd4f287458a3af5adcf0a7e91))

## [1.3.1](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.3.0...v1.3.1) (2026-12-10)


### Bug Fixes

* follow block-wise /oic/res replies in DTLS port discovery ([#16](https://github.com/thomas3650/ha-samsung-ac-local/issues/16)) ([72a9522](https://github.com/thomas3650/ha-samsung-ac-local/commit/72a95226196e3cbb695764ee7d612fb88cf86dae))

## [1.3.0](https://github.com/thomas3650/ha-samsung-ac-local/compare/v1.2.0...v1.3.0) (2026-12-10)


### Features

* add DTLS port auto-discovery, compat fixes, and repo standards ([#3](https://github.com/thomas3650/ha-samsung-ac-local/issues/3)) ([4784f8a](https://github.com/thomas3650/ha-samsung-ac-local/commit/4784f8aa3ddcba98b1274cdc775b74bbeb45ee73))
