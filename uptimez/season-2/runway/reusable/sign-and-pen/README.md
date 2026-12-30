# Reusable asset: signing and the pen handover (Runway, 23 Dec)

Two Runway takes made for E04 *The First Contract* and kept for every contract scene in season 2 (Tomas, 23 Dec:
"darom reusable"). Office of the CEO, the Client in his chair, Don with the pen. 9:16, 720×1280, 24 fps, 4 s,
seedance-2.6, no audio. Read them with `takes.py` (usable spans and marks are there); mp4s stay out of git.

| Take | Keys (first → last) | What happens | Use |
|---|---|---|---|
| **P1** signing (`p1_take_v1.mp4`) | `p1_first` → `p1_last` (from Gemini order 49 take 1, `keys_v1.py`) | 0.8–1.4 s pen to the line's left end; **1.45–2.85 s** the flourish, ink behind the tip; then hold | E04 7.2 (`e04_client_sign_cut_v1.py`, 1.45–2.85 s in 1.0 s) |
| **P10** handover (`p10_take_v1.mp4`) | `p10_first` (Gemini order 50: hand on the armrest) → `p10_last` (order 48 take 1: holding the pen) | eyes stay up on the TV throughout; 0.5–1.2 s the near hand leaves the armrest and reaches blind; **1.6–1.9 s** fingers close on the pen's upper part, Don holds the lower end; still from 2.4 s | E04 7.1 (`e04_client_take_cut_v1.py`, 0.3–2.5 s, real speed, pushed 1.32×) |

## Watch

- P10: frame 0 is framed a touch wider, and frames 93–96 snap toward the end key: `takes.frames` refuses anything
  outside 0.04–3.83 s.
- Don's face sits in the button rail at full frame: every 9:16 use pushes in (E04: 1.32× about the left edge, y 545).
- The contract's words are not in the takes: lay them on with `e04_sign_insert_v1.overlay` (title block, ruled lines,
  the guarantee seal `split/s2_guarantee_seal.py`, client by episode: flowers, bagel, dentist, downtime).
- The Client's look stays up at the TV in both takes: that is the gag (he signs what he never reads). A use where he
  must look down needs a new take.

Credits and task ids: `../../runway-ledger-v1.md` (P1, P10).

## Library: the signing piece per client (`build_library_v1.py`, Tomas 23 Dec)

`library/contract_sign_<client>_v1.mp4`, 1080×1920, 30 fps, 96 frames (3.2 s), no sound: 7.1 handover (2.2 s) hard cut
to 7.2 signing (1.0 s), the contract carrying that client's guarantee seal. Clients: `flowers` (Flora), `bagel`
(Benny, E04), `dentist` (Otto), `downtime` (the TV / Ruby). The end is open: `..._last.png` is the last frame, for
whatever is glued after it (Ruby's show, Mr. Vale's podcast...). Rebuild with `python3 build_library_v1.py [client]`.
Check sheet: `library/library_check_v1.png` (not for commit).
