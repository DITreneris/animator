"""Hard entry for the hands canon (12 Dec audit + review fixes).

Frozen films never import this file and never call canon_hands.setup(); STRICT stays off.
Any process that calls canon_hands.setup() arms STRICT (hands_ps hooks): draws need setup live.
teardown() clears STRICT so V44-off / opt-out paths keep working.

New drawing scripts:

  import canon_enforce as ch
  ch.setup()                       # = canon_hands.setup() + STRICT on
  ch.job("pinch")                  # raises if the name is not a rules-table row
  # after a temporary teardown():
  ch.setup()                       # arm again before drawing

  python3 canon_enforce.py         plant (incl. sticky-STRICT / bypass / teardown)
  python3 canon_enforce.py --check also runs tools/canon_sync.py

Does not edit locked canon modules. Hooks live in hands_ps (animator-owned).
"""
import os
import subprocess
import sys

# Jobs table shape tokens from docs/rules-hands-and-phones.md (must match the shape column).
JOBS = frozenset({
    "quiet", "point", "point_t", "palm", "wrap_palm", "grab", "clutch", "pinch", "fist", "thumb",
    "phone_grip", "handle_grip", "board_two", "tap_insert", "cuffed_wrist",
})
# Descriptive aliases → table shape (rules name a job; shape column is what job() accepts after aliasing).
JOB_ALIASES = {
    "tool_reach": "wrap_palm",
    "phone_insert": "phone_grip",
    "hang_frame": "palm",
    "glove_grab": "grab",
    "glove_palm": "palm",
}


def setup(phone=None, handle=None, edition=None):
    """canon_hands.setup(...); STRICT arms via hands_ps hooks."""
    import canon_hands
    import hands_ps as hp
    hp._install_hooks(canon_hands)                                   # before setup so wrap catches this call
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
    """Assert setup is live and STRICT is on."""
    import canon_hands
    import hands_ps
    hands_ps._install_hooks(canon_hands)
    if not canon_hands._SET[0]:
        raise RuntimeError(
            "canon_enforce.require(): canon_hands.setup() has not run. "
            "Call canon_enforce.setup() once before drawing."
        )
    hands_ps.STRICT[0] = True


def relax():
    """Turn STRICT off without teardown (tests only)."""
    import hands_ps
    hands_ps.STRICT[0] = False


def job(name):
    """Name the row before drawing. Unknown name = stop (add the row on the rules page first)."""
    key = JOB_ALIASES.get(name, name)
    if key not in JOBS:
        raise RuntimeError(
            "hands canon: %r is not a job-table row. "
            "Add it to docs/rules-hands-and-phones.md (shape column) before drawing."
            % (name,)
        )
    return key


def _plant():
    """STRICT refuse, setup ok, teardown clears STRICT, bypass drawers guarded, unknown job."""
    import hands_ps as hp
    import canon_hands as ch

    class _K:
        def __init__(self):
            import cairo
            self.c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))

    k = _K()
    skin = (0.96, 0.77, 0.66)
    d = (0.0, 1.0)

    if ch._SET[0]:
        ch.teardown()
    relax()
    hp._HOOKED[0] = False                                            # re-install hooks cleanly in this process
    # force re-wrap on next guard (setup may already have been wrapped in a prior plant run)
    if getattr(ch.setup, "_ps_hooked", False):
        pass                                                         # already wrapped from a previous import; OK

    # 1) STRICT off, no setup: frozen path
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

    # 3) setup: draw works; STRICT on
    relax()
    setup(edition="2026-12-10")
    if not hp.STRICT[0]:
        print("canon_enforce plant: setup did not arm STRICT")
        return False
    hp.draw(k, "quiet", 4, 4, 8, skin, d, 1)

    # 4) teardown must clear STRICT (sticky-STRICT regression)
    ch.teardown()
    if hp.STRICT[0]:
        print("canon_enforce plant: teardown left STRICT on (sticky)")
        return False
    hp.draw(k, "quiet", 4, 4, 8, skin, d, 1)                         # allowed again after teardown

    # 5) unknown job
    bad_job = False
    try:
        job("sausage_fingers")
    except RuntimeError:
        bad_job = True
    if not bad_job:
        print("canon_enforce plant: unknown job was NOT caught")
        return False
    if job("glove_grab") != "grab":
        print("canon_enforce plant: alias glove_grab did not map to grab")
        return False

    # 6) phone_grip + cartoon_hand refuse when STRICT on without setup
    import of_cast as oc
    if ch._SET[0]:
        ch.teardown()
    relax()
    hp.STRICT[0] = True
    for label, fn in (
        ("phone_grip", lambda: oc.phone_grip(k, 4, 4, 0.5)),
        ("cartoon_hand", lambda: oc.cartoon_hand(k, 4, 4, 8, skin, 0, d, 1)),
    ):
        ok = False
        try:
            fn()
        except RuntimeError:
            ok = True
        if not ok:
            print("canon_enforce plant: %s without setup was NOT caught" % label)
            return False

    # 7) wrap_palm guarded after setup+hooks (STRICT on, teardown, STRICT forced)
    setup(edition="2026-12-10")
    ch.wrap_palm(k.c, 4, 4, 8, 0.0, skin)                            # live setup: ok
    ch.teardown()
    hp.STRICT[0] = True
    wrap_caught = False
    try:
        ch.wrap_palm(k.c, 4, 4, 8, 0.0, skin)
    except RuntimeError:
        wrap_caught = True
    if not wrap_caught:
        print("canon_enforce plant: wrap_palm without setup was NOT caught")
        return False

    if ch._SET[0]:
        ch.teardown()
    relax()
    print("canon_enforce plant: PASS (strict, setup, teardown clear, alias, grips, wrap_palm)")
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
