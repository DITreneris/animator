"""DADDY'S HOME loop 2 after the two mute viewers (plan step 7; Tomas 24 Dec "tvarkom"):
- the throne is whole from the first frame: loop 1 let the seat fall when DAD rang; alone, this loop's throne only looked broken, so nothing pops back up in 4.1
- no phone on the throne's arm (it stayed on the old mark, in the air: read as a torn-off armrest)
- Don's raised hand comes down over "You said it finds anything." (scene 8's own LOWER, his pick of 24 Nov: this loop never called it)
- 10.3: no two white strokes over his nod
- 11.1: both hands up, as in 10.6d before it and 11.2 after it
install(); now(sid, tt, n) before every drawing"""
import dh_anim2_v8 as A2
import dh_anim3_v8 as A3
import dh_anim7_v8 as A7
import dh_anim8_v8 as A8
import dh_gem_hands as GH
import dh_props as dp
import dh_scenes as ds


def now(sid, tt, n):
    t2 = tt - A8.sc.T0["10.2"]; A8.N[0] = n
    A8.LOWER[0] = 0.0 if t2 < 0.4 or sid[:2] not in ("10", "11") else min(1.0, A8.V8.A.ease(min(1.0, (t2 - 0.4) / 1.4)))


def whole(real):
    def chair(k, x, *a, **kw):
        kw.update(seat_drop=0.0, puff=False); return real(k, x, *a, **kw)
    return chair


def install():
    ds._arm_phone = lambda *a, **kw: None
    A2._chair, dp.ceo_chair = whole(A2._chair), whole(dp.ceo_chair); lines, thumb = ds._lines, ds._thumb_don
    ds._lines = lambda *a, **kw: None if GH.SHOT[0] == "4.1" else lines(*a, **kw)          # the PFFT marks

    def thumb_don(k, *a, **kw):
        u = A8.LOWER[0]
        if GH.SHOT[0] != "11.1" and not 0 < u < 1:
            return thumb(k, *a, **kw)
        if GH.SHOT[0] != "11.1":                             # the elbow to his side first, then the forearm down: a straight arm swung out to the frame's edge
            key = (-146, -34, 4, 0); up = A7.THUMB[key]; g = list(A7.GEST); arm = up[2] + (8 - up[2]) * min(1.0, u / 0.4); fore = 172 - 164 * max(0.0, (u - 0.3) / 0.7); A7.THUMB[key] = (-8, 0, arm, fore - arm); A8.LOWER[0] = 0.0
            if fore < 125:
                A7.GEST[:] = ["relax", "relax"]              # the open palm only while it is up
            try:
                return thumb(k, *a, **dict(kw, shake=False))
            finally:
                A7.THUMB[key] = up; A7.GEST[:] = g; A8.LOWER[0] = u
        dp.ceo_chair(k, ds.THR5, ds.CH[1], ds.CH[2]); return ds.dq.don_block(k, ds.DON6[0], ds.DON6[1] + 9, 0.60, "neutral", look=(-1, 0.2))
    ds._thumb_don = thumb_don
    ds.s8_nod = lambda k, o: ds._thumb_don(k, face="neutral", look=(-1, 0.2), sink=13)
