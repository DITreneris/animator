# The Golden Lion hoop sign → PAM-CAT (season 2, *Pam-Cat*), reusable

Tomas's Gemini sheet (2 Jan), cut and moved in code. Place: Pity's club door (`ref_door_closed.png`, Tomas's picture).
Tomas animates the characters; this folder gives him the sign as layers.

| File | What |
|---|---|
| `gem/hoop_gemini_v1.png` | his Gemini sheet, six states on green |
| `gem/hoop_*.png` | the cut pieces: `whole`, `fallen`, `crest_off`, `crest`, `cat_off`, `cat_on` (neon glow unmixed from the green); `*_gemini.png` = the fallen plates before the CLUB fix |
| `cut_hoop_v1.py` | cuts the sheet into the pieces |
| `fix_club_v1.py` | the break ran through the L ("C UB"): sets the sign's own letters back as CL / UB either side of it. Run after `cut_hoop_v1.py` |
| `sign_anim_v3.py` | the motion, 30 fps, 106 frames: hangs and swings, the chains let go, falls, tilts (ring only, lion and plate rigid), lands, bounces, chains lie down, the lion tips off and flies left (to Don); cut at f36; the PAM-CAT hoop rises on chains from the pavement over the old one, settles, neon flickers on, one eye late (a wink); burgundy disc behind the neon |
| `export_layer_v1.py` | writes `layer_v2/`: `sign_back/` (the fallen ring's far half and the lion while it sits on it), `sign_front/` (everything else), `wash/` (the neon's red light, f76 on), `pam/`, `timing.json` (order, Pam keys, shake f22–f24 for the whole picture) |
| `pam_s1_keys_v1.py` | S1 Pam keys from his Gemini sheets in `s1/`, registered by the shoes to `s1/S1_Pam_green.png` |
| `hoop_work_v1.py` | the layout sheet the Gemini order was painted over |

Order: `cut_hoop_v1.py` → `fix_club_v1.py` → `pam_s1_keys_v1.py` → `export_layer_v1.py`. Checked 2 Jan: a clean copy rebuilds
the pieces and the layers byte for byte; back + front = the whole sign (94 dB); plate + wash + layers + shake = the reviewed frames (54.9 dB).
Layers in the edit, bottom to top: door, `wash`, `sign_back`, Pam, `sign_front`.
