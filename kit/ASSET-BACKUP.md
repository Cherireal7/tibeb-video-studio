# Tibeb animation and asset backup

Updated 2026-11-30. Public animation skills remain in `kit/skills/`; reusable presets are in `kit/presets/`. The complete installed skill library, personal references and Telegram asset packs are backed up in the private companion repository [tibeb-studio-assets](https://github.com/Cherireal7/tibeb-studio-assets).

The snapshot includes original inspiration videos (including the numbered Animation Style Guides), contact sheets, harvested SFX, supplied premium sound/music reference, library music and sound palettes, downloaded skill archives, supplied visual asset packs, and animation project source code.

## Restore the private media

Sign into GitHub with an account that can read the private companion. Run:

```sh
gh release download snapshot-2026-11-30 --repo Cherireal7/tibeb-studio-assets --dir kit/extras/downloads
```

Verify archive SHA-256 values against `kit/studio-assets.json`. Extract the library archive into your resolve-assist workspace; its top-level folder is `library/`. Extract the downloads archive into `kit/extras/` to keep originals together. Clone the private repository to restore its `skills/` directory and supporting recipes; the existing installer accepts them under `kit/extras/skills/`. Existing local files and styles should be backed up before replacement.

Full file provenance and hashes are in the private repository; account paths are not published here. Public repository clones intentionally do not contain the private media bytes.

The skill library now includes `notion-animation-styles`: all 60 cards from Shaan Johari’s page, saved with attribution on 2026-11-30.
