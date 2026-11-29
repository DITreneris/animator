---
description: Audit a scene still. Measure who is inside the camera, then look at the picture at full size.
---

# /quality-assurance-agent

Read `.cursor/skills/quality-assurance-agent/SKILL.md` and follow it. The agent file is `.cursor/agents/quality-assurance-agent.md`. Do not use the hub QA agent. That one reviews a landing page.

## Preflight

Name the frame before measuring. The user may pass a still path, a shot id, or both. If they pass nothing, use the still open in the editor. If none is open, ask which frame.

| Picture | Checker | Set |
|---|---|---|
| UptimeZ 9:16 | `uptimez/src/uz_check.py` | `uptimez/series/front-desk-set.md` |
| Blueprint 16:9 | `uptimez/src/bp_draw_audit.py` | `uptimez/the-blueprint/set-16x9.md` |
| Hoodyz | `hoodyz/qa.py` | `hoodyz/CLAUDE.md` |

`uz_check.py` is the wrong checker for a 16:9 still. GV face bands at 540 px are the wrong bands for S0. There is no color-contrast gate. Do not invent one in the report.

## Plan

1. Read the set file, the shot row, and this skill's `lessons.md`.
2. Run the checker for that picture. A Blueprint run is live, then `--plant`. A hand or a phone also runs `--grips`, then `--grips --plant`. `--hands` exit 0 is the old box check. It does not clear the hand. A Blueprint step back also runs `python bp_picture.py walk`, then `walk --plant`. `walk` exit 0 is `bp_walk_back_pass.png`. It does not clear `bp_walk_back_mid.png`. `--plant` must exit 1.
3. Open the PNG at full size. Crop the detail the change touches. A hand is judged against the job table in `docs/rules-hands-and-phones.md`. A bubble is judged against the place table in `docs/rules-bubbles.md`. A clear `speech_gate` does not clear a tip on an earring, a named card on another head, or a painted size under 26. A leg is judged against the job table in `docs/rules-legs.md`. A clean `uz_check` LIMBS line does not clear a planted shoe that moves. A green `walk` does not clear `bp_walk_back_mid.png`.
4. Report one table. Do not edit the set, the camera, or a character unless the user asked for a fix.

## Commands

Blueprint, from PowerShell. The interpreter is the one named in `set-16x9.md`. An inline `python -c` through `wsl` loses the script, so use the file.

```
wsl -e bash -lc 'cd /mnt/c/04_animator/uptimez/src && /tmp/bpvenv/bin/python bp_draw_audit.py; echo live=$?; /tmp/bpvenv/bin/python bp_draw_audit.py --plant; echo plant=$?'
```

Live exits 0 on the current room. `--plant` must exit 1. A check that fails shot 01, the falling frame, is a bad check. Do not weaken a row so the script exits 0.

9:16 uses `uz_check.py` on that episode's scene file. Hoodyz uses `hoodyz/qa.py`. Do not mix their numbers.

## Verification

Look at the still at full size after the script. A passing script is not a pass. Six frames when the shot moves. A viewer who names the action ("he shreds the page", "she holds the card") has answered the story. The hand fails when the shape is not the job, when a second hand sits on the wrist, when the sleeve is one stroke, or when the phone is a rectangle. The bubble fails when the tip is on a prop on the cheek, when a named card covers another head, or when the painted size is under 26 or the line is more than three rows.

## Summary

One table. A row needs a file, a shot id, and a number. Result is `ok`, `partial`, `fail`, or `disagree`.

| Check | Result | Evidence |
|---|---|---|
| Shot, what | ok | file, the number, the camera |

Under the table, two or three causes. Then name any row that would undo a lock Tomas already made. Do not move furniture, doors, or people so a shot fits.

## Next

A geometry miss is a camera or a mark, measured again before it is written into the set file. A 7-out-of-10 note about pants, a new plant, or a thinner desk is not this command's fix list.
