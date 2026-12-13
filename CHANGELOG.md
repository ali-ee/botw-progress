# Changelog

## [1.8.0](https://github.com/coenraadhuman/botw-progress/compare/v1.7.1...v1.8.0) (2026-12-13)

### Features

* let other devices add and edit your markers, if you allow it ([e21f268](https://github.com/coenraadhuman/botw-progress/commit/e21f2684e532c9f4b555bd026eb98e9095213ae2))
* rebuild the map data from Settings ([ea31138](https://github.com/coenraadhuman/botw-progress/commit/ea31138cd23a8bf6bc3db774edcaa9f2175ab97a))

## [1.7.1](https://github.com/coenraadhuman/botw-progress/compare/v1.7.0...v1.7.1) (2026-12-13)

### Performance Improvements

* read the save slots only when the game writes them ([6e1faec](https://github.com/coenraadhuman/botw-progress/commit/6e1faece75dc8235a8205d811fa41df169162677))

### Documentation

* testing, commit and screenshot rules in CLAUDE.md ([753eb56](https://github.com/coenraadhuman/botw-progress/commit/753eb56789548443371aa7e438ab90d97f19f5d9))

### Build System

* Python 3.15 and habit-hooks code checks ([f636619](https://github.com/coenraadhuman/botw-progress/commit/f6366192f12c64f4279b6bec4b6c845bafb72205))

### Continuous Integration

* release only after the checks pass ([f224628](https://github.com/coenraadhuman/botw-progress/commit/f224628622889ec7dd3d877c6bf52f4572d60b3b))
* **release:** add package.json and bun.lock for semantic-release with bun ([5ec6609](https://github.com/coenraadhuman/botw-progress/commit/5ec6609db3fdb0b3cb789b02aeb9cd5a6b815e7e))
* **release:** changelog with every commit type, version commit, bun, newer actions ([875cbe9](https://github.com/coenraadhuman/botw-progress/commit/875cbe9b5fcd0331f4e17d14049798a7c86e4b69))
* **release:** commit the version and every commit type with the changelog ([e5ff9a9](https://github.com/coenraadhuman/botw-progress/commit/e5ff9a98539c9c60b941daf10ec0b16c5daa2c6e))
* **release:** pin the conventionalcommits preset to 9, every commit type in the older changelog ([68332a8](https://github.com/coenraadhuman/botw-progress/commit/68332a82b4c4bf3295ed0ffa03955a924f153e51))

## [1.7.0](https://github.com/coenraadhuman/botw-progress/compare/v1.6.0...v1.7.0) (2026-12-13)

### Features

* your own map markers (upstream [#11](https://github.com/coenraadhuman/botw-progress/issues/11)) ([dab91e5](https://github.com/coenraadhuman/botw-progress/commit/dab91e5031c7a7783909936d5ddb667c8c98d5ef))

### Documentation

* new screenshots from the current app ([f4776fb](https://github.com/coenraadhuman/botw-progress/commit/f4776fbe50bba7ee1e6275205cbcd08803b201bf))
* screenshots of the dragons and the target arrow ([c31bb8b](https://github.com/coenraadhuman/botw-progress/commit/c31bb8b1682d3d15244916bb410dd6e054787169))
* short README, topic docs in docs/, fork comparison and changelog ([2049435](https://github.com/coenraadhuman/botw-progress/commit/2049435babeac685beefdbd3e6f204d9875b299f))

### Styles

* format the code with Ruff ([490516c](https://github.com/coenraadhuman/botw-progress/commit/490516c2808932e388c1fcd79805686235445ff0))

### Build System

* lint with Ruff ([ec25e5d](https://github.com/coenraadhuman/botw-progress/commit/ec25e5da9278e5687c160b1d5907467e69fc74a4))
* manage Python, packages with uv and move the modules into a src/botw_progress package ([3d57964](https://github.com/coenraadhuman/botw-progress/commit/3d579644433b70070a9d5caf1a8016ccf47c4627))
* one PyInstaller spec for every system, AppImages and macOS ([6fb280d](https://github.com/coenraadhuman/botw-progress/commit/6fb280d9622394f5aa4126bebe0eb5e9af726c42))
* remove the start scripts in favour of uv run botw-progress ([7d37566](https://github.com/coenraadhuman/botw-progress/commit/7d37566d94d60c4d09356ccc00af071eea60e09b))
* type-check with ty and set up pytest ([cc9479e](https://github.com/coenraadhuman/botw-progress/commit/cc9479e220ff5dfa06c4d90eacf6cc1dc722cc61))

### Continuous Integration

* build macOS on macos-latest and release without a failed experimental build ([f88cf91](https://github.com/coenraadhuman/botw-progress/commit/f88cf912c9b266cb6f37090ec78598c95a2425c0))
* **release:** keep CHANGELOG.md with semantic-release ([8869cfe](https://github.com/coenraadhuman/botw-progress/commit/8869cfedf21c19deb48c4b607980d4a6f9317e51))

## [1.6.0](https://github.com/coenraadhuman/botw-progress/compare/v1.5.0...v1.6.0) (2026-12-13)

### Features

* **map:** dragons, their routes and the parts they drop, from the game files ([edd51b6](https://github.com/coenraadhuman/botw-progress/commit/edd51b665888ae0d72b4615a1c219189a5f69f53))

## [1.5.0](https://github.com/coenraadhuman/botw-progress/compare/v1.4.0...v1.5.0) (2026-12-13)

### Features

* **map:** target arrow and teleport while the game is live ([dd05008](https://github.com/coenraadhuman/botw-progress/commit/dd050081de8aae299c4d37ef849cbf9a6928a607))

## [1.4.0](https://github.com/coenraadhuman/botw-progress/compare/v1.3.0...v1.4.0) (2026-12-13)

### Features

* **quests:** hidden quest goals, where the game sets a step's progress ([3b32735](https://github.com/coenraadhuman/botw-progress/commit/3b32735b85d0c1d05353279e249d4a04a7e499a3))

## [1.3.0](https://github.com/coenraadhuman/botw-progress/compare/v1.2.0...v1.3.0) (2026-12-13)

### Features

* **map:** chest, shrine and Hinox hints, Stables, Goddess Statues and cooking pots from the game files ([48c1ac4](https://github.com/coenraadhuman/botw-progress/commit/48c1ac44a621d1c4c5cc2647e64abb104a9327fb))

## [1.2.0](https://github.com/coenraadhuman/botw-progress/compare/v1.1.0...v1.2.0) (2026-12-13)

### Features

* **map:** Captured Memories, Zora monuments, Tech Labs, Malanya and moving-light loops from the game files ([fa10c55](https://github.com/coenraadhuman/botw-progress/commit/fa10c5563489d61693659d83a0f7fe4d3dbc4790))

## [1.1.0](https://github.com/coenraadhuman/botw-progress/compare/v1.0.0...v1.1.0) (2026-12-13)

### Features

* **map:** game map region names; start the game without the app's temporary folder ([9847b5b](https://github.com/coenraadhuman/botw-progress/commit/9847b5bd9dcfdd66f891bafeca19ff2092c2f4f1))

### Documentation

* CLAUDE.md with the rule that all game data is extracted from the game files ([cca0084](https://github.com/coenraadhuman/botw-progress/commit/cca0084b1ffdddbedbec814ea0cb9a452498deee))

## [1.0.0](https://github.com/coenraadhuman/botw-progress/compare/v0.4.1...v1.0.0) (2026-12-13)

### Features

* **map:** show the game's 3000 px map tiles and zoom to 5 ([ed36cd0](https://github.com/coenraadhuman/botw-progress/commit/ed36cd0698f14f824d9a89fe40f1185e166e1940))

### Continuous Integration

* release with semantic-release from conventional commits ([6b0f0d9](https://github.com/coenraadhuman/botw-progress/commit/6b0f0d91b0f79a9312b4f137b2aa7f42e64fff0e))

## 0.4.1 and before: upstream

Versions 0.1.0 to 0.4.1 are [phatnguyen-v1/botw-progress](https://github.com/phatnguyen-v1/botw-progress/releases),
which this fork starts from:

- **0.4.1** (2026-12-02): faster map, every collectible marker drawn on one canvas.
- **0.4.0** (2026-12-01): stacked markers, portable mode, place names, mini map, Korok puzzle types.
- **0.3.1** (2026-11-13): map tiles sent as `image/webp`.
- **0.3.0** (2026-11-12): Outfits tab.
- **0.2.0** (2026-11-12): live position from Savage Wind's control port, ▶ Play, follow Link.
- **0.1.0** (2026-11-11): first version: map, collectibles, quests, spoiler-free mode, phone view.
