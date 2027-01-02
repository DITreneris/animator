"""Export the sign alone on clear ground, 1080x1920, every frame, plus the neon's red wash as its own layer
and the impact shake per frame (to apply to the whole picture in the edit)."""
import os, json, numpy as np
from PIL import Image
import sign_anim_v3 as A
out = "layer_v2"
for d_ in ("sign_back", "sign_front", "wash", "pam"): os.makedirs(f"{out}/{d_}", exist_ok=True)
A.LAYER = True
for f in range(A.END):
    A.PART = "back"; A.frame(f).save(f"{out}/sign_back/back_{f:03d}.png")
    A.PART = "front"; A.frame(f).save(f"{out}/sign_front/front_{f:03d}.png")
    A.PART = None
    st = A.state(f) if hasattr(A, "state") else None
    lit = f >= A.FLICK0 and A.FLICK.get(f - A.FLICK0, 1)
    if lit:
        yy, xx = np.mgrid[:A.H, :A.W]; d = np.hypot(xx - A.CX, (yy - 820) * 0.8)
        gp = np.clip(1 - d / 700, 0, 1) ** 1.6 * 0.42
        w = np.zeros((A.H, A.W, 4), np.uint8); w[..., 0], w[..., 1], w[..., 2] = 255, 40, 70; w[..., 3] = (gp * 255).astype(np.uint8); w[..., 3][np.array(A.CANOPY) > 0] = 0   # the canopy stays as painted, as in the reviewed frames
        Image.fromarray(w, "RGBA").save(f"{out}/wash/wash_{f:03d}.png")
import shutil
for k in ("k0_0.0", "k0b_0.15_tween", "k1_0.3", "k2_0.6", "k3_0.7_flinch", "k4_1.5_settle", "k5_4.0_hold"):
    shutil.copy(f"s1/keys/pam_{k}.png", f"{out}/pam/pam_{k}.png")
json.dump({"fps": 30, "order_bottom_to_top": ["door plate", "wash", "sign_back", "Pam", "sign_front"],
           "pam_keys_from_frame": {"0": "k0_0.0", "3": "k0b_0.15_tween", "6": "k1_0.3", "13": "k2_0.6", "22": "k3_0.7_flinch (on the CLANG)", "34": "k4_1.5_settle", "45": "k5_4.0_hold"}, "frames": A.END, "shot2_starts": A.CUT, "land": A.LAND, "neon_first": A.FLICK0,
           "shake_px_y": {str(k): v for k, v in A.SHAKE.items() if v}}, open(f"{out}/timing.json", "w"), indent=1)
print("frames", A.END, "cut", A.CUT)
