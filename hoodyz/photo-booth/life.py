"""Photo Booth life layer (Tomas grill 13 Dec, 3A): everyone breathes and blinks, the dog's tail wags, reactions are takes.
One wrapper around the four rigs' draw functions (Hoody R.hoody, Eva E.eva, MY AI A.myai, the dog E.dog), patched into
every module copy that holds them (the kit-instance lesson: modules loaded in another order are other copies).
Safety: with LIFE empty the wrapper calls the rig exactly as before, so every locked key draws byte for byte the same;
film.py empties LIFE on every key frame and fades breathing to zero over the 6 frames around each key and at the seam.
A breath / take is a scale about the character's feet (x, ground), so the feet stay on the ground."""
import sys, math

LIFE = {}                                   # name -> {'b': breath, 'take': squash(-)/stretch(+), 'rot': lean about the feet, 'blink', 'f': tail}
NAMES = {'hoody': 'hoody', 'eva': 'eva', 'myai': 'myai', 'dog': 'dog'}

def _wrap(name, orig):
    if getattr(orig, '_life', False): return orig
    def w(c, x, gy, s, *a, **k):
        L = LIFE.get(name)
        if not L: return orig(c, x, gy, s, *a, **k)
        if name == 'dog' and 'f' in L and 'f' not in k: k['f'] = L['f']
        if L.get('blink') and name in ('hoody', 'eva'): k['blink'] = True
        if name == 'hoody' and L.get('op', 0) > 0: k['op'] = L['op']                    # lip sync (13 Dec): the mouth on the take
        b, take, rot = L.get('b', 0.0), L.get('take', 0.0), L.get('rot', 0.0)
        if b == 0 and take == 0 and rot == 0: return orig(c, x, gy, s, *a, **k)
        c.save(); c.translate(x, gy); c.rotate(rot); c.scale(1 - .5 * take, 1 + b + take); c.translate(-x, -gy)
        try: return orig(c, x, gy, s, *a, **k)
        finally: c.restore()
    w._life = True; w._orig = orig; return w

def _wrap_face(m, orig):
    """The shout ('blown', chars.py) has a fixed mouth; while he speaks (op > 0) its height follows the take. Only in this
    film's process, only when op > 0 (never on a key), and chars.py itself is not touched."""
    if getattr(orig, '_life', False): return orig
    def face(c, expr, gx=0, blink=False, op=0):
        if expr != 'blown' or op <= 0: return orig(c, expr, gx, blink, op)
        RED = getattr(m, 'RED', (.86, .22, .25)); WHITE = getattr(m, 'WHITE', (1, 1, 1))
        m.ell(c, 0, 20, 96, 80); c.set_source_rgba(*RED, .22); c.fill()
        for q in (-1, 1): m.brow(c, q, 'angry'); m.eye_open(c, q, 0, big=True)
        h = 36 * (.35 + .65 * op); y = 78 - (36 - h) * .4
        m.ell(c, 0, y, 40 - 6 * (1 - op), h); m.fs(c, m.MOUTH, 6)
        c.save(); m.ell(c, 0, y, 40 - 6 * (1 - op), h); c.clip(); c.rectangle(-44, y - h, 88, 16); c.set_source_rgb(*WHITE); c.fill(); c.restore()
    face._life = True; return face

def install(*roots):
    """Patch the rigs in every reachable module copy. roots: modules to search from (their attributes too)."""
    seen, mods = set(), []
    def visit(m):
        if m is None or id(m) in seen or not hasattr(m, '__dict__'): return
        seen.add(id(m)); mods.append(m)
    for m in list(sys.modules.values()): visit(m)
    for r in roots:
        visit(r)
        for v in list(vars(r).values()):
            if type(v).__name__ == 'module': visit(v)
            for vv in (list(vars(v).values()) if type(v).__name__ == 'module' else []):
                if type(vv).__name__ == 'module': visit(vv)
    n = 0
    for m in mods:
        if callable(getattr(m, 'hoodyz_head', None)) and callable(getattr(m, 'face', None)) and hasattr(m, 'MOUTH'):
            m.face = _wrap_face(m, m.face); n += 1                              # every kit copy (the kit-instance lesson)
        f = getattr(m, '__file__', '') or ''
        for fn, name in (('hoody', 'hoody'), ('eva', 'eva'), ('dog', 'dog'), ('myai', 'myai')):
            g = getattr(m, fn, None)
            if callable(g) and getattr(g, '__module__', None) == getattr(m, '__name__', None) and \
               (f.endswith('render.py') and fn == 'hoody' or f.endswith('eva.py') and fn in ('eva', 'dog') or f.endswith('myai.py') and fn == 'myai'):
                setattr(m, fn, _wrap(name, g)); n += 1
    return n
