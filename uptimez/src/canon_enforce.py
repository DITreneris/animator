"""Hard entry for the hands canon (12 Dec audit: agents were drawing without setup).

Frozen films never import this file and keep their drawing (hands_ps.STRICT stays off).
New drawing scripts use this as the one way in:

  import canon_enforce as ch
  ch.setup()                       # = canon_hands.setup() + STRICT on
  # or, if setup already ran:
  ch.require()                     # STRICT on; raises if setup was skipped
  ch.job("pinch")                  # raises if the name is not a rules-table row

  python3 canon_enforce.py         plant: STRICT draw without setup must fail; with setup must pass
  python3 canon_enforce.py --check also runs tools/canon_sync.py against uptimez/canon.lock

Does not edit the locked canon modules (canon_hands, hands_v*, rules page). Enforcement lives in
hands_ps.STRICT / of_cast grips (animator-owned, opt-in, default off).
"""
import os
import subprocess
import sys

# Job names from docs/rules-hands-and-phones.md "Jobs" table (12 Dec). A new gesture is a new row there first.
JOBS = frozenset({
    "quiet", "point", "point_t", "palm", "wrap_palm", "grab", "clutch", "pinch", "fist", "thumb",
    "phone_grip", "handle_grip", "board_two", "tap_insert", "cuffed_wrist",
    # named jobs that reuse a shape row (still must be declared; they are not free improvisation)
    "tool_reach", "phone_insert", "hang_frame", "glove_grab", "glove_palm",
})


def setup(phone=None, handle=None, edition=None):
    """canon_hands.setup(...), then turn STRICT on so a later draw without setup cannot silently happen."""
    import canon_hands
    kw = {}
    if phone is not None:
        kw["phone"] = phone
    if handle is not None:
        kw["handle"] = handle
    if edition is not None:
        kw["edition"] = edition
    canon_hands.setup(**kw)
    require()


def require():
    """Turn STRICT on. Call after canon_hands.setup() (or use setup() above)."""
    import canon_hands
    import hands_ps
    if not canon_hands._SET[0]:
        raise RuntimeError(
            "canon_enforce.require(): canon_hands.setup() has not run. "
            "Call canon_enforce.setup() once before drawing."
        )
    hands_ps.STRICT[0] = True


def relax():
    """Turn STRICT off (tests / teardown). Does not call canon_hands.teardown()."""
    import hands_ps
    hands_ps.STRICT[0] = False


def job(name):
    """Name the row before drawing. Unknown name = stop (add the row on the rules page first)."""
    if name not in JOBS:
        raise RuntimeError(
            "hands canon: %r is not a job-table row. "
            "Add it to docs/rules-hands-and-phones.md (and to canon_enforce.JOBS) before drawing."
            % (name,)
        )
    return name


def _plant():
    """STRICT on + draw without setup must raise; after setup, draw must not."""
    import hands_ps as hp
    import canon_hands as ch

    class _K:
        def __init__(self):
            import cairo
            self.c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))

    k = _K()
    skin = (0.96, 0.77, 0.66)
    d = (0.0, 1.0)

    # clean slate
    if ch._SET[0]:
        ch.teardown()
    relax()

    # 1) STRICT off: draw works (frozen-film path)
    hp.draw(k, "quiet", 4, 4, 8, skin, d, 1)

    # 2) STRICT on, no setup: must fail
    hp.STRICT[0] = True
    caught = False
    try:
        hp.draw(k, "quiet", 4, 4, 8, skin, d, 1)
    except RuntimeError as e:
        caught = "setup" in str(e).lower() or "canon" in str(e).lower()
    if not caught:
        print("canon_enforce plant: STRICT draw without setup was NOT caught")
        return False

    # 3) setup + require: draw works
    relax()
    setup(edition="2026-12-10")
    hp.draw(k, "quiet", 4, 4, 8, skin, d, 1)

    # 4) unknown job: must fail
    bad_job = False
    try:
        job("sausage_fingers")
    except RuntimeError:
        bad_job = True
    if not bad_job:
        print("canon_enforce plant: unknown job was NOT caught")
        return False

    # 5) of_cast grip also guarded
    import of_cast as oc
    if ch._SET[0]:
        ch.teardown()
    relax()
    hp.STRICT[0] = True
    grip_caught = False
    try:
        oc.phone_grip(k, 4, 4, 0.5)
    except RuntimeError:
        grip_caught = True
    if not grip_caught:
        print("canon_enforce plant: phone_grip without setup was NOT caught")
        return False

    if ch._SET[0]:
        ch.teardown()
    relax()
    print("canon_enforce plant: PASS (strict refuse, setup ok, unknown job, phone_grip)")
    return True


def _sync_check():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    script = os.path.join(root, "tools", "canon_sync.py")
    st = subprocess.run([sys.executable, script], cwd=root)
    return st.returncode == 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--check"]:
        ok = _sync_check() and _plant()
        sys.exit(0 if ok else 1)
    sys.exit(0 if _plant() else 1)
