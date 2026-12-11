# @dopemotionzone style analysis

Source: 12 reels downloaded with yt-dlp on 2026-11-12 (DefBXjASxlG, DeFHUkqSHdz, DdypcGsSL9F, DdOWmxRysZn, DeoHebmyef-, DP6NEWvkp9J, DZkY_l6SfIB, DfG0di2REJO, Daz7c7ayEHA, Ddg3Ek-yR7i, DeWvHlDxz1W, DeYPMlSyoWT). The method was scene detection (`select=gt(scene,0.3)`), 1 fps contact sheets, 10 fps bursts around animations and pixel sampling for colours.

## Pacing
- Talking-head edits cut every **~2.1s** on average (DefBXjASxlG: 26 cuts in 55s). Documentary-style edits cut every **~0.55s** (DfG0di2REJO: 173 cuts in 99s).
- Single-camera footage is made to feel cut through **jump cuts with alternating punch-in** (100% / ~115%) and pauses being cut out.
- Most transitions are hard cuts. Motion lives inside the graphics (springs, blur-ins), not in the transitions.

## Captions (the signature)
- 1-3 words on screen at a time, centred at about 60% of frame height on the speaker's chest. There is no box behind them, only a soft shadow and a black gradient at the bottom of the frame (from about 45% down to 100%).
- Font: a tight neo-grotesk (they appear to use Helvetica Now / SF Display; we use **Inter Tight**), weight 500, tracking about -0.045em.
- **Two-tier emphasis:** a small lead line (about 46px at 1080w) sits over one BIG word (about 150px). The big word is either white or the **accent colour**. Numbers become huge uppercase accent text ("48 HOURS").
- Reveal: **per-character blur + rise** (each letter goes from blur ~10px and 14px down to sharp, staggered ~0.7 frame). Exits are hard cuts.
- Sepia variant (DeoHebmyef-): the emphasis word is in an **italic serif** ("followers", "trying to say").

## Cut-aways
1. **Card deck on grid paper:** an off-white background (#F2F2F0) with a faint 54px grid, a radial light falloff and grain. A 9:16 rounded card (r≈26px, deep soft shadow) sits in the centre with a ±2-4° tilt. A new card slides up and lands on the stack with each phrase, and earlier cards stay underneath. Above it sits either the spoken word in black or an **orange label tag** (solid rectangle with white bold text, e.g. "Doctors").
2. **Heading + pills:** "WE HANDLE" (uppercase, bold, tight) with a short **accent rule coming in from the left frame edge**. Rounded accent pills ("Editing", "Pacing", "Caption", "Sound design") pop in one at a time on the spoken word.
3. **Full-screen b-roll** with captions continuing on top and a slow push-in.
4. **PiP thumbnails** stacking top-left (rounded, white border) while examples are named.
5. **Big number / logo moments** on a paper or black background.
6. Storyboard-vs-final split screens and AE timelines appear only in their "breakdown" promo reels. They aren't part of the edit style.

## Palettes (sampled)
| name | accent | paper | notes |
|---|---|---|---|
| ember | `#EF7131` | `#F2F2F0` | main talking-head look, warm orange back-light |
| cobalt | `#125ADE` | `#F4F3EE` | tech/product interviews, blue highlight boxes on words |
| lime | `#B4E61E` | `#FCFCFA` | bright UGC, lime blobs behind icons |
| sepia | `#EA9006` | `#F6EFE6` | podcast, warm grade + italic serif emphasis |
| mono | `#FFFFFF` | `#EFEFEC` | B&W pencil-sketch storyboards |

## Texture and sound
- Light **film grain** over everything, including paper scenes.
- Their caption copy mentions an "SFX pack". The edits use soft pops on pills and cards, whooshes into cut-aways and low hits on stats. We synthesise these into `engine/public/sfx/`.
