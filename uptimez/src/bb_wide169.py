"""E17 / bloopers: the canon office whole at 16:9, rendered natively at 1920x1080 (logical 960x540, the view centred
at 480x270, z 1.0: the CCTV plate of the-big-bang-wide-shot-v1.md at 2x). Tomas 22 Dec: "man reikia kadro 16:9 po
sprogimo", for the E17 CCTV after-shot and the bloopers set; route: he paints the damage in Gemini on the plate.
The throne is left out of the plate and written as its own layer, so the bloopers can move it and the after-shot puts
it back untouched (canon 16 Dec: the gold throne untouched in the black room).
  python3 bb_wide169.py   -> wide169/room_16x9_clean_1920.png, plate_16x9_nothrone_1920.png, throne_16x9_layer.png"""
import os
import cairo
import kit
import rv_set_bp as S
import dh_props as dhp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "wide169")
CAM = (480, 270, 1.0)


def render(path, throne=True, only_throne=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); s.set_device_scale(2, 2)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    if not only_throne:
        c.set_source_rgb(1, 1, 1); c.paint()
    c.translate(210, -210)                                   # pt_room.view centres at 270x480: move it to 480x270
    keep = dict(pam=S.pam, chair=dhp.ceo_chair, v2=S.PROPS_V2[0], st=dict(S.PROPS_STATE))
    S.pam = lambda k_: None
    S.PROPS_V2[0] = True
    S.PROPS_STATE.update(chair="none", tag="TOMORROW")
    import pt_room as R0
    keep["contact"] = R0.contact
    if not throne:
        dhp.ceo_chair = lambda *a, **kw: None
        tx = S.MARKS["throne"][0]
        R0.contact = lambda k_, x, f, w, *a, **kw: None if abs(x - tx) < 1e-6 else keep["contact"](k_, x, f, w, *a, **kw)
    try:
        if only_throne:
            import pt_room as R
            x, f, sc = S.MARKS["throne"]
            import rv_board3 as b3
            c.save(); R.view(c, *CAM)
            with b3.look("TOMORROW"):
                keep["chair"](k, x, f, sc)
            c.restore()
        else:
            S.scene(k, CAM)
    finally:
        S.pam, dhp.ceo_chair, S.PROPS_V2[0] = keep["pam"], keep["chair"], keep["v2"]
        R0.contact = keep["contact"]
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep["st"])
    s.write_to_png(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    render(os.path.join(OUT, "room_16x9_clean_1920.png"))
    render(os.path.join(OUT, "plate_16x9_nothrone_1920.png"), throne=False)
    render(os.path.join(OUT, "throne_16x9_layer.png"), only_throne=True)
    print("wrote", OUT)
