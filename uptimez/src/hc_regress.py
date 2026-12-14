"""Happy Compliance v12, stage 0: the regression check (happy-compliance/happy-compliance-plan-v1.md, stage 0).
The pattern of tg5_regress.py (Raises v5), reused: v12 is built from new files only, and this proves nothing approved
moved.

  FILES   no file tracked at the baseline commit is modified (git), except ALLOWED (listed for review). The xmas modules
          (xmas_set, santa_robot, pam_xmas*, sofia_xmas, don_xmas, xmas_bubbles) are imported by Raises for Everyone,
          Mandatory Fun, Secret Santa, Office Noir (pam_on*), Office Noir 4 (on4_cast*), The Onboarding (acts_ob*),
          Daddy's Home (dh_anim3_v8) and their sheets: their code and the rigs' code stay byte-identical.
  FRAMES  frames of the approved films that draw through engine_v with those rigs (FILMS), rendered in a fresh process
          and hashed on the raw pixels: identical to the baseline. v11 itself: frame 0, the middle of every panel, the
          last frame (the seam pair); the others: six frames spread over the film.
  LEAK    the same frames rendered in a process that first imported v12 (hc_canon on and off, one hc_scenes frame),
          once those modules exist: identical. A leaked hook (kit.HAND, a rig patch) shows here.
  CANON   tools/canon_sync.py and the canon self-tests (canon_enforce, canon_hands, canon_picture) exit 0, or fail only
          as they already did at the baseline (KNOWN, reported, not fixed here).

Usage (from uptimez/src):
  python3 hc_regress.py baseline        write ../happy-compliance/regress/baseline.json
  python3 hc_regress.py check           exit 1 on any difference
  python3 hc_regress.py plant           each check must FAIL on its planted fault (exit 0 only if all plants fail)
"""
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UZ = os.path.dirname(HERE)
REPO = os.path.dirname(UZ)
OUT = os.path.join(UZ, "happy-compliance", "regress")
BASE = os.path.join(OUT, "baseline.json")
FPS = 30

# approved engine_v film modules that draw with the xmas or Thanksgiving rigs (the xmas modules sit on the TG rigs)
FILMS = ["xmas_anim11", "tg_anim5", "mf_anim6", "ss_anim6", "iwry_v3"]
SEAM_FILM = "xmas_anim11"
ALLOWED = {"uptimez/README.md", "uptimez/build.sh", "uptimez/INDEX.md",   # v12's row and target, shown for review
           # the canon pull to uptimez 09218a9 for edition 2026-12-13 (Tomas 14 Dec, "darom" on A): through
           # tools/canon_sync.py, which learned the two new canon files; approved films keep their pinned editions
           "tools/canon_sync.py", "uptimez/canon.lock", "uptimez/src/canon_hands.py", "uptimez/src/canon_picture.py",
           "docs/rules-hands-and-phones.md"}


def frames_for(mod_name, dur, panels):
    n = int(round(dur * FPS))
    if mod_name == SEAM_FILM:
        fr = {0, n - 1}
        fr |= {min(n - 1, int(round((t0 + t1) / 2 * FPS))) for t0, t1, _ in panels}
        return sorted(fr)
    return sorted({int(round(i * (n - 1) / 5)) for i in range(6)})


# ---------------------------------------------------------------------------------------------------- the worker
def worker(mod_name, mode):
    sys.path.insert(0, HERE)
    import importlib
    import cairo
    import engine_v
    import kit
    if mode == "leak":
        try:
            import hc_canon
        except ImportError:
            hc_canon = None
        if hc_canon is not None:
            hc_canon.enable()
            try:
                import hc_scenes as drawn
                if hasattr(drawn, "DURATION"):
                    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
                    for f in (0, 300, 600):
                        if f < int(drawn.DURATION * FPS):
                            engine_v.render(drawn, f, s)
                else:                                    # 14 Dec: hc_scenes is a shot list, not an engine_v film:
                    import hc_stage2 as S2               # one shot of each kind through shot_frame (people, the robot,
                    S2._measure(); drawn._poses()        # a special, a line), as the docstring says
                    for sh in drawn.SHOTS:
                        if sh["n"] in (7, 10, 13, 18):
                            drawn.shot_frame(dict(sh))
            except ImportError:
                pass
            hc_canon.disable()
    mod = importlib.import_module(mod_name)
    if mode == "plant":                              # a hook left behind: every person's hand goes through it
        kit.HAND[0] = lambda k, hx, hy, w, skin, seed, d, side: kit.ellipse(k, hx, hy, w, w, (1, 0, 0), seed)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
    out = {}
    for f in frames_for(mod_name, mod.DURATION, mod.PANELS):
        engine_v.render(mod, f, surf)
        surf.flush()
        out[str(f)] = hashlib.md5(bytes(surf.get_data())).hexdigest()
    print(json.dumps(out))


def run_worker(mod_name, mode):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "_worker", mod_name, mode], cwd=HERE,
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{mod_name} ({mode}) failed:\n{r.stderr[-2000:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


# ---------------------------------------------------------------------------------------------------- the checks
def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=True).stdout


def files_check(sha, extra=()):
    changed = set(git("diff", "--name-only", sha).split()) | set(extra)
    return sorted(c for c in changed if c not in ALLOWED), sorted(c for c in changed if c in ALLOWED)


def canon_check():
    bad = []
    r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "canon_sync.py")], cwd=REPO, capture_output=True,
                       text=True)
    if r.returncode:
        bad.append("canon_sync: " + (r.stdout + r.stderr).strip().splitlines()[-1])
    for t in ("canon_enforce.py", "canon_hands.py", "canon_picture.py"):
        r = subprocess.run([sys.executable, t], cwd=HERE, capture_output=True, text=True)
        if r.returncode:
            bad.append(f"{t}: exit {r.returncode}: " + ((r.stdout + r.stderr).strip().splitlines() or ["?"])[-1])
    return bad


def frame_diff(base, got):
    return [f for f in base if got.get(f) != base[f]]


def baseline():
    os.makedirs(OUT, exist_ok=True)
    sha = git("rev-parse", "HEAD").strip()
    known = canon_check()
    data = {"commit": sha, "known_canon": known, "films": {m: run_worker(m, "cold") for m in FILMS}}
    with open(BASE, "w") as fh:
        json.dump(data, fh, indent=1)
    n = sum(len(v) for v in data["films"].values())
    for k in known:
        print(f"  KNOWN before v12 (reported, not fixed here): {k}")
    print(f"baseline: commit {sha[:7]}, {len(FILMS)} films, {n} frames -> {os.path.relpath(BASE, REPO)}")
    for m, v in data["films"].items():
        print(f"  {m:12s} {len(v):2d} frames  {', '.join(sorted(v, key=int))}")


def check(mode_frames="cold", leak=True, extra_files=(), quiet=False):
    data = json.load(open(BASE))
    faults = []
    bad, allowed = files_check(data["commit"], extra_files)
    faults += [f"FILES  modified: {b}" for b in bad]
    for m in FILMS:
        for mode in ([mode_frames] + (["leak"] if leak else [])):
            d = frame_diff(data["films"][m], run_worker(m, mode))
            if d:
                faults.append(f"FRAMES {m} ({mode}): {len(d)} of {len(data['films'][m])} frames differ, e.g. {d[:4]}")
    known = set(data.get("known_canon", []))
    for b in canon_check():
        if b in known:
            print(f"  known before v12: {b}") if not quiet else None
        else:
            faults.append("CANON  " + b)
    if not quiet:
        for a in allowed:
            print(f"  allowed edit (review it): {a}")
        print("\n".join(faults) if faults else "check: all green (FILES, FRAMES, LEAK, CANON)")
    return faults


def plant():
    """Each planted fault must make check() fail on its own channel."""
    ok = True
    f = check(mode_frames="plant", leak=False, quiet=True)                      # a leaked hand hook
    hit = any(x.startswith("FRAMES") for x in f)
    print(f"plant FRAMES (kit.HAND left set): {'caught' if hit else 'MISSED'}"); ok &= hit
    f = check(leak=False, extra_files=["uptimez/src/xmas_set.py"], quiet=True)  # an edited xmas module
    hit = any("xmas_set.py" in x for x in f)
    print(f"plant FILES (xmas_set.py edited): {'caught' if hit else 'MISSED'}"); ok &= hit
    r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "canon_sync.py"), "--plant"], cwd=REPO,
                       capture_output=True, text=True)
    hit = "edited copy caught" in r.stdout + r.stderr
    print(f"plant CANON (canon_sync --plant): {'caught' if hit else 'MISSED'}"); ok &= hit
    print("plants: all caught" if ok else "plants: a check MISSED its fault")
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "_worker":
        worker(sys.argv[2], sys.argv[3])
    elif cmd == "baseline":
        baseline()
    elif cmd == "check":
        sys.exit(1 if check() else 0)
    elif cmd == "plant":
        sys.exit(0 if plant() else 1)
    else:
        sys.exit(__doc__)
