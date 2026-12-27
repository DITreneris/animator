# Sofía: *Bug in My Sobriety*

Sofía's own music video, for the DJ Jay series (Tomas, 26 Dec 2026). A real fly steals her spotlight; the staff are her special effects. Jay is not in it. 25.25 s, 606 frames, 1080x1920, 24 fps, a loop, -15.1 LUFS.

**State, 27 Dec:** film exported for release (`Bug_in_My_Sobriety_FINAL_1080.mp4`, not in git). Cover A v2 *NEW DIVA.* is waiting for Tomas's yes. No release text yet.

    cd film && sh build.sh        # film and cover; `film` or `cover` for one of them. About 15 minutes, about 4 GB in film/rw/

Four files are not in git: see [`film/local/README.md`](film/local/README.md). Needs DITreneris/uptimez beside animator (the robot's sheet), or `UPTIMEZ=<path>`. Python: numpy, scipy, opencv, pycairo, Pillow; fonts Lilita One, Inter, Montserrat (`film/fonts/`).

| s | Shot |
|---|---|
| 0:00 | the fly lands on her nose, only her eyes cross; the title; the ponytail |
| 0:03 | *behind the scenes:* Pam holds a fan, the robot holds the spotlight |
| 0:05 | the light leaves her for the fly; war for the light, round 1 |
| 0:08 | *Pam's arms*; the wind and the dress; the fly hears "bug" and stares at us |
| 0:10 | the Client, his chain in the wind, his face still |
| 0:11 | *Don swings a newspaper, hits Pam's fan* |
| 0:14 | three singers in three bands, shredded-invoice confetti |
| 0:16 | the fly's solo; through its eyes; it bows |
| 0:18 | war for the light, round 2: it stands on her head |
| 0:19 | the fly on the Client's nose; Sofía's malicious smile; the fly winks |
| 0:22 | dark, only her eyes; the fly brings the light back to her nose, loop |

## Rules Tomas set here

- The clip's shots have the film look (glow, warm light, a little grain); *behind the scenes* is plain and cooler. A hard cut, no transitions.
- No lyrics on screen. No sleeping Jay, no "1 view": that belongs to Jay's episodes.
- The Client's joke is the chain and the unmoving face. Five short chest hairs, still. The chain is one thick chain with both ends at the neck: a moving thing is the painted thing itself, never a second one drawn over it.
- The fly is always ours (`film/fly.py`), never Gemini's. It is never scared.
- Faces and jokes inside x 40–900, y 220–1430 (organic TikTok and Shorts, third-party measurements, Dec 2026).

## Code

- `filmhd4.py` renders: the look, the title, the light on stage. It wraps `filmhd3.py` (the shots and the cut list `SH`, in beats) and `filmhd.py` (camera, fly, the chain). Tempo 114.02 BPM; the song from 24.332 s, 48 beats.
- `hd_a`–`hd_f` draw every layer once. `kit3`, `costume`, `props`, `scene`, `board4`: people, clothes, props, Tomas's Gemini set.
- `lips2.py`: mouths by syllable, timed on the voice separated from the music (sherpa-onnx, UVR-MDX-NET-Voc_FT); `voice_level.npy` is that voice's loudness and sets how far the mouth opens. Timing by ear through the music was up to 0.4 s off.
- `sfx3.py`, `aud.py`: effects and the mix; the end of the song is faded into its start (0.05 s).
- `cover_bug_v1.py` (A, B, C), `cover_bug_v2.py` (A, polished).
- `gemini-orders/`: the prompts, in Lithuanian and English.

## Open

- A listen by ear at the loop seam, and the fan's hum.
- Whether the Suno plan allows commercial use of the song.
- The fly sings without a voice at 0.4–1.2 s and 16.0–16.8 s (music only there): left as it is.
