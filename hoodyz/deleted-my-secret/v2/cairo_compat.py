"""cairocffi's text_extents is a tuple. The series kit reads .width and .x_bearing."""
from __future__ import annotations

import os
import sys
from collections import namedtuple
from pathlib import Path


def install(fonts_conf: Path):
    os.environ["FONTCONFIG_FILE"] = str(fonts_conf)
    import cairocffi as cairo
    sys.modules["cairo"] = cairo
    if not getattr(cairo.Context, "_hoodyz_extents", False):
        fields = namedtuple("Extents", "x_bearing y_bearing width height x_advance y_advance")
        raw = cairo.Context.text_extents

        def text_extents(self, txt, _raw=raw, _fields=fields):
            return _fields(*_raw(self, txt))

        cairo.Context.text_extents = text_extents
        cairo.Context._hoodyz_extents = True
    return cairo
