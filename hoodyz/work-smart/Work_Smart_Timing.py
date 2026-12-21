#!/usr/bin/env python3
"""Hoodyz / Work Smart. Editable blocking plan for 30 fps. No film or audio included.

Run with Python 3.10+ and the standard library.
    python3 Work_Smart_Timing.py
    python3 Work_Smart_Timing.py --export next_board
The export directory must be new. This tool never writes to the repo by default.
Frame ranges in this source and the CSV are inclusive. JSON cut ends are exclusive.
Voice durations are budgets. Replace them with measured takes before locking shots.
Rig reference at DITreneris/animator 493ad4f, hoodyz/perfect-date/characters/myai.py
For screen-left arm at body rotation 0, walk=None, bob=0. Tilt only the head in contact.
This pack blocks Hoody and Eva at 560 px. Do not substitute the 740 px cast.py standing height
without recomputing S, the crank target and every stage coordinate.
"""
import argparse
import csv
import json
import math
from dataclasses import dataclass, asdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS, TOTAL, BEAT = 30, 480, 15
WIDTH, HEIGHT = 1080, 1920
HUMAN = 560
GROUND, AI_X, NET_X = 1400, 862, 585
S = HUMAN * 0.6 / 464
HIGH, BOARD, LOW = 1040, GROUND, 1580
NET_DEPTH = 110
WATER, FISH_HALF_H = 1525, 74
SHOE_DROP = 8                           # Sole art below floor_y, from the comfort-zone shoe at this scale.
RADIUS, OFFSET_X, OFFSET_Y = 24, 92, 14  # Local arm units. Positive X here is outward.
PAYOUT = 500.0                          # Geared drum travel in stage px per crank turn.
TRANSFER, NOTICE, RETURN = 165, 210, 450
LABEL_IN, LABEL_BACK = 186, 456
LEAVE, HIDDEN = 274, 298

@dataclass(frozen=True)
class Shot:
    name: str
    f0: int
    f1: int
    view: str
    action: str
    acting: str
    contact: str
    sound: str

SHOTS = (
    Shot("S01",0,44,"LIVE close",
         "Begin high in the net. Track his face down and left on dismount. Crop above the rim.",
         "Smile at lens. Tail taps cheek on F009. Only the near eye blinks.",
         "Minnow stays in left hand. Basket stops F030. Step onto deck F031-044.",
         "And we're back. Two-note sting, tiny wet tick, then the winch winding down."),
    Shot("S02",45,89,"Pier wide",
         "One wide reveals Eva on camera, the host, empty net and MY AI at the winch.",
         "Host waves with right hand, turns to AI and asks under his breath. AI nods.",
         "Hoody at x375. Keep minnow left. Eva grips pan bar. AI starts lowering F075.",
         "Get me a bigger one. Ratchet starts under the last word."),
    Shot("S03",90,134,"Winch detail",
         "Stay on the crank, both cables and water. An enormous fish rises in the same basket.",
         "AI follows the load up. Its free hand prepares the host's wave.",
         "Reverse at F105 with the fish still under water. First breach F110, never by opacity.",
         "Two clicks and a wet heave. Cut the bed as the rim clears the water."),
    Shot("S04",135,179,"Pier wide",
         "Eva physically pans right. She settles on AI and its catch at F165.",
         "Hoody shuts his eyes mid-smile, hand out for a delivery. AI copies his on-air wave.",
         "Same tripod base. Load stops F150 on ratchet. Left claw stays on crank.",
         "Tripod squeak follows movement. Dry stop F165."),
    Shot("S05",180,209,"LIVE pair",
         "The identical broadcast marks now enclose only MY AI and the fish.",
         "AI cheerfully finishes the wave. Fish opens its mouth once, forming a round O.",
         "Red live dot stays fixed. ITS SHOT at F186. One pulse through F200.",
         "Reuse the opening two-note sting, then one small gulp."),
    Shot("S06",210,239,"Host close",
         "Hoody opens his eyes to his empty hand and traces the lens direction.",
         "Right hand still out. Look screen-left to the camera. Smile expires in stages.",
         "Tiny fish remains at left. No prop is handed over.",
         "Drop the music. One minnow tick in the gap."),
    Shot("S07",240,269,"LIVE pair",
         "His sleeve and open palm wave in from the left. A tiny corrective pan excludes them.",
         "AI keeps hosting. Hoody withdraws only after the lens moves.",
         "Use the same arm in the world. Shift framing slightly right, keeping both leads legible.",
         "Repeat the tripod squeak, shorter. No dialogue."),
    Shot("S08",270,314,"Pier wide",
         "Fish jumps forward into the water. Lower the empty net to deck level.",
         "Hoody checks the lens, then the vacancy. AI brakes and waits.",
         "Fish leaves F274, clears the rim F278, draws in front from F278, splashes F297, submerged F298. Rim lowers F280-310. Hoody starts moving right.",
         "Splash, ratchet stop, room for the decision."),
    Shot("S09",315,359,"Boarding medium",
         "Both shoes step into the stationary basket. Only then does he signal up.",
         "Hoody checks his footing and gives a tiny upward point. AI waits for that cue.",
         "First shoe F327. Both F339. Point F345. Cables and rim still through F359.",
         "Two mismatched shoe taps. Silence on the finger."),
    Shot("S10",360,404,"Pier wide",
         "AI turns the same crank. Hoody rises where the big fish was. Hold the full rig.",
         "One small round fish mouth. AI makes the same proud wave. Eva follows the lift.",
         "Both shoes planted on net floor. No pull at head or hood. Top stop F399.",
         "Repeat the fish lift with a lower creak. No comic impact."),
    Shot("S11",405,449,"LIVE pair",
         "Repeat S05 framing, opened vertically for Hoody. AI presents him as the catch.",
         "Deadpan F405-416. At F417 he clocks the lens and raises his tiny fish, smiling.",
         "Both actors and the net stay connected. Return Eva's lens toward the host.",
         "Same gulp. Then no music while he recovers his television smile."),
    Shot("S12",450,479,"LIVE close",
         "Eva takes his close-up. The net is below frame. His role has changed.",
         "Eyes on lens, practiced grin. Prepare the next minnow flick.",
         "Restore HIS SHOT F456 without a pop. F479 and F000 share one full state.",
         "Soft focus click. Leave space for the opening line on playback.")
)
# name, start frame, frame budget, transcript. These are NOT recorded take lengths.
VO = (("h_back", 3, 26, "And we're back."), ("h_bigger", 49, 33, "Get me a bigger one."))
# Start and end are animation keyframes. Gaps are stationary rests.
TRAVEL = ((10,30,HIGH,BOARD), (75,100,BOARD,LOW), (105,150,LOW,HIGH),
          (280,310,HIGH,BOARD), (360,399,BOARD,HIGH))
KEYS = (0,9,30,31,44,45,75,90,100,105,110,135,150,165,180,186,200,209,210,239,240,254,270,274,278,
        280,283,297,298,310,315,327,339,345,359,360,379,399,405,417,440,450,456,479)
# Continuity spikes that are not editorial cuts. Shot starts stay in cut_starts.txt.
IMPACTS = (9,30,44,75,105,110,150,165,186,200,274,278,297,298,310,327,339,345,399,417,456)

def smooth(t):
    return t*t*(3-2*t)

def rim_y(f):
    y = HIGH
    for start, end, a, b in TRAVEL:
        if f < start:
            break
        if f <= end:
            return a + (b-a)*smooth((f-start)/(end-start))
        y = b
    return y

def crank(f):
    """Solve the repo's two 68-unit links, matching hand_at(..., q=-1, pose)."""
    t = math.tau*(rim_y(f)-HIGH)/PAYOUT
    u, v = OFFSET_X+RADIUS*math.cos(t), OFFSET_Y+RADIUS*math.sin(t)
    reach = (u*u+v*v-2*68**2)/(2*68**2)
    if not -1 <= reach <= 1:
        raise ValueError(f"crank target out of reach at {f}")
    elbow = math.acos(reach)
    shoulder = math.atan2(u,v)-elbow/2
    hx, hy = AI_X-S*(72+u), GROUND+S*(v-168)
    return math.degrees(shoulder), math.degrees(elbow), hx, hy

def fish_y(f):
    """Vertical anchor of the big fish. Draw behind water until it breaches.
    At release the fish jumps towards the audience into the foreground sea."""
    if f < 105 or f >= HIDDEN:
        return None
    if f < LEAVE:
        return rim_y(f)+NET_DEPTH-FISH_HALF_H
    t = (f-(LEAVE-1))/24
    return (HIGH+NET_DEPTH-FISH_HALF_H)*(1-t) + (WATER+FISH_HALF_H)*t - 4*345*t*(1-t)

def fish_cleared(f):
    y = fish_y(f)
    return y is not None and y + FISH_HALF_H < rim_y(f)

def first_clear():
    found = [f for f in range(LEAVE, HIDDEN) if fish_cleared(f)]
    return found[0] if found else None

FISH_FRONT = first_clear()

def first_breach():
    for f in range(105, 160):
        y = fish_y(f)
        if y is not None and y - FISH_HALF_H < WATER:
            return f
    return None

FISH_BREACH = first_breach()

def shot_for(f):
    return next(s for s in SHOTS if s.f0 <= f <= s.f1)

def rider_at(f):
    if f <= 30 or f >= 339:
        return "aboard"
    if f < 44:
        return "exit"
    if f < 315:
        return "deck"
    if f < 339:
        return "entry"
    return "deck"

def state(f):
    if not 0 <= f < TOTAL:
        raise ValueError(f)
    a, b, x, y = crank(f)
    front = FISH_FRONT is not None and FISH_FRONT <= f < HIDDEN
    return dict(view=shot_for(f).view, rim_y=rim_y(f), floor_y=rim_y(f)+NET_DEPTH,
                crank_turns=(rim_y(f)-HIGH)/PAYOUT,
                shoulder=a, elbow=b, grip_x=x, grip_y=y, rider=rider_at(f), fish_y=fish_y(f),
                fish_in_front=front,
                label="ITS SHOT" if LABEL_IN <= f < LABEL_BACK else "HIS SHOT",
                pop=LABEL_IN <= f < LABEL_IN+BEAT, live_overlay=shot_for(f).view.startswith("LIVE"))

def lines():
    return [dict(name=n, start=f/FPS, dur=b/FPS, text=t) for n, f, b, t in VO]

def continuity_frames():
    return tuple(sorted(set([s.f0 for s in SHOTS[1:]] + list(IMPACTS))))

def replica_hand_at(x, gy, s, q, pose):
    a, b = pose
    t, r = math.radians(a), math.radians(a+b)
    return x - s*(72 + 68*math.sin(t) + 68*math.sin(r)), gy + s*(-168 + 68*math.cos(t) + 68*math.cos(r))

def load_repo_hand_at():
    """Return myai.hand_at when cairo and the sibling rig are importable."""
    path = HERE.parent / "perfect-date" / "characters" / "myai.py"
    if not path.exists():
        return None, "rig file missing"
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("work_smart_myai", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.hand_at, None
    except Exception as ex:
        return None, f"{ex.__class__.__name__}: {ex}"

def board_payload():
    return {
        "shots.csv": [asdict(s) for s in SHOTS],
        "rig.csv": [dict(frame=f, **state(f)) for f in range(TOTAL)],
        "cuts.json": [[s.name, s.f0/FPS, (s.f1+1)/FPS] for s in SHOTS],
        "lines_plan.json": lines(),
        "keys.json": list(KEYS),
        "cut_starts.txt": ",".join(str(s.f0) for s in SHOTS[1:]) + "\n",
        "continuity.txt": ",".join(str(f) for f in continuity_frames()) + "\n",
    }

def write_board(d, payload):
    def save_csv(name, rows):
        with (d/name).open("w", encoding="utf-8", newline="") as stream:
            w = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    def save_json(name, data):
        (d/name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    save_csv("shots.csv", payload["shots.csv"])
    save_csv("rig.csv", payload["rig.csv"])
    save_json("cuts.json", payload["cuts.json"])
    save_json("lines_plan.json", payload["lines_plan.json"])
    save_json("keys.json", payload["keys.json"])
    (d/"cut_starts.txt").write_text(payload["cut_starts.txt"], encoding="utf-8", newline="\n")
    (d/"continuity.txt").write_text(payload["continuity.txt"], encoding="utf-8", newline="\n")

def check_board(d):
    payload = board_payload()
    missing = [name for name in payload if not (d/name).exists()]
    if missing:
        raise ValueError("board missing " + ", ".join(missing))
    tmp = d.parent / (d.name + ".__check__")
    if tmp.exists():
        raise ValueError(f"remove leftover {tmp}")
    tmp.mkdir()
    try:
        write_board(tmp, payload)
        drift = [name for name in payload if (d/name).read_bytes() != (tmp/name).read_bytes()]
    finally:
        for child in tmp.iterdir():
            child.unlink()
        tmp.rmdir()
    if drift:
        raise ValueError("board drift: " + ", ".join(drift))

def validate(hand_at=None):
    """Optionally pass the renderer's real myai.hand_at to check the pinned arm."""
    def need(ok, msg):
        if not ok:
            raise ValueError(msg)
    need([f for s in SHOTS for f in range(s.f0, s.f1+1)] == list(range(TOTAL)), "frame partition")
    need(all(s.f1-s.f0+1 >= 24 for s in SHOTS), "short shot")
    need(all(shot_for(f).f1 >= f+n-1 for _, f, n, _ in VO), "voice crosses cut")
    need(30 <= NOTICE-TRANSFER <= 60 and TRANSFER < LABEL_IN < NOTICE, "reveal gap")
    need(RETURN < LABEL_BACK < TOTAL, "reset label")
    need(all(rim_y(f)==BOARD for f in [*range(30,46), *range(310,361)]), "unsafe boarding")
    need(BOARD+NET_DEPTH+SHOE_DROP < WATER, "shoes hidden by water at boarding")
    need(LOW+NET_DEPTH <= 1700, "net falls below story area")
    need(state(0)==state(TOTAL-1), "state seam")
    need(list(KEYS)==sorted(set(KEYS)) and KEYS[0]==0 and KEYS[-1]==TOTAL-1, "key index")
    need(all(s.f0 in KEYS for s in SHOTS), "shot without a start key")
    need(FISH_FRONT is not None, "fish never clears the rim")
    need(FISH_BREACH is not None, "fish never breaches the water")
    need(FISH_FRONT in KEYS and FISH_BREACH in KEYS and LEAVE in KEYS, "fish event missing from keys")
    need(fish_y(LEAVE) < fish_y(LEAVE-1), "leave frame still on the plate")
    need(state(43)["rider"]=="exit" and state(44)["rider"]=="deck", "dismount state")
    need(state(338)["rider"]=="entry" and state(339)["rider"]=="aboard", "boarding state")
    need(all(not state(f)["fish_in_front"] for f in range(LEAVE, FISH_FRONT)), "fish in front before it clears the rim")
    need(all(state(f)["fish_in_front"] for f in range(FISH_FRONT, HIDDEN)), "fish drops behind the rim after the jump")
    need(all(not (fish_cleared(f) and not state(f)["fish_in_front"]) for f in range(TOTAL)), "cleared fish still behind the rim")
    need(fish_y(105)-FISH_HALF_H >= WATER, "fish appears above water")
    need(fish_y(FISH_BREACH-1)-FISH_HALF_H >= WATER, "breach frame is late")
    need(fish_y(297)-FISH_HALF_H > WATER-85, "splash hides too much fish")
    need(all(0 <= f < TOTAL for f in KEYS), "key out of range")
    need(all(0 <= f < TOTAL for f in IMPACTS), "impact out of range")
    source = "passed hand_at"
    if hand_at is None:
        repo_hand_at, err = load_repo_hand_at()
        if repo_hand_at:
            hand_at, source = repo_hand_at, "repo hand_at"
        else:
            hand_at, source = replica_hand_at, f"replica hand_at ({err})"
    angles, errors = [], []
    for f in range(TOTAL):
        a, b, hx, hy = crank(f)
        need(0 <= a <= 165 and -140 <= b <= 140, f"angle clamp at {f}")
        x, y = hand_at(AI_X, GROUND, S, -1, (a, b))
        errors.append(math.hypot(x-hx, y-hy))
        angles.append((a, b))
    need(max(errors) < 1e-6, "grip drift")
    print(f"PASS  {len(SHOTS)} shots, {TOTAL} frames, {TOTAL/FPS:.2f} s, reveal lead {NOTICE-TRANSFER} frames")
    print(f"PASS  modeled endpoint states match. Grip max error {max(errors):.3g} stage px via {source}")
    print(f"PASS  fish leave F{LEAVE}, breach F{FISH_BREACH}, clear F{FISH_FRONT}, hidden F{HIDDEN}")
    for name, vals in zip(("shoulder", "elbow"), zip(*angles)):
        print(f"      {name} {min(vals):.2f}..{max(vals):.2f} degrees")
    print("Pending: drawings, camera occlusion, recorded takes, pixel seam, audience test and encoded QA.")

def export(d):
    d.mkdir(parents=True, exist_ok=False)
    write_board(d, board_payload())
    (HERE/"lines.json").write_text(json.dumps(lines(), indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    print("Exported", d)

if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--export", type=Path, help="New directory for the provisional board, times and rig.")
    args = p.parse_args()
    validate()
    board = HERE/"board"
    if board.exists():
        check_board(board)
        print("PASS  board matches the timing source")
    lines_path = HERE/"lines.json"
    if lines_path.exists():
        if json.loads(lines_path.read_text(encoding="utf-8")) != lines():
            raise ValueError("lines.json drift")
        print("PASS  lines.json matches the timing source")
    if args.export:
        export(args.export)
