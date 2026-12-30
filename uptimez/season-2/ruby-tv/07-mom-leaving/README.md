# Ruby TV 7, *Mom Is Leaving* (24.1 s, 1080x1920, a loop)

**Approved 30 Dec** ("tinka, commit and push github"), cover A *I'M NOT LEAVING!* (`covers/cover_mom_leaving_A.png`), text `mom-leaving-release.md`.

Guards carry Mom out of the live show; the tape rewinds and she is back: one more thing, take a coat. Father sees it on the club's television, comes over: "Take her out." They carry Ruby out. "Not her." Too late to matter: the tape runs back to the first frame.

| File | What it does |
|---|---|
| `film.py` | the whole film, picture and sound; `cuts.json` is written by it |
| `build.sh` | rebuilds it from Tomas's four Gemini clips and his guards' picture. They are in DITreneris/uptimez: `gags/library_v1/` `mom_carried`, `ruby_carried`, `chair_shake`, `mom_hand` (`take.mp4`), `pic_hands/big_men_gemini/carry_v1/guards_carry_mom.png` |
| `shake.py` | the opening armchair shake (clip drawings 8-32), her whole hand, three mouths (`clench.png`) |
| `mictug.py` | the microphone clip: only Mom reaching (8-18), falling back (105-126) and the hand (from 148) are shown |
| `reach.py` | one microphone, one long pull: take 3 of the shelf, Ruby's arms get longer, faces and bodies stay |
| `dadwalk.py` | Father's walk from his own clip in the canon |
| `voices.py`, then `voice_not_her.py`, `voice_mom_clean.py` | the eight lines; the last two are the takes in the film |
| `cover.py` | covers A, B, C (B and C need Mom's elbow outline mended first) |

## What was learned here

- **No code bends a painted figure** (rules-motion 5g). It counted as acting in M4, so the gate was green while Tomas saw swaying. Out: drawing to drawing, a clip, or a hold.
- **Look for the second prop in a generated clip.** The clip had two microphones; taking off one head left a handle, and it was seen at once. Count handles, not heads, or cut those drawings.
- **The wide studio sits 167 px lower than on the boards** (`lens` in `film.py`): the shoes ended at two thirds of the screen over empty floor.
- **A voice is made louder with a slow gain and a limiter, not with `tanh`:** clipped shouts, mixed-in hiss, a 9 ms echo and `tanh` over the whole mix were heard as "dirty". Speech recognition passed all of it.
- **The last word of a line needs room:** "her" was 4-9 dB under "not", with music on it and a thud right after.

Gates on the final: all pass except F2 at 5.50 and 5.63 s, the REWIND static, which is meant. Not tested with new viewers.
