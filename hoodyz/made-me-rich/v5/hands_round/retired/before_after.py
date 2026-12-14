"""H0 check: the same G4 shots drawn with the old mitt (top) and with the canon wired (bottom). Nothing else changes."""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE); sys.path.insert(0, V5); os.chdir(V5)
import g4, cast, hands as HN
PICK = ['1', '4', '5', '8', '12', '13', '14']                          # shots with human hands
def grab(tag):
    out = {}
    for s in g4.shots():
        if str(s[0]) in PICK:
            out[str(s[0])] = g4.render(s)[0]
    return out
def run():
    old = grab('old')
    HN.wire(cast.CV); HN.clear()
    new = grab('new')
    print('hands drawn after wire:', len(HN.LOG), '| non-canon:', len(HN.faults()))
    sc = .3; w, h = int(1080 * sc), int(1920 * sc)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, len(PICK) * (w + 8) + 8, 2 * (h + 8) + 8); c = cairo.Context(S); c.set_source_rgb(.85, .85, .85); c.paint()
    for i, k in enumerate(PICK):
        for j, src in enumerate((old, new)):
            c.save(); c.translate(8 + i * (w + 8), 8 + j * (h + 8)); c.scale(sc, sc); c.set_source_surface(src[k], 0, 0); c.paint(); c.restore()
    S.write_to_png(os.path.join(HERE, 'h0_before_after.png'))
if __name__ == '__main__': run()
