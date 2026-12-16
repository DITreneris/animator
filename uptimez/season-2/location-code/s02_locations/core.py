"""A flat, painter-ordered stage. A drawing is replayable at any frame."""
from dataclasses import dataclass
from math import isfinite
from typing import Callable
import cairo
from .ink import clip, local

W, H, FPS = 540, 960, 30


@dataclass(frozen=True)
class View:
    name: str
    group: str
    title: str
    episodes: str
    size: tuple
    defaults: dict
    build: Callable


VIEWS = {}


def view(name, group, title, episodes, size=(W, H), **defaults):
    def register(func):
        if name in VIEWS:
            raise ValueError(f"duplicate view {name}")
        VIEWS[name] = View(name, group, title, episodes, size, defaults, func)
        return func
    return register


def names(items):
    return {items} if isinstance(items, str) else set(items)


class Stage:
    """A frame description. Computing marks and layer order requires no framebuffer."""
    def __init__(self, spec, controls, project):
        self.spec = spec
        self.project = project
        self.controls = controls
        self.marks = {}
        self.order = []
        self._layers = {}
        self.slots = []

    def mark(self, **points):
        for key, pt in points.items():
            self.marks[key] = tuple(round(v, 4) for v in pt)

    def layer(self, name, fn, *args):
        if name in self.order:
            raise ValueError(f"duplicate layer {name}")
        self.order.append(name)
        self._layers[name] = fn, args

    def slot(self, name):
        if name in self.order:
            raise ValueError(f"duplicate slot {name}")
        self.order.append(name)
        self.slots.append(name)

    @property
    def layers(self):
        return list(self._layers)

    def info(self):
        return dict(view=self.spec.name, size=self.spec.size, group=self.spec.group,
                    title=self.spec.title, episodes=self.spec.episodes, controls=self.controls,
                    order=self.order, layers=self.layers, slots=self.slots, marks=self.marks)

    def draw(self, target, *, only=None, hide=(), actors=None):
        """Draw to cairo.Context or kit.Ctx. Slots receive (context, marks)."""
        c = getattr(target, 'c', target)
        selected = set(self.order) if only is None else names(only)
        hidden = names(hide)
        actors = actors or {}
        bad = ((selected | hidden) - set(self.order)) | (set(actors) - set(self.slots))
        if bad:
            raise ValueError(f"{self.spec.name}: unknown layer or slot {sorted(bad)}")
        old_path = c.copy_path()
        try:
            with local(c):
                clip(c, 0, 0, *self.spec.size)
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                for name in self.order:
                    if name not in selected or name in hidden:
                        continue
                    with local(c):
                        c.new_path()
                        if name in self._layers:
                            fn, args = self._layers[name]
                            fn(c, *args)
                        elif name in actors:
                            actors[name](c, self.marks.copy())
        finally:
            c.new_path()
            c.append_path(old_path)
        return self.marks.copy()

    def render(self, scale=2, **options):
        if scale not in (.5, 1, 2, 3, 4):
            raise ValueError("use scale 0.5, 1, 2, 3 or 4")
        w, h = self.spec.size
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w*scale), int(h*scale))
        s.set_device_scale(scale, scale)
        self.draw(cairo.Context(s), **options)
        s.flush()
        return s


def stage(name, *, project=None, **controls):
    if name not in VIEWS:
        raise ValueError(f"unknown view {name!r}. Run 'python -m s02_locations list'")
    spec = VIEWS[name]
    extra = set(controls) - spec.defaults.keys()
    if extra:
        raise ValueError(f"{name}: unknown control {sorted(extra)}")
    values = {**spec.defaults, **controls}
    for key, val in values.items():
        if not isinstance(val, (int, float)) or not isfinite(val) or not 0 <= val <= 1:
            raise ValueError(f"{key} must be a number in [0,1]")
    frame = Stage(spec, values, project)
    spec.build(frame, **values)
    return frame


def draw(target, name, *, only=None, hide=(), actors=None, **controls):
    frame = stage(name, **controls)
    return frame.draw(target, only=only, hide=hide, actors=actors)
