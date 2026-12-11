---
name: LifeAndTeachings
description: Turn a long teaching / sermon / interview video into up to five vertical 9:16 short clips (90 s max each) in the LifeAndTeachings style - blue-and-gold palette, Tablet Gothic captions with accented words, face-tracked crop, and about 65% connected paper animations (brush-ink drawings, quotes, charts, lists) over 35% talking head. When the user drops in a video, first find the top 5 clippable sections (cuts allowed) and send them for approval before editing. Never depicts Christ, the cross or anything like it; animations still run while the speaker talks about Christ, as long as nothing pictured is Christ himself. Use when the user drops/drags a video and mentions LifeAndTeachings, "life and teachings", or "/LifeAndTeachings", or asks to re-edit, re-time or re-render an existing LifeAndTeachings clip.
---

# LifeAndTeachings

A copy of the dopemotion-edit pipeline with its own palette, defaults and house rules. Everything lives in this folder:
- `scripts/transcribe.py`: fast word-timed transcript of the long source (Parakeet, required)
- `scripts/cut_clips.py`: cuts the approved clips (one or more ranges each) snapped to word boundaries
- `scripts/retime.py`: re-times the transcript's words onto the real speech in the audio (run by the pipeline after transcribing)
- `scripts/lifeandteachings.sh`: per-clip pipeline (normalise → Parakeet transcript → plan → face track → music; `--render-only` renders)
- `scripts/edl_tools.py`: the `Edit` class for hand-refining `edl.json` by phrase; **enforces the house rules on save**
- `scripts/ink_prep.py`: Flow or Higgsfield drawings (black ink on white) → transparent PNGs inked in the palette blue
- `scripts/scripture_cards.py`: renders scripture cards (verse, reference, translation) as stills
- `scripts/use_track.py`: installs a supplied music track as an edit's bed (loudness evened out, -20 LUFS)
- `scripts/audio_env.py`: loudness envelope; where a word's sound really starts and ends; the quietest point for a cut
- `scripts/cutcheck.py`: checks every cut for clipped words, skips at zoom changes and joins cut mid-word (run before each render)
- `scripts/textcheck.py`: renders every paper scene and reports text or drawings cut off at the frame edge (also run before each render)
- `scripts/stills.cjs`: renders many stills in one pass, to check scenes before rendering video
- `engine/`: the Remotion project. Each edit is `engine/public/edits/<slug>/` and composition `edit-<slug>`.
- `scripts/slidecheck.py`: for broadcast sources with full-screen slides: lists every stretch of the edit where the footage is not
  clean speaker (a slide, its slow fade, a stock photo) and no scene covers it. Run `python3 scripts/slidecheck.py <edit dir>`
  after the storyboard; it must print `none`. Slides fade out over 0.3-2.5 s, so end a board after the fade, not on the next word
  (Four Horsemen, 2026-11-30). The first scene after a hook may now start right at the hook's cut.
- `scripts/check_edl.py`: checks an edit against the house rules without changing it, and prints the result as JSON

## House rules (non-negotiable)

1. **No depictions of Christ, the cross, or anything like it.** No Jesus figure, crucifix, cross shapes, crucifixion,
   halo, crown of thorns, nails, empty tomb, nativity, apostles, robed "teacher" figures, steeples or church crosses,
   in any drawing, photo, cutout or generated prompt. `edl_tools.safe_text()` rejects such words in image names and
   prompts; still **look at every generated image** and redo any that drifts into this (a cross-shaped window, a beam
   of light on a robed man, a halo-like ring). Words are not a depiction: a quote line, list title, key phrase or
   scripture card may name Him.
2. **Animations run while he talks about Christ; they just never picture Him.** (User's correction, 2026-11-13: the
   earlier rule that sent the edit back to the talking head on those lines is withdrawn.) Boards, quotes, lists,
   charts, scripture cards and ink drawings all stay up while he speaks about Christ, and those stretches count toward
   the 65% like any other. A drawing there shows something else from what he is saying: the other person in the story
   (the centurion and his soldiers), the place (the synagogue ruins, the lake shore, the hill town), a crowd seen from
   behind, an object (a loaf, a fishing net, a sandal on a narrow road) or a metaphor. Christ is never in the frame:
   not as a figure, a silhouette, a shadow, a hand or a back view. If the only honest picture of a line would be
   Christ himself, set it as type (a quote scene or a scripture card) or leave that line on the talking head.
   `x.christ_spans()` lists where he speaks of Him (Jesus, Christ, the Lord, Messiah, Saviour, Son of God, the cross,
   crucified, resurrection, …; "cross my mind" and "across" are ignored), and `save()` names every image scene that
   runs over those spans so you look at each one again. It no longer trims or drops anything.
3. **35% talking head, 65% animations.** `save()` prints the share and warns outside 30–40%. Fill the animated part
   with connected boards, not isolated cut-aways.
4. **Accent important words during the talking head.** Hand-pick them with `x.emph(phrase, "accent"|"emph")`:
   the punchline word of each sentence, about one every 2.5–4 s. `save()` auto-accents the longest word of any
   talking-head stretch that goes 4 s without one, as a safety net.
5. **The opening is always talking head.** The clip opens on the speaker: the hook (see below), or, if no hook
   is marked, at least the first 3 s up to the end of that sentence's caption group. `save()` keeps every
   cut-away after it.
6. **Face tracking is always on**: the vertical crop follows the speaker's face (Apple Vision).
7. **Words, clicks and voice land together.** The transcriber's word times drift by up to 0.4 s around pauses, which used to
   clip word endings at the cuts and fire captions and clicks off the beat. The pipeline now runs `retime.py`
   (words re-timed onto the measured speech between silences; the raw Parakeet output stays in
   `transcript.whisper.json`, a historical file name), cuts leave 0.10 s before and 0.20 s after each word, and `snapText` makes every word
   readable on the frame it is spoken. Never re-plan from the raw transcript times.
   Three things `retime.py` now does, all learned on LT2633 (shot outdoors by the lake, 2026-11-13):
   - **Noisy takes.** It measures the recording's noise floor. A studio floor (about -72 dB) keeps the old -38 dB
     detector; a floor above -62 dB (wind, water) reads the pauses off the loudness envelope instead, with the
     threshold 45% of the way from the floor up to the speech level. Before this it found no pause for 12 s at a
     time outdoors and spread the words evenly, up to 1.5 s off.
   - **Hard cuts.** `cut_clips.py` writes `<clip>.joins.json` (where the hook ends and where ranges meet) and the
     pipeline copies it in before re-timing: the speech is split there and no word may land on the wrong side of
     a cut. Without it the hook and the sentence after it were timed as one stretch and the hook's captions ran late.
   - **Inside one stretch of speech** the transcriber's own word boundaries are kept; only the two ends are snapped to the
     measured speech. (Spreading by letter count gave "11" the time of two letters.)
   After any change to a clip's cut, re-run the whole prep so `joins.json` matches the file.
   **Both ends of every word are timed on the sound** (2026-11-16, after abrupt cut-offs): `retime.py` moves each
   word's end forward to where its voice has really decayed (a trailing s, t or breath) or back out of a pause, and
   its start back to where its sound begins, never into a neighbouring word (`audio_env.py`). Then:
   - **Cuts** sit on whole source frames, opened outward (start a little earlier, end a little later), and only in
     pauses. `cut_clips.py` cuts each range on its first and last word's real sound edges; where a hook or range
     ends mid-sentence with no pause, it cuts in the quietest 10 ms between the two words, with a 12 ms fade.
   - **Zoom changes** inside a sentence meet at the very same source frame (`snap_segments` in `edl_tools.py`).
     Before, every punch-in skipped or repeated 5-30 ms of voice mid-word: 13 to 18 tiny chops per clip.
   - **The voice is its own track** (`voice.wav`, built by `sound.py` at render, sample-exact, a 6 ms fade at each
     real cut and none at zoom changes); the footage plays muted under it.
   - **`cutcheck.py`** runs before every render and reports clipped word tails or onsets, skips at zoom changes,
     and joins cut mid-word. A clip prepped before this needs its cut, prep and storyboard re-run to benefit.
   - **`x.widen_clipped_cuts()`** (2026-11-17): call it right after `Edit(...)` in every storyboard script, before any
     scene. Outdoors the word timing can end a word in the short gap inside it ("up|set"), and the planner's silence
     trim then cuts the rest of the word off. It moves each trim that `cutcheck.py` would flag out to where the voice
     really stops or starts, and shifts everything after it. On LT2633 it cleared every flagged cut.
   - **A word the long transcript timed late is lost at a range start** ("then" in clip 3 was timed 120 ms late, so
     the cut started on "said"): compare each re-cut clip's words with the previous edit's, and when one is missing,
     correct that word's times in the talk's `words.json` (keep a backup) and move the range start onto it.
8. **One set of captions, key phrases only.** In image scenes (`kinetic`) there is no title plus small subtitle
   line, and not every word is animated: only the key phrases you hand-pick with `x.emph(phrase, "emph", after)`
   are set big above the drawing, each held until the next one (two or three per scene; the voice carries the rest).
   An image scene with no picked phrase shows no text. The `word` title passed to `I(...)` is ignored. Quote and
   list scenes are already the spoken words set as type, so they carry no extra caption.
9. **One continuous line.** A board is laid out left to right and hangs on ONE accent line that runs under every
   scene, crosses the gaps with the camera and breathes as it goes. Do not pass `th=` threads on a board (a scene
   with its own thread breaks the line); pass `deco="none"` to lists. When the talk sets two things
   against each other, fork the line on the spoken moment: `x.line(scene_start, fork=x.t0("two ways"))`, then
   `x.line(scene_start, lane="upper"|"lower")` on the scenes that belong to one side: that lane stays bright, the
   other fades to a dashed trace, and the camera rises or dips with it. A later `fork=` on the same board draws the
   lanes back together first.
10. **No banner graphic.** The banner block (a solid blue column that widens into a trapezoid with a word on it) is
    removed from this style: `B(...)` raises an error. Where a phrase needs a scene of its own, use an ink drawing of
    an everyday metaphor with the phrase picked as its key phrase, or a quote scene.
11. **Text stays up long enough to read.** Start the scene after a list about half a second after its last item is
    spoken (`x.t1("last item") + 0.5`), not on the next sentence.
12. **Capitalize Earth** (Lucas, 2026-12-01: "Our style right now is to capitalize Earth"). `save()` rewrites "earth" to
    "Earth" in captions and quote lines (`Edit.HOUSE_SPELLING`); scripture cards keep the KJV text as printed. Titles,
    descriptions and thumbnails follow the same rule.

## Look and sound (defaults set by `Edit.STYLE`)

- **The style guide is the authority:** `references/style-guide-v1.1.pdf` (Life and Teachings short-clip style guide
  v1.1, in line with the PCG brand; the Art Department approves all brand decisions). Its page 12 is the checklist
  every clip passes before it goes out. Where this file and the guide disagree, the guide wins.
- **Palette `teachings` (guide p.3):** Paper Gold `#F2E187` (PCG Gold 55%, a little lighter at the centre), Deep Blue
  `#03658C` for type and ink drawings on paper, Accent Blue `#0388A6` for the line, key
  phrases over drawings, the accent line of a quote and list marks, Linen `#F1ECE5` for type on Accent Blue (Linen is the shared neutral of all our brands; it replaced Cream `#FBF3D6` on 2026-11-19), Caption
  Gold `#E8C124` (PCG Gold) for the strongest word over the speaker and its underline, Caption White `#FFFFFF`,
  Warning Red `#AE1A1F` (PT Red) for a quote line that names evil (rare), and the footage fade under the captions,
  black 0 to 92%. Deep Blue and Accent Blue are for these shorts only. The guide PDF (v1.1) still shows Cream on p.3: use Linen. Teal is retired: use Accent Blue.
- **Paper (user's pick, 2026-11-29): handmade pulp, no grid.** The sheet is organic hand-pulled paper: soft warm
  mottling in Paper Gold, pale and dark fibre flecks, a fine paper tooth. Never draw the old 54 px grid on these clips.
  It is two seamless 1536 px tiles in `engine/public/paper/` (`pulp-base.png` under everything, `pulp-over.png`
  multiplied over type and drawings so they sit in the paper), switched on by `texture: 'pulp'` on the `teachings`
  palette and panned with the board camera (`components/Paper.tsx`: `Paper` + `PaperGrain`). The tiles were baked
  from SVG noise by `references/paper-pulp-bake.html` (open it in headless Chrome at 1536x3072: the top half is the
  base, the bottom half the grain layer).
- **No viewfinder overlay (user, 2026-11-29).** Paper scenes carry no HUD: no corner brackets, no "TC" timecode, no
  side ruler or small labels. `hud` is off in `Edit.STYLE` and the engine forces it off for the `teachings` palette.
- **Type (guide p.4):** one family, one width: **Tablet Gothic Narrow** throughout, in different weights, plus
  **Abril Text Italic**. No other widths of Tablet Gothic and no other typefaces. Narrow Heavy caps +1% for key
  phrases, big quote lines and verse references; Narrow Bold caps +9% for eyebrows and scene/list titles; Narrow
  SemiBold caps +7% for small labels; Narrow Heavy for numbers (Light for quiet years); Abril Text Italic for verse
  text, list items and quieter lines. Over the speaker, mixed case: SemiBold white for running captions and emphasis,
  Bold gold for the accent word, Regular for the small line above. Capitals on paper. Never a box, bar or highlight
  behind words. Both faces come from Adobe Fonts on this Mac (`engine/src/fonts.ts` loads them with `local()`);
  if Abril Text is not activated the render falls back to Instrument Serif and warns: activate it before a clip
  goes out.
- **Animation:** on twos, no bounce (`calm`), connected **boards**: consecutive paper scenes share one sheet, the camera
  pans slowly (44-frame eased moves) and a route line travels between them. Titles over images fade in only when the
  word is spoken; a title he never says is dropped.
- **Motion (2026-11-16, "dynamic, beautiful, meaningful, clean yet elegant"):** type lifts into place
  a little and fades in as it is spoken (`Rise` in `components/Mask.tsx`), a big line word by word two frames apart,
  and a key phrase over a picture lifts away and fades to make room for the next one. **Never reveal text from
  behind a hidden edge (a mask or `overflow: hidden`)**: tried on 2026-11-16, every word in motion read as cut off.
  Every word is whole on every frame. A small eyebrow line (quote) or list title is led by a
  short rule that draws itself. A list hangs on a thin accent rule that reaches each item as it is spoken, the item's
  dot landing on it. A picture on a board is brushed onto the paper by a soft diagonal ink edge as the camera
  arrives, stands just above the line (the road it belongs to), and is never still: a slow eased push-in and lift
  across its whole scene. Quotes and lists sit centred a little below the middle, closer to the line.
- **Nothing shakes (2026-11-16).** Captions over the speaker sit on top, clean: outside the screen-texture layer (no
  scanlines, no brightness flicker), above the film grain, with no ghost of the previous caption, and each word fades
  in over three frames without jumping. The screen flicker on graphics is off. Type, the camera, the sway and the
  drawings' push-in move on every frame; only the line is still drawn on twos. Check a held caption or phrase by
  rendering consecutive frames: the text must not change at all from one frame to the next.
- **Open a board on something meaningful, never on blank paper:** an attribution eyebrow
  (`("Herbert W. Armstrong, 1971", "small", "He said")`) when the speaker quotes someone, or the first spoken line.
- **No text on the moving line.** Lane names riding on the line were tried and removed (user, 2026-11-16): the
  bright and faded lanes carry the meaning without words.
- **Drawings:** generated in Google Flow (flow MCP, 0 credits for images) in the approved **black brush-ink style**
  (style references in this skill: `references/ink-style/scene-02.jpeg` (main), `scene-06.jpeg`, `scene-07.jpeg`;
  the rejected outlined-comic look, `scene-01.jpeg`, is not kept). Append this style block to every subject:
  > Drawn in exactly the style of the attached image: flat solid black brush-ink shadow shapes on plain white paper, like cut black paper. Strictly two-tone, only solid black and paper white: no grey, no colour, no gradients, no halftone, no hatching, no feathering. No contour outlines on the lit side: pale clothes and lit surfaces are bare white paper with no edge drawn, the shadow side is one large angular solid black mass with sharp straight edges and hard corners. Angular, simplified, geometric figures in the manner of 1950s modernist animation concept art and minimalist noir comics: wedge torsos, long legs, small heads, blocky hands. Faces are small abstract shadow masks, two or three black planes for brow, nose shadow and jaw, no drawn eyes, no realistic features. Only a few thin straight ink lines for a crease or a lapel. Slight dry-brush grain inside the blacks. Hard single side light, solid black diagonal cast shadows on the ground, one thin horizontal ground line, empty white background with generous margin. No text, no signature, no border.

  **Draw the context, not a generic stand-in.** When the speaker tells or cites a specific story or scene, the
  drawing shows THAT scene with its own telling details, so a viewer who knows the passage recognises it. "Adam and
  Eve chose their own way" is not a lone walker on a road: it is a man and a woman in fig-leaf cloaks, seen from
  behind, walking out of the garden, the flaming blade guarding the entrance behind them. Read the passage he is
  drawing on (the verses around the one he quotes) and put two or three of its concrete details in the prompt:
  who, where, what they wear or carry, what is behind them. Old Testament people and scenes are fine as generic
  angular figures seen from behind or far off; house rule 1 still stands (never Christ, the cross, apostles, robed
  teacher figures), and a sword is drawn as a single blade of flame, never with a hilt bar. Where he speaks in the
  abstract (giving, strife, greed), use an object or everyday metaphor (a loaf in open hands, a dented helmet, a
  fist spilling coins) rather than people.
  Use generic figures only, never a real person's likeness and never a reference photo of the user. Check every
  image for missing limbs and floating parts. Run prompts through `safe_text()`.
- **Sound (KOD rules):** the word-for-word subtitles click, very quietly (felt more than heard), as each word
  appears while he is on camera; in animated
  scenes, only ONE click when a big accented text lands (accent quote line, key phrase over an image, stat).
  In image scenes that click falls on each key phrase. No pops, hits, stingers or risers. One
  medium whoosh on each major transition (footage into a board, the cut after the hook); the camera moves from
  scene to scene inside a board get the same whoosh at a tenth of that volume, very subtle. Clicks and on-board whooshes
  were halved on 2026-11-18 (user: too loud), and all of these sounds follow the voice: `sound.py` sets `edl.sfxGain`
  from the measured voice level (1 at -21.8 LUFS).
- **Music:** classical / neoclassical, thoughtful and reverent with forward motion; never slow drone underscore,
  never upbeat, never hip hop. It sits well under the voice: `sound.py` sets the ducked music **15 LU under the measured voice** (`--music-below`,
  2026-11-18: a fixed trim left it too loud against the quietly recorded LT2633/LT2631 voice); `--music-db` is ignored unless
  `--music-below 0`.
  - **A supplied album or track comes first.** When the user gives songs, let earshot hear them and match mood to
    content: write one plain description of the sound each clip needs (what the clip is ABOUT: a sober warning, a
    lament, hope, tenderness), run `mcp__earshot__rank` over the folder with each description, and give each clip
    its best-scoring song, a different song per clip. Say which match was weak. Install it with
    `python3 -I scripts/use_track.py "<edit dir>" "<track>"` (it evens out the loudness range and sets -20 LUFS),
    and run the pipeline with `--no-music` so nothing is generated.
  - With no track supplied, the pipeline generates a bed: classical chamber music in a minor key at a walking pace
    (string quartet with a moving cello line, soft piano arpeggios, 96 BPM, no percussion).

## Workflow when the user drops a video

1. **Transcribe the whole source** (background it; about 1/4 realtime with 4 chunks):
   ```bash
   python3 -I ~/.claude/skills/LifeAndTeachings/scripts/transcribe.py "<video>" "<video dir>/lt-work"
   ```
2. **Find the top 5 clippable sections and send them for approval. Edit nothing yet.** Read `transcript.txt` end to
   end. Each clip is **90 s or less**, has a complete thought with a hook, a turn and a landing, and may join two to
   four ranges with cuts (drop tangents, stammers, the host's questions). Rank by how strong, thought-provoking and
   self-contained it is. For each give:
   - title, total length, the source ranges (`mm:ss–mm:ss`, …)
   - **the hook**: one line from anywhere in the clip (or just outside it) cut to the very front as a cold open,
     see "The hook" below
   - the opening line (hook) and the closing line
   - two sentences on why it works
   - any line where the only natural picture would be Christ himself (it is set as type or stays on the talking
     head; everything else, including the rest of what he says about Christ, can be animated)

   Ask the user to pick. Wait for their answer.
3. **Cut the approved clips.** Write `clips.json` (`[{"name":"01-title","hook":[s,e],"ranges":[[s,e],…]}]`, source seconds) and run
   `cut_clips.py "<video>" lt-work/words.json clips.json "<video dir>/lt-clips"`. Check each clip's first and last
   words by re-transcribing a few seconds at each end.
4. **Prep + plan each clip** (no render):
   ```bash
   ~/.claude/skills/LifeAndTeachings/scripts/lifeandteachings.sh "<clip>.mp4" --plan-only --palette teachings
   ```
   This normalises, transcribes, plans, face-tracks and generates the music bed. If the source has a burned-in lower
   third or a watermark, crop it off the clip before this step (ffmpeg `crop=`), as on the Israel clips.
5. **Storyboard by hand** with `edl_tools`: one script per clip, re-runnable. Read the captions, list where he
   speaks about Christ (`x.christ_spans()`: scenes run there too, but no drawing in them may picture Him, see house
   rule 2), then lay boards across the clip so the talking head lands near 35%. Use quote scenes for
   strong lines, charts for numbers, lists for enumerations, ink drawings for images and metaphors, and accent the
   talking-head words. Generate the drawings in Flow (batch per clip with `flow_agent_images` and the style
   references, or `flow_generate` for exact wording), check them by eye, then `ink_prep.py`.
   Without Flow, use the Higgsfield MCP (about 1 credit a drawing): upload `references/ink-style/scene-02.jpeg`
   once (`media_upload`, curl PUT to its `upload_url`, `media_confirm` type image) and keep its media id, then
   `generate_image_batch` with one item per drawing: model `auto` (GPT Image 2.6), aspect `1:1`, resolution `1k`,
   quality `medium`, `medias: [{"value": "<style id>", "role": "image_references"}]`, the prompt = the subject plus
   the style block under Drawings. Wait with `jobs_wait`, curl each result URL to a file, check them by eye, then
   `ink_prep.py`. Say the credit total before a batch of more than ten.
6. **Check stills** of every scene and every accented caption (at its last on-screen frame, to prove no text is cut
   off in space or time) with `stills.cjs`. Then run the cut-off check, which samples every paper scene and fails if
   text or a drawing touches the edge of the frame (flagged stills land in `<edit dir>/textcheck/`):
   ```bash
   python3 -I ~/.claude/skills/LifeAndTeachings/scripts/textcheck.py "<edit dir>"
   ```
   The render step runs it again and prints its verdict. Fix, re-save, re-check.
7. **Render only when the user says so:**
   ```bash
   ~/.claude/skills/LifeAndTeachings/scripts/lifeandteachings.sh "<clip>.mp4" --render-only --no-sfx --text-clicks off --music-db -8
   ```
   (`--no-sfx --text-clicks off` leaves the music-only mix to the script; the engine's KOD sound plays the clicks and
   whooshes.) Then pull a frame strip, look at it, and send the file.

## Titles, descriptions and thumbnails (DV's style, learned 2026-12-03)

DV (the boss) picks and approves these. He asked for them short "so less editing for me", and to learn his style so he
need not review them. Write them like this from the first draft:
- **Description = KJV verse + ONE short line + the standard footer.** The opening KJV quote stays. The line under it
  is one sentence, two at most, about 20 words or fewer. It does not retell the clip, quote the speaker again or
  list details. Use one of three forms. (On the Four Horsemen set he cut four of the five long paragraphs down to one
  line and asked for shorter ones from now on; he left 01's paragraph as written.)
  - **A question to the viewer:** "Do you believe what Christ prophesied?"
  - **The plain takeaway:** "Christ warns His disciples to be ready." / "The third horseman represents famine that will reach
    the first world nations. This is a sobering prophecy, but it's what Jesus preached."
  - **The clip's own closing line, tied to today:** "Jesus said it would be just like Noah's time, and look how many scoff
    at the truth of God today."
- Footer, unchanged: "From The Life and Teachings of Jesus Christ, filmed in Jerusalem in front of the Mount of Olives." /
  the free booklet offer at lifeandteachings.com / "Scripture: … (KJV)" / "▶ Watch the full episode: [LINK]" / hashtags.
  Keep the tags list as well.
- **Titles and thumbnails:** he picked option A every time: the clip's own hook phrase as the title, and a literal,
  obvious drawing (four horses running, bombers over a ruined city, the ark on the flood, a queue at an empty shop, a
  street clock at a minute to twelve). A clever or symbolic picture (a Trojan horse) confused him. Leave clear air
  under a small italic lead-in line. Still give two options per clip, but lead with this kind of option.
- Deliver a `Final/` folder: one thumbnail per clip, `Four Horsemen Shorts - Final.md`-style copy-paste file, and a
  one-page-per-clip PDF (builders: `~/Downloads/lt-work-FourHorsemen/make_final_md.py`, `make_final_pdf.py`, then
  `add_fields.py` with PyMuPDF). Description and tags go in PDF text fields, never as page text: text copied out of a
  PDF page breaks at every wrapped line and the paste breaks in YouTube (Lucas, 2026-12-03). Click in the field, ⌘A, ⌘C.

## Scripture cards

A scripture card sets a verse on the paper: the reference large at the top, the verse in italic serif below, the
translation in a small tag (layout A, the house layout; B lifts out a key phrase, C is centred).

- **Find them:** read the transcript for every scripture he reads, quotes, paraphrases or only cites.
- **Wording:** King James Version, unless he names another translation (Amplified, Moffatt, ...): then label the
  card with that translation and use the wording he read. Check KJV wording against a Bible source, never from
  memory alone. If he gives a wrong reference, put the right one on the card and tell the user.
- **Partial quotes:** when he quotes or paraphrases only part of a verse, the card carries only that part, in
  quotation marks with dots where it was cut: "...all our righteousnesses are as filthy rags...". A verse he reads
  whole, or only cites by reference, is set whole with no quotation marks.
- **Stills:** write `cards.json` (`ref`, `text`, optional `partial`: start | end | both, optional `version`) and run
  ```bash
  python3 -I ~/.claude/skills/LifeAndTeachings/scripts/scripture_cards.py cards.json "<out dir>"
  ```
  It writes one 1080x1920 PNG per card and a contact sheet `cards.jpg`. Look at the sheet before sending it.
- **In a video:** `x.scripture(ref, text, a, b, version=None, partial=None)` puts the same card in a board, e.g.
  `(t, lambda a, b: x.scripture("Proverbs 28:26", "He that trusteth in his own heart is a fool", a, b, partial="end"))`.
  Like any other scene, a scripture card may stay up while he reads or speaks about Christ; it is the natural choice
  for a line whose only picture would be Christ himself. House rule 1 is unchanged: nothing pictured is Christ.

## The hook (every clip opens on one)

Every clip starts with a **hook**: a single provocative, controversial or food-for-thought statement, 3–8 s, lifted
from its place in the talk and cut to the very front as a cold open. The viewer decides in the first two seconds.
- **Pick** the line that makes someone stop scrolling: a bold claim, a reversal of what people assume, an uncomfortable
  question, a striking image in words ("we have lost our willingness to die for anything"). It must make sense with
  no context, and it must be the speaker's own words, never paraphrased.
- **Not** a greeting, a setup ("so the question is…") or a line that needs the previous sentence. A line about
  Christ is fine as a hook: every hook plays on the talking head anyway.
- **Placement:** `"hook": [start, end]` in `clips.json` puts it first. Either leave it in its place in the body too
  (it pays off when it comes round again) or remove it from `ranges` so it is said once. Say which in the proposal.
- **Treatment in the edit:** the hook plays on the talking head (face tracked, never covered by a cut-away), its key
  word accented big, captions word for word, then the light-leak flash transition (the same one that leads into the first board) covers the cut into the clip
  (`x.hook(last_words, transition="flash")` is the default, `"wipe"` and `"bloom"` also work; `None` for a hard cut; the cut's place comes from the
  `<clip>.hook.json` that `cut_clips.py` writes). In the storyboard script call
  `x.hook("<last words of the hook>")` first: `save()` then keeps every cut-away after the hook and accents its
  biggest word if you haven't picked one.
- **Length budget:** the hook counts toward the 90 s limit.

## Gotchas (learned on the Israel gridlock clips)
- If a speaker says every name in the passage, say them on screen too: a quote board that skips a spoken name
  ("Satan the devil") reads as censored. Set every spoken phrase of a quote scene as a line.
- A drawing can form a cross by accident (a rock and its long cast shadow did; two crossed blades of fire did):
  check shapes, not just subjects.
- Text layers no longer crop a small overhang (the scanline mask used to cut off descenders on a list's last line
  and a swaying word). A block that overflows its layer by a lot is still cut at the layer's edge (seen on scripture
  cards set too large): size text to fit its box, as the scripture card does by counting lines.
- Re-planning now deletes `edl.plan.json` itself, so the storyboard script starts from the new plan; re-run the
  storyboard script after every prep. Re-run `facetrack.py` if you change `transcript.json` by hand.
- A re-cut clip is re-transcribed, and Parakeet may hear words differently ("give way" came back as "giveaway"):
  a storyboard script that looks phrases up should `x.fix` such words first.
- The transcriber can skip stretches of speech; check captions for gaps and re-transcribe that stretch with word
  timestamps, then `x.insert_words(...)`.
- A stray half-word at a join: `x.cut_out(a, b)` closes the gap.
- A hook that starts mid-phrase ("And many people…") must start on the whole first word: starting it at the second
  word leaves a clipped half-"And" that the transcriber still hears. Include the word or pick a later start.
- Check subtitle timing by numbers, not by eye: compare `transcript.json` with `transcript.whisper.json` and look at
  any word whose start moved earlier by more than 0.25 s or later by more than 0.6 s; a run of such words means the
  pauses were not measured (see house rule 7).
- In a quote scene every line is fitted to the full width, so a short line comes out huge ("heard", "repeated"):
  join short phrases into one line of about 20 to 26 letters. A caps line under an italic serif line now gets room
  for the descenders automatically.
- A list sets long sentences too small to read: lists are for items of one to four words. Set a run of spoken
  questions or sentences as a quote scene.
- **A voice recorded on one channel** (LT2631: microphone on the left, right silent at -99 dB) played in one ear in
  the first renders. The pipeline now checks: the normalising step and `sound.py`'s voice track put a one-sided voice
  on both channels (`voice: the right channel of the recording is silent…` in the render log). Check a finished
  clip's two channels with `astats` if a new camera or recorder is used.
- Flow and Higgsfield copy a face from any reference image that contains one: never pass a photo of a person as a style reference.
- `flow_agent_images` rewrites prompts and can drift from the style: compare each batch with the references.
- Long renders: run them from a detached queue script (nohup) so a session restart doesn't kill them.
