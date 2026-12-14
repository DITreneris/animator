"""One source for the hands (Tomas, 11 Dec 2026: "darom 0").

The hands canon lives in DITreneris/uptimez. Animator keeps a byte-identical copy of the files below, pinned to one
uptimez commit in uptimez/canon.lock. Nobody edits these copies here: a change is made in uptimez (CANON.md, "Changing
a row"), merged there, then pulled here with this script.

  python3 tools/canon_sync.py               check: every copy matches the lock (run it before a build; exit 1 = drift)
  python3 tools/canon_sync.py --pull DIR    copy the files from an uptimez checkout at DIR, write the lock
  python3 tools/canon_sync.py --plant       self-test: a planted edit to a copy must fail the check

Not synced, on purpose: hands_ps.py, of_cast.py and kit.py. Shipped films build from animator's own copies of those
(the freeze rule); they differ from the canon's by opt-in flags only. The canon modules import them, so a pull is
followed by the canon's own self-test, run here against animator's copies of them (--pull does it).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCK = os.path.join(ROOT, "uptimez", "canon.lock")
FILES = {                                     # uptimez path -> animator path
    "src/canon_hands.py": "uptimez/src/canon_hands.py",
    "src/hands_lr.py": "uptimez/src/hands_lr.py",
    "src/hands_v4.py": "uptimez/src/hands_v4.py",
    "src/hands_v6.py": "uptimez/src/hands_v6.py",
    "src/hands_v7.py": "uptimez/src/hands_v7.py",
    "src/hands_v9_pinch.py": "uptimez/src/hands_v9_pinch.py",
    "src/hands_v10_insert.py": "uptimez/src/hands_v10_insert.py",
    "src/hands_v11_press.py": "uptimez/src/hands_v11_press.py",           # press_two (13 Dec)
    "src/hands_v8_quiet.py": "uptimez/src/hands_v8_quiet.py",
    "src/arm_taper.py": "uptimez/src/arm_taper.py",
    "src/hands_cuff.py": "uptimez/src/hands_cuff.py",
    "src/canon_picture.py": "uptimez/src/canon_picture.py",
    "src/hands_v13_handle.py": "uptimez/src/hands_v13_handle.py",     # handle_grip v6 at film size (edition 2026-12-13)
    "src/hands_v14_sheet.py": "uptimez/src/hands_v14_sheet.py",       # sheet_hold (14 Dec); canon_hands imports both
    "docs/rules-hands-and-phones.md": "docs/rules-hands-and-phones.md",
}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check(root=ROOT, lock=LOCK, quiet=False):
    if not os.path.exists(lock):
        print("canon sync: no lock at %s" % lock)
        return False
    with open(lock) as f:
        L = json.load(f)
    bad = []
    for src, dst in FILES.items():
        p = os.path.join(root, dst)
        want = L["files"].get(src)
        if want is None:
            bad.append("%s: not in the lock" % dst)
        elif not os.path.exists(p):
            bad.append("%s: missing" % dst)
        elif sha(p) != want:
            bad.append("%s: differs from uptimez %s (edit it in uptimez, then --pull)" % (dst, L["commit"][:7]))
    if not quiet:
        print("canon sync: uptimez %s, %d files: %s" % (L["commit"][:7], len(FILES), "pass" if not bad else "FAIL"))
        for b in bad:
            print("   ", b)
    return not bad


def pull(src_dir):
    head = subprocess.check_output(["git", "-C", src_dir, "rev-parse", "HEAD"], text=True).strip()
    dirty = subprocess.check_output(["git", "-C", src_dir, "status", "--porcelain", "--"] + list(FILES), text=True)
    if dirty.strip():
        print("canon sync: the uptimez checkout has uncommitted changes in the canon files; commit them there first")
        return False
    files = {}
    for src, dst in FILES.items():
        shutil.copyfile(os.path.join(src_dir, src), os.path.join(ROOT, dst))
        files[src] = sha(os.path.join(ROOT, dst))
    with open(LOCK, "w") as f:
        json.dump({"repo": "DITreneris/uptimez", "commit": head, "files": files}, f, indent=2)
        f.write("\n")
    print("canon sync: pulled uptimez %s" % head[:7])
    ok = check()
    src = os.path.join(ROOT, "uptimez", "src")
    st = subprocess.run([sys.executable, "canon_hands.py"], cwd=src)
    pic = subprocess.run([sys.executable, "canon_picture.py"], cwd=src)
    if pic.returncode != 0:
        print("canon sync: canon_picture.py self-test failed after pull (picture gate)")
    return ok and st.returncode == 0 and pic.returncode == 0


def plant():
    """Copy the synced files to a temp tree, change one byte in one copy: the check must fail; untouched: pass."""
    ok = True
    with tempfile.TemporaryDirectory() as t:
        for dst in FILES.values():
            os.makedirs(os.path.dirname(os.path.join(t, dst)), exist_ok=True)
            shutil.copyfile(os.path.join(ROOT, dst), os.path.join(t, dst))
        clean = check(t, quiet=True)
        with open(os.path.join(t, FILES["src/hands_v6.py"]), "a") as f:
            f.write("# a local fix\n")
        planted = check(t, quiet=True)
    print("canon sync plant: clean copy %s, edited copy %s" % ("pass" if clean else "FAIL", "caught" if not planted
                                                                   else "NOT CAUGHT"))
    return clean and not planted


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--pull"] and len(a) == 2:
        sys.exit(0 if pull(os.path.abspath(a[1])) else 1)
    if a == ["--plant"]:
        sys.exit(0 if plant() else 1)
    sys.exit(0 if check() else 1)
