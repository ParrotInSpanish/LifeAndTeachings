# @dopemotionzone sound design and music (measured with earshot)

Source: the same 12 reels (544 s in total). Each one went through `earshot timeline --detail high` (events, sections, beat grid, sync to picture cuts) and `earshot critique` (scorecard against 7 launch films). The music-only tails, plus the one reel with no voice (DeWvHlDxz1W), were scored with `earshot match` against 16 genre candidates. Analysis date: 2026-11-12. Raw JSON was in the session scratchpad; re-run the commands to regenerate it.

## Mix
| measure | median | range |
|---|---|---|
| integrated loudness | **-14.2 LUFS** | -14.5 .. -14.0 (all mastered for web) |
| true peak | -0.5 dBTP | -3.2 .. +1.6 |
| loudness range | 2.4 LU | 1.8 .. 6.4 (heavily compressed, flat) |
| music presence | **100%** of 5 s windows | 86 .. 100% (one continuous track, under the voice) |
| speech presence | 100% | voice-over in every reel but one |
| stereo correlation | 0.90 | 0.72 .. 0.97 (mostly centred) |
| stop-downs | 1.1 / min | 0 .. 19 (most reels rarely drop the music) |
| cuts with a sound within ±100 ms | **90%** | 54 .. 97% |
| ending ring-out after the last hit | **1.75 s** | 0.65 .. 3.6 s |

## Background music
- **Tempo 117 BPM median (108-125).** That is the house / tech-house range, not trap (~140 / 70). Pulse clarity is low because the music sits quietly under the voice.
- **Section genre tags** (voice + music, low confidence): inspirational corporate electronic 54%, techno 14%, glitch hop 11%, trap 7%, tech house / house / future bass / indie pop and others in the rest. **Mood: "confident and cool" in 95% of section time.**
- **The clean music-only clip** (DeWvHlDxz1W) ranks #1 for "upbeat tech house instrumental" (z +3.3). Its closest tags are tech house, upbeat corporate pop and house, and forced choice favours funky disco house and tech house.
- **The end-card tails** score as "phonk" / "trap" on forced choice. That's because they are dominated by the **closing sub boom** ("deep cinematic boom", "sub bass drop", z ≈ +3), not by the track itself. Don't read them as the genre.
- Instruments: punchy kicks, rolling sub bass, plucks, occasional vocal chops (tagged in 85% of sections, but that may be voice confusion).
- **The bed to make:** a confident, cool, minimal tech-house / corporate-house instrumental at 112-124 BPM, continuous, with a punchy kick, rolling sub, crisp hats and light plucks. No vocals, no lead melody, and no hip hop, trap or phonk (the user's rule, and only 7% of the references anyway).

## Sound effects vocabulary (labelled, non-voice; per minute)
| sound | per min | on a picture cut | timing vs cut | DopeMotion role |
|---|---|---|---|---|
| soft UI "chat message" pop | **22.3** | 36% | -11 ms (just before) | text appearing, pills, cards landing |
| sub bass drop | 6.0 | 41% | +24 ms | cut-away entries, big reveals |
| whip-pan whoosh transition | 6.0 | 46% | +9 ms | scene changes, b-roll in |
| punchy impact hit | 4.0 | 44% | +21 ms | stat numbers, punchlines |
| fast air whoosh | 2.2 | 35% | +3 ms | chips heading, quick moves |
| bubble pop | 1.8 | 56% | +44 ms | small UI elements |
| notification ding | 1.2 | 27% | +146 ms | logos, "done" moments |
| glockenspiel note | 0.8 | 14% | +67 ms | sparkle accents |
| wooden block hit | 0.7 | 83% | +36 ms | ticks, counters |
| deep cinematic boom | 0.7 | 0% | the ending | **last hit of the video** |
| reverse cymbal swell | 0.7 | 83% | -112 ms (leads in) | into the biggest cut-away |
| camera shutter / spacebar | 0.4 each | — | — | screenshots, typing UI |

Total: about **8 labelled effects per 10 s** on top of the music (kick drums and plucks are music, not effects).

## What the pipeline does with this (scripts/sound.py, scripts/music.py)
- Text appearing gets a **click** (the user's choice, kept over the reference's softer pop). It is thinned to about one every 2.2 s, so text sounds run at the reference rate of ~22-27 per minute.
- Card-deck and stat cut-aways open with a **whip whoosh + sub drop**. Cards land on a **pop**.
- B-roll comes in on a **whip whoosh**. Stats get a **punchy hit**. The biggest cut-away has a **reverse swell** leading in.
- Every edit ends on a **deep boom** with about a 1.6 s ring-out (the planner holds the last shot for the tail).
- The music bed is tech-house / corporate-house at 112-124 BPM, varied by palette, with hip hop, trap and phonk in the negative prompt.
- The master is -14 LUFS / -1 dBTP, and music ducks 6 dB under the voice. That matches the references: music is always audible and the mix is flat.
