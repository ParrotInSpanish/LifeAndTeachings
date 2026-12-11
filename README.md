# LifeAndTeachings

A Claude Code skill. A long teaching, sermon or interview video becomes up to five vertical 9:16 clips (90 s max each) in the Life and Teachings look:

- blue-and-gold palette, Tablet Gothic captions with accented words
- the crop follows the speaker's face
- about 65% connected paper animations (brush-ink drawings, quotes, charts, lists, scripture cards) over 35% talking head
- a classical music bed under the voice, with word clicks and paper sounds

Claude transcribes the video, proposes the five best sections for your approval, then cuts, plans, checks and renders each clip.

## Install on any Mac

```bash
git clone https://github.com/ParrotInSpanish/LifeAndTeachings.git ~/.claude/skills/LifeAndTeachings
```

```bash
cd ~/.claude/skills/LifeAndTeachings/engine && npm ci
```

The engine's node packages are about 1.5 GB. Then start a new Claude Code session, drop in a video and ask for "LifeAndTeachings", or type `/LifeAndTeachings`.

To update later:

```bash
git -C ~/.claude/skills/LifeAndTeachings pull
```

## What it needs

- macOS with the Xcode command line tools (`swiftc`: face tracking and photo cutouts are compiled on first use), `ffmpeg` / `ffprobe`, Node 18 or newer.
- Python 3 with `numpy`, `Pillow` and `soundfile`, and `parakeet-mlx` (`pip install parakeet-mlx`, Apple Silicon) for every transcript.
- **Drawings**: the Flow MCP (free), or the Higgsfield MCP (about 1 credit a drawing), in the brush-ink style of `references/ink-style/`.
- **Music and sound**: the Audio Studio MCP in `~/mcp-servers/audio-studio-mcp` (or set `AUDIO_STUDIO_DIR`) generates the music bed when no track is supplied; the earshot MCP matches supplied songs to clips and renders and checks the sound effects.
- **Fonts**: Tablet Gothic Narrow and Abril Text, activated in Adobe Fonts. Without Abril Text the render falls back to Instrument Serif.

## Files

- `SKILL.md`: the instructions Claude follows
- `scripts/`: transcript, clip cutting, per-clip pipeline (`lifeandteachings.sh`), edit tools, drawings prep, scripture cards, music, sound, checks
- `engine/`: the Remotion engine (source, paper textures, KOD click sounds). Finished edits in `engine/public/edits/` stay on the Mac that made them.
- `references/`: the ink style references and style notes. The brand style-guide PDFs are not in the repo: ask for them and put them in `references/`.

Not in the repo: finished edits, node packages, the rendered sound-effect cache (`engine/public/sfx/`) and the compiled face tracker (`scripts/faces`); each Mac makes its own.
