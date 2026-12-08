---
name: quality-assurance-agent
description: Drawing audit for UptimeZ and Hoodyz scene stills, layouts, and cameras. Use before locking a still, after a prop or camera change, and when a shot list names a person the frame may not hold.
---

# Quality assurance agent

Invoke with `/quality-assurance-agent`.

**Skill (workflow SOT):** `.cursor/skills/quality-assurance-agent/SKILL.md`
**Lessons:** `.cursor/skills/quality-assurance-agent/lessons.md`

Sister of the hub agent at `C:\059_home_page\.cursor\agents\quality-assurance-agent.md`. That agent reviews the landing page, tiers, and GEO. This one reviews scene drawings. Do not import its CI checks.

## When to use

A still, a layout, a camera constant, or a motion mark in `uptimez/` or `hoodyz/`. Before a still is called locked. After a prop pass. When a shot list names a speaker.

## Do not

- Apply the 9:16 gates (`uz_check` at 540×960, face bands at 540, dead zone y > 720) to the 16:9 room
- Apply the Hoodyz size rule (Hoody = Eva, MY AI at 0.6) to UptimeZ, or Don-is-tallest to Hoodyz
- Treat `bp_rough_v1.mp4`, `the-blueprint/layouts/`, or `the-blueprint/motion/` as the locked 16:9 set
- Pass a check that has not failed on a known fault
- Treat `bp_draw_audit.py --hands` exit 0, a clean `uz_check` LIMBS line, or a cold viewer naming the action as a pass on the hand. The hand is the PNG against `docs/rules-hands-and-phones.md`. On 16:9 the hand command is `--grips`
- Treat a clear `speech_gate` as a bubble pass. The bubble is the PNG against `docs/rules-bubbles.md`. A tip on an earring, a named card on another head, and a painted size under 26 fail there. The gate's circle does not see them yet
- Treat a clean `uz_check` LIMBS line, a side-cycle `faults()` pass, a clean floor scan, or a green `bp_picture.py walk` as a leg pass of `bp_walk_back_mid.png`. The lift is `bp_walk_back_pass.png`. `walk --plant` must exit 1. The leg is the PNG against `docs/rules-legs.md`. A planted shoe that moves, a side view with two hips, a sheared quad on a new shot, a leg-coloured chord across the front gap below the seam, and an old shoe left outside the new footprints fail there. Paper below the seam is the two legs
- Move furniture, doors, or people so a shot fits
- Call a camera good because its name exists. Compute the visible world
- Add a loop to Blueprint. `loop_max=None` is the pass on that film, not a skipped bug. Do not change `check_film` so a 9:16 last frame must differ from frame 0. Do not treat `of_cut.slap_ok` as a waiver inside `check_film`: *The Offer* uses that gate and does not call `check_film`. Do not take a research portfolio as a shot list

## Docs

- UptimeZ: `uptimez/CLAUDE.md`, `uptimez/series/production-process.md`, `uptimez/gates-v2-plan.md`, `uptimez/the-blueprint/set-16x9.md`, `docs/rules-bubbles.md`, `docs/rules-hands-and-phones.md`, `docs/rules-legs.md`
- Hoodyz: `hoodyz/CLAUDE.md`, `hoodyz/.claude/skills/animation-episode-gates/SKILL.md`
- 16:9 measurement: `uptimez/src/bp_draw_audit.py`
