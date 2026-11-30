# Public animation library

The shareable toolkit lives in this Tibeb repository. A separate asset repository is not required.

- `skills/`: the studio workflows, sixteen attributed MIT animation skills, an original business-explainer skill, and a Notion style-discovery skill.
- `presets/motion-studio/`: template schemas, formats, looks and overlay recipes. These are definitions; they do not make the separate template renderer available.
- `guides/`: production lessons for scripts, narration, captions, sound, maps and 3D.
- `../examples/business-explainer/`: an original runnable 3D and conversion-funnel example with fictional branding. It renders without the private template engine.
- `studio-assets.json`: an index of the public material.

## Bring your own media

Personal recordings, downloaded Telegram packs, harvested sounds and third-party guides without redistribution permission are not included. Use your own material or material whose licence permits your intended use. The example uses procedural geometry, system fonts and invented business details, so no reference pack is required.

The original Notion style recipes remain available from their author; the public skill includes a source index, not private reference files. Optional material you obtain separately can stay in the git-ignored `kit/extras/` folder.

## Start here

Run `./scripts/install.sh --skills-only` to install just the public skills without cloning the app’s sibling engine repositories. Then follow [Build a business explainer](guides/11-build-a-business-explainer.md).
