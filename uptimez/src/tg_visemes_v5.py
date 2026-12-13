"""Raises for Everyone v5: the visemes from tg_lips_v5.json (sound_tg_v5.py) by tg_visemes.py's own method, read and
run with three names swapped (its lips file, its output file, its length); tg_visemes.py is not edited and does not
run (it writes tg_visemes_v2.json, v4's). Writes tg_visemes_v5.json.   KOKORO_DIR=... python3 tg_visemes_v5.py"""
import os

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tg_visemes.py")).read()
for a, b in (('"tg_lips_v2.json"', '"tg_lips_v5.json"'), ('"tg_visemes_v2.json"', '"tg_visemes_v5.json"'),
             ("int(36.6 * 12)", "int(37.25 * 12)")):
    assert src.count(a) == 1, a
    src = src.replace(a, b)
exec(compile(src, "tg_visemes.py (v5 names)", "exec"))
