"""One Star v32, stage 0: the regression check (customer-success/one-star-plan-v32.md, stage 0).
Reused from hc_regress.py (Happy Compliance v12), which reused tg5_regress.py (Raises v5): v32 is built from new
files only (os32_*), and this proves nothing approved moved while it is built in the canon room.

  FILES   no file tracked at the baseline commit is modified (git), except ALLOWED (listed for review).
  FRAMES  stills of the approved films already drawn in the canon room, rendered in a fresh process and hashed:
          Happy Compliance v12 (hc_scenes.shot_frame, six shots without a stored key frame: the room, Sofía, Pam,
          Don, the robot in the 9:16 view) and E16 Approved. board v4 (rv_board4.still, four shots: the night room,
          Father, the Client, Pam). Identical to the baseline.
  LEAK    the same stills rendered in a process that first imported v32's modules (os32_set, os32_scenes) and drew
          one frame of each, once those modules exist: identical. A leaked hook (kit.HAND, a rig patch) shows here.
  CANON   tools/canon_sync.py and --behind <uptimez checkout> (if UPTIMEZ_SRC or ../../../uptimez is there), and the
          canon self-tests (canon_enforce, canon_hands, canon_picture) exit 0, or fail only as at the baseline.

The baseline commit is checked by content, not by history (the clone may be shallow): the md5 of every tracked code and
text file (CODE_EXT) at the baseline is stored, and FILES compares the working tree with it.

Usage (from uptimez/src):
  python3 os32_regress.py baseline   write ../customer-success/regress32/baseline.json
  python3 os32_regress.py check      exit 1 on any difference
  python3 os32_regress.py plant      each check must FAIL on its planted fault (exit 0 only if all plants fail)
"""
import hashlib
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UZ = os.path.dirname(HERE)
REPO = os.path.dirname(UZ)
OUT = os.path.join(UZ, "customer-success", "regress32")
BASE = os.path.join(OUT, "baseline.json")
UPTIMEZ = os.environ.get("UPTIMEZ_SRC") or os.path.join(os.path.dirname(REPO), "uptimez")

HC_SHOTS = (3, 6, 9, 12, 16, 21)           # hc_scenes shots drawn whole (no stored key frame PNG)
FILMS = ["hc12", "rv16"]
# v32's own files and pages are new, so FILES never sees them; these tracked files may change, for review:
ALLOWED = {"uptimez/README.md", "uptimez/INDEX.md", "uptimez/build.sh", ".gitignore",
           # the canon pull of 21 Dec (rules page rows of 20 Dec, uptimez b411555): HANDS.md step 0, --behind
           "docs/rules-hands-and-phones.md", "uptimez/canon.lock"}
V32_MODULES = ("os32_set", "os32_scenes")
CODE_EXT = (".py", ".md", ".json", ".sh", ".txt", ".lock", ".cfg", ".toml", ".gitignore")   # what a build reads


def _md5_surface(s):
    s.flush()
    return hashlib.md5(bytes(s.get_data())).hexdigest()


def _md5_image(im):
    b = io.BytesIO()
    im.save(b, "PNG")
    return hashlib.md5(im.tobytes()).hexdigest()


# ---------------------------------------------------------------------------------------------------- the worker
def worker(film, mode):
    sys.path.insert(0, HERE)
    import importlib
    if mode == "leak":
        for m in V32_MODULES:
            try:
                mod = importlib.import_module(m)
            except ImportError:
                continue
            if hasattr(mod, "regress_touch"):        # v32's modules draw one frame of their own here
                mod.regress_touch()
    if mode == "plant":                              # a shared drawing function left patched (a leaked hook):
        import kit                                   # every kit.ellipse comes out red
        _e = kit.ellipse
        kit.ellipse = lambda k, x, y, rx, ry, col, *a, **kw: _e(k, x, y, rx, ry, (1, 0, 0), *a, **kw)
    out = {}
    if film == "hc12":
        import hc_canon
        import hc_stage2 as S2
        import hc_scenes as H
        hc_canon.enable(); S2._measure(); H._poses()
        for sh in H.SHOTS:
            if sh["n"] in HC_SHOTS:
                out[str(sh["n"])] = _md5_surface(H.shot_frame(dict(sh)))
        hc_canon.disable()
    elif film == "rv16":
        import rv_board4 as B
        for sid in B.SHOTS:
            im, _faults, _note = B.still(sid)
            out[sid] = _md5_image(im)
    print(json.dumps(out))


def run_worker(film, mode):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "_worker", film, mode], cwd=HERE,
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{film} ({mode}) failed:\n{r.stderr[-2000:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


# ---------------------------------------------------------------------------------------------------- the checks
def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=True).stdout


def tracked_md5():
    out = {}
    for p in git("ls-files", "-z").split("\0"):
        if p and p.endswith(CODE_EXT) and os.path.isfile(os.path.join(REPO, p)):
            with open(os.path.join(REPO, p), "rb") as fh:
                out[p] = hashlib.md5(fh.read()).hexdigest()
    return out


def files_check(base_md5, extra=()):
    now = tracked_md5()
    changed = {p for p, h in base_md5.items() if now.get(p) != h} | set(extra)
    return sorted(c for c in changed if c not in ALLOWED), sorted(c for c in changed if c in ALLOWED)


def canon_check():
    bad = []
    cmds = [[sys.executable, os.path.join(REPO, "tools", "canon_sync.py")]]
    if os.path.isdir(UPTIMEZ):
        cmds.append([sys.executable, os.path.join(REPO, "tools", "canon_sync.py"), "--behind", UPTIMEZ])
    for cmd in cmds:
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
        if r.returncode:
            bad.append(" ".join(os.path.basename(x) for x in cmd[1:]) + ": " +
                       ((r.stdout + r.stderr).strip().splitlines() or ["?"])[0])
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
    data = {"commit": sha, "known_canon": known, "tracked_md5": tracked_md5(),
            "films": {m: run_worker(m, "cold") for m in FILMS}}
    with open(BASE, "w") as fh:
        json.dump(data, fh, indent=1)
    for k in known:
        print(f"  KNOWN before v32 (reported, not fixed here): {k}")
    n = sum(len(v) for v in data["films"].values())
    print(f"baseline: commit {sha[:7]}, {len(data['tracked_md5'])} tracked files, {len(FILMS)} films, {n} stills "
          f"-> {os.path.relpath(BASE, REPO)}")
    for m, v in data["films"].items():
        print(f"  {m:5s} {len(v):2d} stills  {', '.join(sorted(v))}")


def check(mode_frames="cold", leak=True, extra_files=(), quiet=False):
    data = json.load(open(BASE))
    faults = []
    bad, allowed = files_check(data["tracked_md5"], extra_files)
    faults += [f"FILES  modified: {b}" for b in bad]
    for m in FILMS:
        for mode in ([mode_frames] + (["leak"] if leak else [])):
            d = frame_diff(data["films"][m], run_worker(m, mode))
            if d:
                faults.append(f"FRAMES {m} ({mode}): {len(d)} of {len(data['films'][m])} stills differ, e.g. {d[:4]}")
    known = set(data.get("known_canon", []))
    for b in canon_check():
        if b in known:
            print(f"  known before v32: {b}") if not quiet else None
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
    f = check(mode_frames="plant", leak=False, quiet=True)                        # a leaked hand hook
    hit = any(x.startswith("FRAMES") for x in f)
    print(f"plant FRAMES (kit.ellipse left patched): {'caught' if hit else 'MISSED'}"); ok &= hit
    f = check(leak=False, extra_files=["uptimez/src/client_ob.py"], quiet=True)    # an edited shared rig
    hit = any("client_ob.py" in x for x in f)
    print(f"plant FILES (client_ob.py edited): {'caught' if hit else 'MISSED'}"); ok &= hit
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
