"""09:54: Don's head from the canon code only (don_v4 through GA.don), no microphone; beside the canon sheet and beside what the film has.   python3 ny_head_check.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x"]
import ny_film_v12 as F, cv2, numpy as np, cairo, json
S = F.S
def canon(no, mic=False, mirror=False):
    import fs_storyboard as fb; keep = fb.don_signs
    L, c, k = S.layer(); c.scale(2.2, 2.2); c.translate(-148, 0)
    o = S.GA.don(k, 270, 470, 1.3, "rest", None, S.FACES, (0, 0)); S.blank(c, *o["head"], 1.3); S.face(c, no, *o["head"], 1.3, mirror); L.flush(); print(o["head"]); return S.arr(L).copy()
if __name__ == "__main__":
    a = canon(61, mirror=True); al = a[..., 3:] / 255.; cv2.imwrite(OUT, (a[..., :3] + np.array([222, 233, 240]) * (1 - al)).astype(np.uint8)[:1000])
