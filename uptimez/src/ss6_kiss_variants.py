"""Secret Santa v6: three drawings of the kiss to the camera, side by side, for two cold viewers (rules: a gesture
that carries meaning is tested as variants before it is drawn in the shot). Stills only."""
import io
import sys
from PIL import Image, ImageDraw
import ss6_board as b

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ss6_kiss_variants_v1.png"
    W = Image.new("RGB", (3 * 308 + 8, 2 * 541 + 8), (236, 230, 218))
    for i, v in enumerate(("round", "bow", "print")):
        b.KISS_V[0] = v
        for r, fn in enumerate((b.fa, b.fb)):
            buf = io.BytesIO(); b.still(fn).write_to_png(buf)
            im = Image.open(io.BytesIO(buf.getvalue())).convert("RGB").resize((300, 533))
            ImageDraw.Draw(im).text((6, 4), "%d%s" % (i + 1, "ab"[r]), fill=(0, 0, 0))
            W.paste(im, (8 + i * 308, 8 + r * 541))
    b.KISS_V[0] = "print"
    W.save(out); print(out)
