# Build a business explainer

Start with the included, original example. It does not require access to another Tibeb repository or a paid generation service.

```sh
cd examples/business-explainer
npm install
npm run still
npm run render
```

Install Node 22+, FFmpeg and Chrome first. The example is a silent 12-second, 1080×1920 video: a 3D location scene, an illustrative conversion funnel and a brand ending. Edit `brief.json` to change the business, colours, offer and assumptions. `scene.js` is the editable scene; `render.mjs` draws each frame with headless Chrome and encodes it with FFmpeg.

## Turn it into your own film

Write a story first. A useful order is: the customer’s problem, how discovery works, why clear information matters, a worked example, and one specific offer. Use your real logo and screenshots where they explain the service. Show source material with context; an invented demonstration is not a completed client project.

Record the voice with natural pauses. Use word timestamps for captions and reveals, then lengthen scenes around the narration. One or two words at a time can work well on a phone; use a crisp outline for contrast and keep them away from platform controls. Do not stretch every sentence to an identical pace.

Use arithmetic as an explanation, not a promise. Keep all assumptions visible: visitors × enquiry rate × close rate. Add average purchase only when appropriate and distinguish gross sales from profit. Track actual calls, enquiries and paying customers after launch.

Choose sound for the action: a click for a press, a paper sound for a print, a restrained impact for a number landing. Music and footage must come from your own or appropriately licensed sources. The public starter does not include downloaded reference packs.

## Choose a skill

- `business-explainer`: story, claims, captions and offers.
- `threejs-*`: geometry, materials, lights and animation.
- `map-animation`, `chart-animation`, `diagram-animation`: specific explanatory scenes.
- `animation-principles`, `shot-composition`: timing and composition.
- `notion-animation-styles`: links to the author’s sixty public style cards.

Install just the bundled public skills with `./scripts/install.sh --skills-only`. The desktop app’s full installer remains available separately; advanced app/template features may require the documented engine repositories. The starter above is independent of those features.
