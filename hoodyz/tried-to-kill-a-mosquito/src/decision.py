"""Four synchronized views of the decision, drawn directly from the film rig."""
import cairo
from pathlib import Path
import film as g
import sys
root=Path(__file__).resolve().parents[1]
def view(dst):
    W,H=1600,561
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    c=cairo.Context(s)
    c.set_source_rgb(.048,.075,.148);c.paint()
    old=g.RAIL
    g.RAIL=False
    for j,f in enumerate((406,418,425,435)):
        x=14+j*396
        c.save()
        c.rectangle(x,14,384,477)
        c.clip()
        # The same action-area view across all four exposures, with no change of scale.
        c.translate(x,14)
        c.scale(384/1050,384/1050)
        c.translate(-3,-326)
        g.draw(c,f)
        c.restore()
        c.select_font_face('DejaVu Sans',0,1)
        c.set_font_size(25)
        c.set_source_rgb(.96,.97,1)
        c.move_to(x+8,534)
        c.show_text(f'{f/30:.2f} s')
        c.set_source_rgb(1,.79,.18)
        c.set_font_size(22)
        c.move_to(x+303,533)
        c.show_text(f'F{f}')
    g.RAIL=old
    s.write_to_png(str(dst))
if __name__=='__main__':
    view(Path(sys.argv[1]) if len(sys.argv)>1 else root/'review'/'HOODYZ_Mosquito_V3_Pause.png')
