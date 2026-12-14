"""15b 8.1h (13 Dec, Tomas "A"): Pam's last line, the closer shot (S81_CAM, zoom 1.6 on the 2x still): her mug by its
handle on her own arm's end (da_81_mug_test's pose: handle_grip v5b, the arm out to her side over the plan, the PAM mug),
the Client's wide pose (da_73_test: no pointing, hands at rest). Draws the held still as da_split_end's "pam" step and
crops it as s81_hold does. Usage: python3 da_81h_mug_test.py OUT.png"""
import os
import sys
sys.path.insert(0, ".")
import contextlib
import da_split as D
D.CANON15[0] = True
D._setup()
import da_s8 as s8
import da_push91 as pu
import da_roughcut as RC
import da_layouts as dl
import da_81_mug_test as M
import da_73_test as T73
from PIL import Image

TMP = "/tmp/da_15b_end_c"


def draw(mode):
    """mode None: v8's pam_low; "new": the canon pose."""
    os.makedirs(TMP, exist_ok=True)
    for f in ("da_s8r_frame0_v5.png",):
        src = os.path.join(D._end_dir(), f)
        if os.path.exists(src) and not os.path.exists(os.path.join(TMP, f)):
            Image.open(src).save(os.path.join(TMP, f))
    import da_cups as cu
    with D.review_front():
        s8.OUT = TMP
        pu.V[0] = RC.S8V
        pu.setup(TMP)
        s8.HOLD_GOT.clear()
        s8.PAM_RIGHT[0] = cu.by_handle((s8.HOLD_AT[0] + 24.0, s8.HOLD_AT[1] + 4.0), 1.0, out=1, name="big mug",
                                       got=s8.HOLD_GOT)
        keep_rh, keep_cod = dl.rig_hands, s8.client_over_desk
        if mode:
            M.ON[0] = True
            dl.rig_hands = M.rig_hands
            T73.ON[0] = True; T73.MODE[0] = "wide"
            s8.client_over_desk = T73.client_over_desk
        try:
            return RC._still(False).convert("RGB")
        finally:
            dl.rig_hands, s8.client_over_desk = keep_rh, keep_cod
            M.ON[0] = False; T73.ON[0] = False


def crop(im, u=1.5):
    cx, cy, z = D.s81_cam(u)
    box = [2 * (cx - 270 / z), 2 * (cy - 480 / z), 2 * (cx + 270 / z), 2 * (cy + 480 / z)]
    return im.resize((540, 960), Image.LANCZOS, box=box)


if __name__ == "__main__":
    from PIL import ImageDraw
    old = Image.open(os.path.join(D._end_dir(), "pam_low.png")).convert("RGB") if os.path.exists(
        os.path.join(D._end_dir(), "pam_low.png")) else draw(None)
    new = draw("new")
    new.save("/tmp/po/_81h_full.png")
    a, b = crop(old), crop(new)
    sh = Image.new("RGB", (550 * 2 + 640, 990), "white"); d = ImageDraw.Draw(sh)
    sh.paste(a, (0, 30)); d.text((6, 8), "v8 8.1h (0:37)", fill="black")
    sh.paste(b, (550, 30)); d.text((556, 8), "NEW: her mug by its handle, the Client's hands at rest", fill="black")
    sh.paste(b.crop((60, 380, 380, 640)).resize((640, 520), Image.LANCZOS), (1100, 30)); d.text((1106, 8), "x2", fill="black")
    sh.paste(a.crop((60, 380, 380, 640)).resize((320, 260), Image.LANCZOS), (1100, 570))
    sh.save(sys.argv[1]); print(M.INFO)
