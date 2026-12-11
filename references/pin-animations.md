# Pinterest reference animations: breakdown and pipeline mapping

These are four reels the user shared on 2026-11-12, downloaded with yt-dlp, and studied with contact sheets and 10 fps bursts.

| # | pin | look |
|---|---|---|
| P1 | 980025568926166553 (@frameco, 9.9 s) | light grey studio and a red 3D brain: image-in-word, stem line, object drop/turn/scale, italic serif bullet list |
| P2 | 933230354044251099 (37.9 s) | dark HUD intro, then a talking head: depth text, hand-drawn line, chat bubbles in a circle, light-leak and colour-flash transitions, speaker-in-card end card |
| P3 | 598838081746649743 (18.1 s) | lavender/purple brand film: condensed serif italic display words, ECG line, orbit arcs, logo row, 3D ribbon banner fold, blurred foreground shapes, white-bloom transitions |
| P4 | 1151866042209297871 (11.9 s) | grey and lime collage: cutouts with halftone, motion-blurred fly-ins, lime bar wipe, scattered kinetic words, outlined echo words, corner brackets |

## Techniques and how the pipeline does them

**A: automatic** (the planner adds it from the transcript alone) · **C: Claude-authored** (written into `edl.json`, no assets needed) · **I: needs an image** (a PNG cutout in `<edit>/broll/`)

| technique | seen in | implementation | mode |
|---|---|---|---|
| Transitions: light-leak/colour flash, white bloom, lime bar wipe | P2, P3, P4 | `transIn` / `transOut` on any cut-away: `flash` / `bloom` / `wipe` / `cut` (`components/Extras.tsx` → `TransitionFx`, about 0.45 s, on twos). The planner rotates flash → wipe → bloom. | A |
| HUD frame: corner brackets, ruler with ticks, vertical readout, hatch bar, frame counter | P2, P4 | `Hud` overlay on every paper scene (`edl.hud`, default on); draws in, sits under the CRT layer | A |
| Hand-drawn underline that draws on under the punch word | P2 (organic line) | the accent/stat main word gets a seeded wobbly SVG stroke, drawn with `pathLength` + dashoffset (`edl.scribble`) | A |
| Depth decorations: blurred foreground asterisk/blob, organic line drawing across, ECG pulse line | P3, P2 | `Deco` in paper scenes: `deco: 'blob' \| 'line' \| 'pulse' \| 'none'`; the planner rotates them (`edl.depthShapes`) | A |
| Motion blur on fast moves | P4 | velocity blur: blur and stretch along the direction of travel from each spring's frame-to-frame speed (cards, objects, banner) | A |
| Italic serif bullet list building line by line | P1 | `type: 'list'` cut-away (title + bullets, each blurring in on its spoken word). The planner alternates list and chips on detected lists. | A |
| Outlined echo words behind a big word | P4 | `Stat` draws two outlined echoes of the value above and below it | A |
| Chat bubbles popping inside a black circle | P2 | `type: 'bubbles'`, items `{text, at, side}`, iMessage-style, the last one oversized | C |
| 3D ribbon banner dropping, then folding out a floor with the big word | P3 | `type: 'banner'`, `{lead, word}`: the strip drops (spring + velocity blur), the floor panel folds out in perspective, the word is serif italic | C |
| Cutout object rise/drop/spin with soft shadow and optional halftone, image-in-word title | P1, P4, P3 | `type: 'object'`, `{src, motion, word?, letterIndex?, halftone?}`: the PNG flies in with velocity blur, and `word` + `letterIndex` puts the image inside the word in place of a letter ("br🧠ins") | I |
| Crowd silhouettes with one figure in brand colour; logo row | P3 | do it with `object` using a prepared PNG; a logo row is `pip` with logos | I |
| Text behind the subject (occlusion) | P4 | not built. It needs a per-frame person matte (for example MediaPipe selfie segmentation) to put captions between background and subject. Worth doing as its own step. | not yet |
| Floating text at different depths with focus blur, camera push | P2 | partly covered by `Deco` + paper scenes. A true depth layout needs a 3D text scene (three.js), as in the kodreel skill. | not yet |
| Chrome 3D numbers, script signature end card | P2, P4 | not built (a font/asset question, low value for talking heads) | not yet |

## Timing notes (from the bursts)
- Text reveals are 6-10 frames per word, with blur → sharp. The display words in P3 also track in from wide letter-spacing.
- Objects fly in over ~8-12 frames with heavy blur on the first half, then a soft overshoot. Rotation settles 15-25° (P1 brain, P4 statue card).
- Wipes (P4): the bar grows horizontally (~4 frames), then vertically to cover (~4), holds for 1-2 frames on the cut, then clears toward one edge.
- Flashes (P2) last 4-8 frames, peak on the cut, with warm orange/red and a bright diagonal streak.
- Bloom (P3) brightens to near-white over ~6 frames and comes down on the new scene.
