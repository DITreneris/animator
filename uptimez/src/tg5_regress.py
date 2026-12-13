"""Raises for Everyone v5, step 0: the regression check (raises-for-everyone/tg-v5-plan.md, section 2).

v5 is built from new files only. This script proves that nothing approved moved:

  FILES   no file tracked at the baseline commit is modified (git), except ALLOWED, which is listed for review.
          Every film that imports the Thanksgiving rigs (Mandatory Fun, Secret Santa, The Best Candidate, Daddy's
          Home, Office Noir, Happy Compliance, episode 16 ...) is covered here: their code and the rigs' code are
          byte-identical, and each build runs in its own process.
  FRAMES  frames of the approved films that draw with the TG rigs through engine_v (FILMS), rendered in a fresh
          process, hashed on the raw pixels: identical to the baseline.
  LEAK    the same frames rendered in a process that first imported tg_canon, switched it on and off, and drew one
          frame of tg_anim5 (when those modules exist): identical. A leaked hook (kit.HAND, a rig patch) shows here.
  CANON   tools/canon_sync.py and the canon self-tests (canon_enforce, canon_hands, canon_picture) exit 0.

Usage (from uptimez/src):
  python3 tg5_regress.py baseline        write ../raises-for-everyone/regress/baseline.json
  python3 tg5_regress.py check           exit 1 on any difference
  python3 tg5_regress.py plant           each check must FAIL on its planted fault (exit 0 only if all plants fail)
"""
import hashlib
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UZ = os.path.dirname(HERE)
REPO = os.path.dirname(UZ)
OUT = os.path.join(UZ, "raises-for-everyone", "regress")
BASE = os.path.join(OUT, "baseline.json")
FPS = 30

# the approved, current engine_v modules that draw with don_tg / pam_tg / sofia_tg / robot_tg / tg_set / tg_sb
FILMS = ["tg_anim4", "mf_anim6", "ss_anim6", "xmas_anim11", "iwry_v3"]
ALLOWED = {"uptimez/README.md", "uptimez/build.sh", "uptimez/INDEX.md"}     # v5's row and target, shown for review


def frames_for(mod_name, dur, panels):
    n = int(round(dur * FPS))
    if mod_name == "tg_anim4":                       # frame 0, the middle of every panel, the last frame (the seam pair)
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
            import tg_v5 as tg_canon                 # every v5 layer (cloth, canon hands, canon office)
        except ImportError:
            try:
                import tg_canon
            except ImportError:
                tg_canon = None
        if tg_canon is not None:
            tg_canon.enable()
            try:                                      # draw with the canon on: tg_anim5, or v4's frames through tg_canon
                import tg_anim5 as drawn
            except ImportError:
                import tg_anim4 as drawn
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
            for f in (15, 330, 600, 1000):
                engine_v.render(drawn, f, s)
            tg_canon.disable()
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
    """canon_sync plus the self-tests. Faults already present at the baseline (KNOWN in baseline.json) are reported,
    not counted: v5 must not add one."""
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
        print(f"  KNOWN before v5 (reported, not fixed here): {k}")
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
            print(f"  known before v5: {b}") if not quiet else None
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
    f = check(leak=False, extra_files=["uptimez/src/don_tg.py"], quiet=True)    # an edited rig
    hit = any("don_tg.py" in x for x in f)
    print(f"plant FILES (don_tg.py edited):   {'caught' if hit else 'MISSED'}"); ok &= hit
    r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "canon_sync.py"), "--plant"], cwd=REPO,
                       capture_output=True, text=True)
    hit = "edited copy caught" in r.stdout + r.stderr                          # its own plant; the clean side may
    print(f"plant CANON (canon_sync --plant): {'caught' if hit else 'MISSED'}")  # be red by a KNOWN drift
    ok &= hit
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
