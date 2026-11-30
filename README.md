# Tibeb · a desktop studio for short-form video

**Tibeb** (ጥበብ, "craft") puts the whole job of making a short video in one window: gather the material,
pick sounds and graphics, build animated scenes from templates, and hand the result to an editor or
export it. It runs on your Mac, keeps your media on your disk, and works with an AI assistant without
depending on one.

> Status: MVP (0.2). Prompt a whole video from the **Make** screen with Claude Code or Codex, using your own plan.
> Every screen in the sidebar works in a first version. A signed, double-click installer is not built yet:
> teammates install from source with one script (below).

![Projects](docs/app/projects.png)

## Make a video with the public kit

You can use the guides, skills, presets and original example directly from this repository. No private asset repository is needed.

```sh
./scripts/install.sh --skills-only
cd examples/business-explainer
npm install
npm run render
```

Requires Node 22+, FFmpeg and installed Chrome/Chromium. The starter renders a silent 12-second vertical video with a lit 3D location, illustrative customer maths and a brand ending. Edit its `brief.json` and follow [the full explainer guide](kit/guides/11-build-a-business-explainer.md) to add your own story, voice and sound. The advanced desktop-app setup below is separate from this standalone starter.

See [the public library](kit/ASSET-LIBRARY.md), [bundled skills](kit/guides/10-animation-catalog.md), and [the author’s style-card index](kit/skills/notion-animation-styles/references/index.md). Bring your own or appropriately licensed media; personal Telegram downloads and private reference packs are not published.

## What you can do today

| Screen | What it does |
|---|---|
| **Make** | Prompt a video. Choose Claude Code or Codex (whichever is signed in on this Mac), a project and a starting prompt; the agent plans the sound on a beat grid, builds the picture as code, renders and checks it. Its work streams into a log and the finished video plays in the window. With Claude Code, follow-up notes continue the same conversation. |
| **Guides** | The kit that ships with the app: how to make a video, the beat grid, house style, free picture archives, what costs money, install help, and nine prompt presets to copy. |
| **Projects** | One folder per video. Create a project, see where each one stands (material added, prepared, planned, exported). |
| **Project** | Drop footage, photos, maps, voice, music or references onto the window: they are copied to the inbox, sorted into folders and indexed. The brief sits beside the files. |
| **Narration** | Inside a project: write a script, pick a voice (natural online voices incl. Amharic, or this Mac's offline voice), get the audio plus word timings and marker times for captions and scene timing. |
| **Find real pictures** | Inside a project: search Wikimedia Commons, see each picture's licence, add it with licence, author and source recorded in the project's `CREDITS.md`. |
| **Library** | 350 free-to-use assets generated on your machine: sound effects, music, graphics, animated overlays, transitions, backgrounds, textures, looks and open-licensed typefaces. Search, listen, preview, add to a project's kit. |
| **Create** | 18 video templates (documentary shorts, talking-head scenes, camera-follow maps, routes and graphs, promos, text overlays). Fill in a form (media fields suggest the project's own files, which are linked into the renderer automatically), press Render, the video lands in the project. |
| **Edit** (first version) | A timeline per project (`edit.json`): video, image, text and audio clips on tracks, with a live preview that uses the same renderer as the export. Drag clips to move them, drag the right edge to trim, split at the playhead, add text or project files, change any property in the inspector, undo/redo, autosave, export. Audio clips show their waveform, the music's beats are marked and edits snap to them. Picture clips take a colour look with a strength, exposure, contrast, saturation, temperature and tint, plus one-click auto balance, three colour wheels (shadows, midtones, highlights), a tone curve and a histogram that warns about clipping. Scale, position, opacity, text size and volume can be keyframed. Music can dip automatically while the voice speaks. **Send to editor** exports the edit as layers (cut clips, each text as a transparent overlay, audio stems, looks, an OTIO/FCPXML timeline and a README) for Resolve or any editor. **Open in CapCut** (experimental) writes a real CapCut project with every clip on its own track and editable titles; **Changes from CapCut** reads back what you moved, trimmed, deleted or retyped there and applies it to the edit after you confirm. |
| **Give a picture depth** | In a project, pick a picture and the app splits it into its subject (transparent) and a background with the subject painted out, on this Mac with nothing uploaded. The two layers keep the picture's credit and are what a DeskStory photo scene moves against each other, so a flat picture fills the frame with real depth. |
| **Paper look in Edit** | The first cut of a project starts in the editorial paper look: paper backdrop, pictures as taped cut-outs. Toolbar buttons add a red stamp or a handwritten note; pictures can be taped or polaroid cut-outs with mono, duotone or grain finishes; a narration made in the project can be dropped on the timeline together with its spoken-word captions that change look from line to line. |
| **Record** | Start and stop OBS recordings (screen, camera, voice) and file the result straight into a project. |
| **Assistant** | Also available inside Edit as "Ask Claude": it knows the playhead and the selected clip, edits the timeline file, and the editor shows the change immediately (undo restores the previous version). A conversation with Claude Code about the current project. It reads the brief and files and can use the studio's tools (pictures, narration, captions, kits, hand-off); no shell access from this panel. Uses your own Claude Code sign-in. |
| **Deliver** | Check each export before posting (shape, resolution, loudness about −14 LUFS, peaks, length) and copy the post text with "Edit by Cheri" and the picture credits. |
| **Setup** | Checks everything the studio needs and says how to fix what is missing. Choose your editor: DaVinci Resolve, CapCut or none. |

![Find real pictures](docs/app/project-tools.png)
![Edit](docs/app/edit-clip.png)
![Create](docs/app/create.png)
![Library](docs/app/library.png)

## How it fits together

Tibeb is the front door. Two other projects do the heavy work and stay usable on their own:

```
 Tibeb (this repo)            Electron + React: projects, library, forms, render queue
   ├─ resolve-assist          Python engine: asset library, captions, silence removal, beat analysis,
   │                          grading, OBS recording, DaVinci Resolve bridge, project intake
   └─ motion-studio           Remotion templates: text styles, typefaces, scene kits, camera-follow presets
```

Everything is a plain file in one workspace folder (`~/Documents/resolve-assist` by default):
`projects/<name>/` holds `inbox`, `footage`, `stills`, `maps`, `voice`, `music`, `exports`, a `brief.md`
and a `project.json` index; `library/` holds the assets and their manifest. Nothing is locked inside the app.

## Install for a team

```bash
git clone <this repository>
cd tibeb
./scripts/install.sh --check     # see what is there and what would be done
./scripts/install.sh             # install what is missing (asks for your end credit line)
tibeb app
```

The script sets up a Mac from scratch: Homebrew tools, the engine and template repositories next to this one
(the template repository may require access; point `TIBEB_ENGINE_REPO` / `TIBEB_MOTION_REPO` at your own copies when needed),
Python environments, a `hyperframes-studio` folder, the kit's skills, the asset library, the studio tools for both
agents and the app itself. It is safe to run again and never overwrites a `style.md`. Each person signs in to
their own agent (`claude` then `/login`, or `codex login`).

What ships in [`kit/`](kit/README.md): prompt presets, guides, and the skills `cutroom`, `beat-grid` and
`minimal-talking-head`. Guides and skills by other people are linked, not copied.

## How a Make run works

`src/main/agents.ts` starts the chosen agent in the workspace with an argument list (never a shell string):

- **Claude Code**: print mode with streamed JSON, edits accepted, and the tools a video needs (shell, files,
  skills, the studio's MCP tools), plus access to the HyperFrames folder.
- **Codex**: `codex exec --json` in its workspace-write sandbox with network access for rendering.

Every run gets the same brief: read the project, start with `cutroom`, plan the sound first with `beat-grid`,
build with HyperFrames, copy the result to the project's `exports/`, use nothing paid, verify the file, and end
with a `VIDEO:` line. The app then shows the newest export. A run can read and write the workspace and run
commands on the Mac; the screen says so before the button is pressed.

## Run it

Requirements: macOS, Node 20+, and the two sibling repos set up next to this one
(`../resolve-assist` with its `.venv`, `../motion-studio` with `npm install` done).

```bash
npm install
npm start          # build and open the app
npm test           # path-safety and project-store tests
npm run shots      # save a picture of every screen to docs/app/
node_modules/.bin/electron . --tools-test="App Test"    # narration + picture search through the app
node_modules/.bin/electron . --render-test="App Test"   # one template rendered through the app
node_modules/.bin/electron . --edit-test="App Test"     # first cut, save, reload and export through the editor
node_modules/.bin/electron . --assistant-test="Name"   # one short question through the Assistant (uses your Claude plan)
node_modules/.bin/electron . --live-test="Name"        # Claude changes a title; the open editor must show it (needs a text clip t1)
```

With the launcher from resolve-assist installed, `tibeb app` opens it from anywhere and `tibeb` starts an
assistant session in the workspace.

## Roadmap

![Roadmap](docs/roadmap.png)

| Stage | Contents | State |
|---|---|---|
| M0 Foundations | launcher, library, editor choice, project kits | done |
| M1 Shell | Projects, Library, Setup | done |
| M2 Create | template forms, render into a project | first version |
| M3 Editor | timeline: cut, trim, layers, looks, keyframes | first version |
| M4 Sound | voice, music and SFX tracks, beats, ducking | waveforms, beats, snapping and ducking done |
| M5 Assistant | Claude panel working on the same timeline file | first version: chat with studio tools, also docked in the editor; changes Claude makes to the timeline appear at once and can be undone |
| M6 Hand-off | layered export, CapCut and Resolve, recording | layered export done (OTIO/FCPXML not yet opened in an editor); experimental CapCut project writer and read-back done; recording planned |
| M7 Share | first-run setup, signed build, docs | install script, kit and in-app guides done; signed build planned |
| M8 Make | prompt a video with Claude Code or Codex | first version: agent picker, presets, live log, result player, notes |

Details: [PLAN.md](PLAN.md) for the app and [INTERCHANGE.md](INTERCHANGE.md) for keeping AI and Remotion
work editable in CapCut and other editors.

![Planned editor](docs/mockup-editor.png)

*The editor picture is a design mock-up, not a screenshot.*

## Design rules

- **Local first.** Media never leaves the machine unless a feature says so. Three features go online and say so: the assistant (your requests and what it reads go to Claude), natural narration voices (the script text goes to Microsoft) and the Wikimedia Commons picture search.
- **Files are the database.** Projects and the library are folders with small JSON indexes.
- **The editor is optional.** Finish in the app (planned), or hand off to DaVinci Resolve or CapCut.
- **Do the work once.** Transcripts, cuts, indexes and render settings are saved with the project and reused.
- **Safe by construction.** The page has no system access; it can only call a fixed list of functions,
  every file path is checked to stay inside the workspace, and helper programs are started with
  argument lists, never shell strings.

## Code map

```
src/main/       agents.ts (Claude Code and Codex runs for Make) · kit.ts (presets and guides) · paths.ts (workspace + path guard) · store.ts (projects, library) · engine.ts (engine CLI)
                motion.ts (templates, renders, media linking) · edit.ts (edit.json) · main.ts (window, IPC, media:// protocol) · preload.ts
src/renderer/   App.tsx · SchemaForm.tsx (forms from template schemas) · screens/ (Projects, Project,
                Library, Create, Setup, Make, Guides)
kit/            prompt presets, guides and skills that ship with the app
scripts/        install.sh (team setup; --check to preview)
design/         mock-ups and diagrams, rendered to docs/ with Remotion
```

## Licence

MIT for this repository. The templates and the planned editor are built on
[Remotion](https://www.remotion.dev), which is free for individuals and teams of up to three people and
needs a company licence beyond that.
