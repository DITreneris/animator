"""Cover v2 for "Secret Santa" (1080x1920), built from the film's own frames and its own title sign.

Lessons used: 154 (the film's own kit; title and every face inside the centre 1080x1440 the profile grid crops to),
45 (read at 120 px in a second), 46 (one headline, a small series label), 48 (conflict, not a line-up).
v1 (thumb_ss.py) was the whole cast standing in a row with the bottom third empty; at 120 px it read as a cast card.
v2 sells the joke in two panels: Pam glaring down (34.9 s) at her own tag, blacked out by HR, over Don's
TO: SOFIA / APPROVED (40.0 s). Usage: python3 thumb_ss2.py out.png
"""
import sys
import cairo
import kit
import engine_hd as E
import ss_anim6 as A
import ss_set as S

FACE_T, LIFT = 34.9, 300                     # Pam glaring at her blacked-out tag, lifted under the title
CARD_T, CARD = 40.0, (70, 980, 960, 760)     # Don's TO: SOFIA / FROM: DON / APPROVED card in the insert
CARD_AT, CARD_SC, CARD_ROT = (800, 425), 0.47, 0.08   # his card top right, over her hair
FOOT = 1585                                  # under the grid crop: a band with the series label
FW, FH = 1080, 1920


def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH)
    E.render(A, round(t * 30), s)
    return s


def main(out):
    face, card = frame(FACE_T), frame(CARD_T)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH)
    c = cairo.Context(surf)
    c.set_source_surface(face, 0, -LIFT); c.paint()
    x, y, w, h = CARD                                           # his card, pinned over her tag like a sticker
    c.save(); c.translate(*CARD_AT); c.rotate(CARD_ROT); c.scale(CARD_SC, CARD_SC)
    c.set_source_rgba(0, 0, 0, 0.30); c.rectangle(-w / 2 + 18, -h / 2 + 22, w, h); c.fill()
    c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    c.set_source_surface(card, -w / 2 - x, -h / 2 - y); c.paint()
    c.restore()
    c.set_source_rgb(0.13, 0.11, 0.10); c.rectangle(0, FOOT, FW, FH - FOOT); c.fill()
    c.select_font_face("Lilita One"); c.set_font_size(64)
    lab = "UPTIMEZ INC."
    e = c.text_extents(lab); c.set_source_rgb(1, 1, 1)
    c.move_to(540 - e.x_advance / 2, FOOT + 72); c.show_text(lab)
    k = kit.Ctx(c, 0)                                          # the title: the film's hand-drawn sign, as a sticker
    c.save(); c.translate(280, 410); c.rotate(-0.07); c.scale(2.75, 2.75); c.translate(-330, -318)
    c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(330 - 72, 318 - 36, 156, 96); c.fill()
    S.santa_sign(k, 330, 318, 0.0)
    c.restore()
    surf.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ss_cover_v2.png")
