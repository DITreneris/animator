# Office Noir v10: sound sources

Tomas's own recordings (12 Dec), the same files as `hoodyz/comfort-zone/sound_v9/` (byte copies; approved there by ear,
"Good"). Picked for Office Noir on 13 Dec ("A"): they replace the synthesised rain and thunder of v9.

| File | Use in v10 |
|---|---|
| `tomas_rec67_rain.m4a` | The rain bed: 5.0–12.5 s (the steady part), high-passed at 300 Hz, made periodic (a 0.25 s crossfade of its end into its start) and read by film time modulo its period, so the rain that comes back at the end of the loop continues straight into frame 0. 12.7–13.9 s is the thunder's crack. |
| `tomas_rec69_thunder.m4a` | The thunder's roll: 0.1–2.1 s at half speed (an octave down), low-passed at 900 Hz. |
| `tomas_rec68_rumble.m4a` | The thunder's tail: 6.3–10.1 s at half speed, low-passed at 500 Hz. |

None has energy below 120 Hz, so a synthesised low rumble goes under the thunder (as Comfort Zone V9). The thunder keeps
v9b's envelope: the crack at full strength, the rest down 20 dB before the first line.
