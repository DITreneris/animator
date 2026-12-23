# Season 2 · Runway pack v1 — plan (20 Dec 2026)

Paper only: no credits spent. The reusable 4 s Runway shots for season 2, in the order Tomas set ("nuo 5, nes reikės 01
ir 03, o paskui kiti"): **the extinguisher first** (E01 and E03 need it), then the rest by the first episode that needs
them. Method: the `runway-shot-from-canon` skill and lesson 300 (E17: eleven takes, three code shots). Episode needs from
`season-2-concept-v3.md` §4 and `episodes/01-breaking/e01-breaking-concept-v3.md`.

## Rules for the whole pack

1. **A Runway take bakes its background.** A take is reusable only as (a) a close insert on a neutral surface, (b) a shot
   on a locked set that recurs, (c) a TV picture (the broadcast is a video texture on every screen), or (d) an element
   shot on a **flat plate** and keyed onto any set. (d) is untested in the repo: P5 tests it first.
2. **Keys are ours and canon**: the room in its own process at 2x, the cast after `canon_enforce.setup()`, hands from the
   job table or Gemini cut-outs. Never a silhouette rig (Runway copies the hands it gets).
3. **Runway does the organic motion only.** Reflex timing (someone notices, then acts), holds, poses, steam, smoke,
   stamps and counters are code (lesson 300: Runway reversed 2.2's reflex).
4. **One mover per take** where possible; times in the prompt; "locked static camera, no zoom, no pan"; native audio off.
5. **Every spend: Tomas's yes with the price.** Seedance 2.6, 720p: 4 s = 128 credits, 5 s = 160.
6. Read every take as a grid (0–4 s every 0.4 s), then at full size on hands and props; log it; cut it as footage.

## Order and budget

| Order | # | Shot | First needed | Other episodes | Takes (est.) | Credits (est.) |
|---|---|---|---|---|---|---|
| 1 | **P5** | **Pam fires the extinguisher** (flat-plate element) | **E01** (0:01 and the loop) | **E03**, any "Pam fixes it" gag, E16–17 ring | 1 + 1 retake | 256 |
| 2 | P4 | The Client fixes it (screwdriver, close insert) | E01 (LIVE CALL) | E03, E14 (the wrench), the D16 motif | 1 + 1 | 256 |
| 3 | P3 | Ruby's on-air life (sip, laugh, lean to a guest) | E01 | all 18 (TV texture on every screen) | 2–3 | 384 |
| 4 | P7 | Walk-ins on the building set (Ruby arrives) | E03 | E04, E06 (neighbours), E10, E14 | 1–2 per character | 256 |
| 5 | P8 | The wine arc onto Ruby's dress (terrace) | E03 (0:01) | — (one-off, listed for E03) | 1 + 1 | 256 |
| 6 | P1 | The signature (Client's hand, pen) — **made** (23 Dec, 1 take, 128): overhead insert, the flourish 1.45–2.85 s, no page turn | E04 7.2 | E05–E09, E15, E18 (`runway/reusable/sign-and-pen/`) | done | 128 |
| — | **P10** | **The pen handover** (the Client takes Don's pen without looking, eyes on the TV) — **made** (23 Dec, 1 take, 128) | E04 7.1 | every contract: with P1 it is the 3.2 s signing piece per client, seal by client (`build_library_v1.py`) | done | 128 |
| 7 | P2 | Paper flies (the contract unrolls, pages lift) | E04 (0:01) | E09, E11, E15 | 2 | 256 |
| 8 | P6 | Coffee splashes the screen glass (from inside a TV) | first split bridge use | every TV, every set | 1 | 128 |
| — | **P9** | **The throne ride** (Pam and the robot ride the gold throne; two loop takes, green screen) — **made** (bloopers, 22 Dec) | the bloopers | **D84:** background crossings E05, E09, E14; payoff E18 (`runway/reusable/throne-ride/`; D81 card fix and 9:16 fit first) | done | 0 |
| | | | | | **total** | **about 2,000** |

P8 is new against the first list: E03's 0:01 is a liquid arc, so it belongs here.

## P5 · Pam fires the extinguisher — the first shot, in detail

**What it must give.** E01 beat 1 (0:00–0:02.5) and beat 10 (the loop): Pam beside Ruby on the studio sofa fires at the
steam from Ruby's mug; Ruby ends in foam, smile intact. E03 needs the same burst on the terrace (Tomas, 20 Dec). One take
must serve both → **shoot Pam and the burst as an element on a flat plate**, composite onto each set.

**Split of the work (rule 3):**

| Part | Made by | Why |
|---|---|---|
| Steam rising from the mug | code (`bld`'s puff clouds: rims, shade, body) | small atmosphere |
| Pam's eyes lock on the mug, the arm comes up | code (a hold, the canon pose) | a reflex: Runway would reverse it |
| **The burst: the nozzle kicks, the foam jet, the cloud** | **Runway** | organic, many-part |
| Ruby covered in foam, smile intact; the lump that stays | code (a foam state sheet on her rig/library frame) | a state, reused in every later Ruby shot of E01 |

**Steps.**

1. **Hand row.** The job table has no row for holding an extinguisher. Read `HANDS.md` and §0 of
   `docs/rules-hands-and-phones.md`; propose the row (two hands: the handle squeezed, the hose held toward the target);
   Tomas approves. The prequel's two Pam shots (Runway, from Tomas's own tool) are the look reference.
2. **Gemini paint of Pam's hands on the extinguisher**, on her canon work frame (Pam's rig after `canon_enforce.setup()`,
   seated pose of the studio sofa, the extinguisher prop from the prequel), prompt self-contained (no "first image").
   Keep Gemini's picture, put our canon arms back with a box mask (skill §2).
3. **The work frame for Runway:** Pam alone, on a **flat plate** of one colour far from her palette (pure green
   #00FF00 checked against her skin, hair, outfit and the extinguisher's red), 9:16, the same scale and position she will
   have on the studio sofa. Show it to Tomas before any spend.
4. **The key test (rule 1d), the same take:** after the take, key the plate in code (`cv2` chroma, a 2 px choke, the
   cartoon outline kept) and lay it on (a) the studio and (b) the terrace stills. If the edges or the foam cloud's soft
   parts fail, the fallback is two takes, one per set (+128).
5. **Runway request** (Tomas's yes with the price, 128): first frame = the work frame; prompt: flat 2D cartoon, paper
   cut-out, thick dark-brown outlines, no shading; locked static camera, no zoom, no pan; "at about 0.3 s she squeezes
   the handle; a thick white foam jet shoots from the hose to the right for about 1.5 s, then a cloud of foam hangs and
   falls"; "only the foam and her hands move; keep her face, clothes and the extinguisher exactly as drawn"; "keep the
   background one flat green, no shadows on it"; no new people, no text; audio off.
6. **Read the take** (grid + full size on hands, nozzle, foam edges), log it (`rw_p5_v1_grid.png`), cut it (in/out,
   speed) to beat 1's 0.6–1.4 s burst.
7. **Composite** onto the studio still with the code steam before and the foam state after; show the PNGs of beats 1 and
   10 before any render.

**Blocked on / needed first.** The studio set: O14 is closed as DOWNTIME re-dressed, and that re-dress sheet does not
exist yet (`host_s2.studio_ruby2` is the proposal). The flat-plate element can be shot before it; the composite cannot.
The terrace still for E03 exists as a draft (`series/terrace-set.md` on `uptimez-the-big-bang-v4`).

## The others (outline; each gets its own detail section before its turn)

| # | Key frame | Hands / design needed first | Note |
|---|---|---|---|
| P4 | Close insert: the Client's hand, screwdriver, the remote on the CEO desk | **new Gemini paint** (the Client's hand with a tool) + a job-table row | an insert: background is the desk, reusable for the wrench (E14) by a second take |
| P3 | Ruby in her studio, medium, from the library frames | library exists (R01–R16, R09b, R16b) | talking and blinking stay code; Runway only for the organic moments; clips used as TV textures |
| P7 | Ruby walking in on the building set (Coming to the Meeting street/lobby) | her walk legs: the canon front legs | the neighbours (D15) **have no design yet**: design before any walk-in of theirs |
| P8 | The terrace: the spoon hits the glass, the wine arcs onto Ruby's dress | Sofía's Gemini S2 hands; the spoon hand: a row | first + last frame (the stain must land on the dress) |
| P1 | Close insert: the Client's hand signs, the page turns | **new Gemini paint** (pen grip) + a row | the page stays blank-ish; names and the MENTIONED stamp are code overlays, so one take serves every sale |
| P2 | The contract unrolls to the client's shoes; pages lift off a desk | the desk and shoes from the canon | first + last frame (lesson 300, 9.1: a page landing on its mark) |
| P6 | Coffee splashes the inside of a TV's glass, the picture behind it | the locked TV (`split_s2_v1.tv`) | one take, laid into every TV |

## Code, not Runway (listed so nobody spends on them)

The MENTIONED stamp and the counter · split and LIVE CALL · Don's wave and open arms · the robot's bow with the cup ·
chairs sliding (E08), the throne reclining (E18) · the stack of contracts (E09) · steam and smoke · Ruby's talking and
blinking · any reflex gag.

## Next

1. Tomas approves this order.
2. P5 step 1: the extinguisher hand row, then the Gemini prompt for Pam's hands.
