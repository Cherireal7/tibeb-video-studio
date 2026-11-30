# Business explainer starter

An original, silent 12-second vertical example: a lit 3D business district, an illustrative enquiry funnel, and a brand ending. No private repositories, footage, fonts or paid APIs are required. The streets are fictional; the numbers are assumptions, not customer acquisition promises.

Requires Node 22+, FFmpeg and installed Chrome/Chromium.

```sh
cd examples/business-explainer
npm install
npm run still                 # checks the funnel at 8 seconds
npm run render                # writes out/video.mp4
```

Set `CHROME_PATH` if Chrome is installed elsewhere. Edit `brief.json` to change the fictional brand, colours, website, offer and conversion assumptions. `scene.js` contains the original editable illustration and 3D source; `render.mjs` renders exactly 360 frames at 30fps. It writes to a temporary file before replacing a previous successful render.

This starter has no sound. For a narrated film, write the story first, align its words to the recorded voice and adjust scene times to fit. Follow [the explainer guide](../../kit/guides/11-build-a-business-explainer.md) for the complete process. All example code is covered by Tibeb’s MIT licence; installed dependencies keep their own licences.
