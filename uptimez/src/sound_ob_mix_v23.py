"""The Onboarding v23 (14 Dec): the mix on the v23 cut. v23 is an edit of v22's EDL (ob_anim.py, "v23"), so v22's mix
places every cue by its source shot and drawing; this file only runs it on v23's timing. sound_ob_mix_v22.py is not
touched (v22 mixes from it).
  python3 sound_ob_mix_v23.py [OUT.wav]"""
import json
import os
import sys

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ob_anim as A
    import sound_ob_mix_v22 as m22
    assert A.V == "v23", A.V
    raw = "/tmp/ob23/mix_v23_raw.wav"; os.makedirs("/tmp/ob23", exist_ok=True)
    json.dump(A.T, open("/tmp/ob23/timing_v23.json", "w"), indent=1)
    m22.main(raw, A.T, A.EDL)
    m22.bm.master(raw, sys.argv[1] if len(sys.argv) > 1 else "/tmp/ob23/ob_anim_mix_v23.wav")
