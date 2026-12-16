# Changelog

## [0.6.2](https://github.com/snakemake/snakemake-storage-plugin-rucio/compare/v0.6.1...v0.6.2) (2026-12-16)


### Documentation

* add AI policy and link it from the agent instructions ([#26](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/26)) ([b8694f9](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/b8694f968ddee69546dff1dc4303349c1b814cb5))

## [0.6.1](https://github.com/snakemake/snakemake-storage-plugin-rucio/compare/v0.6.0...v0.6.1) (2026-12-11)


### Bug Fixes

* cast CLI setting strings back to the Rucio client's types ([#22](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/22)) ([f41ad7a](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/f41ad7a1b4304f948661573b37be051512cffda5))
* interpret Rucio updated_at as UTC when building the inventory ([#24](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/24)) ([541310b](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/541310b6b4d86ac0c4637797f8ed9e14c809cf2a))
* make cache_scope=False work for files that have not yet been uploaded ([#8](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/8)) ([cd1e556](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/cd1e55628a5de2849040e793bf49e1d376872117))


### Documentation

* add agent instructions and document the XRootD test dependency ([#25](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/25)) ([611bfaa](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/611bfaa207bec9e1d97fb30511f8cb9d71d415e4))

## [0.6.0](https://github.com/snakemake/snakemake-storage-plugin-rucio/compare/v0.5.3...v0.6.0) (2026-07-24)


### Features

* rewrite forbidden characters in paths ([3d39e84](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/3d39e84b19ca329dc5301a2a88c465659aa30976))

## [0.5.3](https://github.com/snakemake/snakemake-storage-plugin-rucio/compare/v0.5.2...v0.5.3) (2026-07-09)


### Documentation

* update Zenodo badge ([#9](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/9)) ([d6937a4](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/d6937a42ab48dee0b5e60d6b388f98fa7556500d))

## [0.5.2](https://github.com/snakemake/snakemake-storage-plugin-rucio/compare/v0.5.1...v0.5.2) (2026-07-09)


### Bug Fixes

* Specify the plugin for get_metadata_bulk because it defaults to JSON and then the "updated_at" item is missing ([#5](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/5)) ([728291b](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/728291bc199ff756723b9ab8b6048938e07172b8))


### Documentation

* Add Dmitry Kalinkin as an author ([#7](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/7)) ([147b266](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/147b2667e0cba3699a76b029a1dcc44d14b09b11))
* Update repo URLs ([#3](https://github.com/snakemake/snakemake-storage-plugin-rucio/issues/3)) ([e6f129e](https://github.com/snakemake/snakemake-storage-plugin-rucio/commit/e6f129ec711c7fc97818005941f89dad7582d377))

## [0.5.1](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.5.0...v0.5.1) (2026-06-17)


### Bug Fixes

* correct mtime to treat rucio timestamp as utc ([#48](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/48)) ([67bec3b](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/67bec3ba363b6985186b5d16a8aa2298d729be3b))

## [0.5.0](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.4.3...v0.5.0) (2026-03-11)


### Features

* make store_object no-op if the file is already uploaded ([#45](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/45)) ([f24f243](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/f24f243fbde00c4c15c49b7e3a72a91a80d8381f))

## [0.4.3](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.4.2...v0.4.3) (2026-03-02)


### Bug Fixes

* upload under self.file did instead of letting it use local_path() basename ([#43](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/43)) ([d6b26f1](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/d6b26f15bad10ab5e5812923cfac1f2b6121f120))

## [0.4.2](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.4.1...v0.4.2) (2026-02-25)


### Bug Fixes

* reduce dependency from the full rucio to rucio-clients ([#37](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/37)) ([7dce8be](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/7dce8be3511f3437f0fffb88e864955a542c1092))

## [0.4.1](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.4.0...v0.4.1) (2025-06-20)


### Documentation

* improve documentation ([#35](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/35)) ([78dc304](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/78dc30445cfaa32ec2f264047ebcfe15b91876ff))

## [0.4.0](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.3.1...v0.4.0) (2025-06-19)


### Features

* attach to dataset on upload ([#33](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/33)) ([485111a](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/485111a6186844062c3582156fabf2bc0cd54948))


### Documentation

* add Codecov badge ([de06a42](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/de06a42989829219c470773a35b5f1a5166e8a4b))

## [0.3.1](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.3.0...v0.3.1) (2025-06-17)


### Bug Fixes

* accept streaming URLs as valid queries ([#25](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/25)) ([741d3a9](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/741d3a9fc0e818f372d147eea00f05ac614b2835))

## [0.3.0](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.2.0...v0.3.0) (2025-06-13)


### Features

* improved path parsing ([#21](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/21)) ([3cdcd80](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/3cdcd802bfcc83d470ac8f59604cbfdfe02f35aa))

## [0.2.0](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.1.1...v0.2.0) (2025-06-13)


### Features

* add support for streaming / only getting the URL with retrieve=False ([#16](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/16)) ([7048f40](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/7048f4023c870ff39af84ebd9dc5de05f491bc60))


### Documentation

* add developer documentation ([#14](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/14)) ([e60c511](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/e60c511b359183ee519e9163d4a1c18267cb4d0c))
* Improve documentation ([#12](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/12)) ([7a2f2fc](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/7a2f2fc58828ccf6309974e2ff2f52c019137b98))

## [0.1.1](https://github.com/bouweandela/snakemake-storage-plugin-rucio/compare/v0.1.0...v0.1.1) (2025-02-24)


### Bug Fixes

* Propagate Snakemake logger to Rucio ([#9](https://github.com/bouweandela/snakemake-storage-plugin-rucio/issues/9)) ([9a47207](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/9a47207e8cb80fcd291fcf0fa6c5d22a05e8d328))


### Documentation

* update readme ([ccf0b55](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/ccf0b552c7d85b9e6ece124bdbf9598dc65e862a))

## 0.1.0 (2025-02-21)


### Features

* Initial release ([c06a146](https://github.com/bouweandela/snakemake-storage-plugin-rucio/commit/c06a1466e8bdb37c72a8079bb8fccedddf84bbf6))
