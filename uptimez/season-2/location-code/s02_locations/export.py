"""Layer export, preview board and a streaming FFmpeg writer."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import cairo
from .core import FPS, VIEWS, stage
from .vector import svg
from .ink import fill, rect, local, paint
from .motion import REEL, frame_at, sequence


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n",
                          encoding="utf-8")


def layers(frame, folder, scale=2):
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    data = frame.info()
    data["scale"] = scale
    data["files"] = {}
    for idx, layer in enumerate(frame.layers):
        name = f"{idx:02d}_{layer}.png"
        frame.render(scale, only=layer).write_to_png(str(folder/name))
        data["files"][layer] = name
    svg(frame, folder/(frame.spec.name+".svg"), scale)
    write_json(folder/"stack.json", data)


def film(out, shots=REEL, scale=2, project=None, overrides=None):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg with libx264 is required only for MP4 output.")
    if sys.byteorder != "little":
        raise RuntimeError("This BGRA video pipe requires a little-endian machine.")
    sizes = {VIEWS[name].size for name, _ in shots}
    if len(sizes) != 1:
        raise ValueError("the standalone 460 × 290 broadcast cannot be spliced into portrait video")
    w, h = sizes.pop()
    w, h = int(w*scale), int(h*scale)
    if w%2 or h%2:
        raise ValueError("yuv420p requires even dimensions. Choose scale 1 or 2")
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = out.with_suffix(".partial.mp4")
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo",
           "-pixel_format", "bgra", "-video_size", f"{w}x{h}",
           "-framerate", str(FPS), "-i", "pipe:0", "-an",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:v", "libx264", "-threads", "4", "-crf", "15", "-preset", "veryfast",
           "-movflags", "+faststart", str(temp)]
    try:
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
            for name, t in sequence(shots):
                surface = frame_at(name, t, project, overrides).render(scale)
                process.stdin.write(surface.get_data())
        if process.returncode:
            raise RuntimeError(f"FFmpeg exited {process.returncode}")
        temp.replace(out)
    finally:
        temp.unlink(missing_ok=True)


# Contact sheet uses the live calls at half logical scale. No PNG inputs.
BOARD = [
    ("cafe",0), ("cafe",.46), ("cafe",1), ("kiosk",0),
    ("bagel_sale",1), ("cafe_sale",.35), ("club_sale",.35), ("club_door",0),
    ("club_door",.88), ("club_room",0), ("booth",.59), ("game",1),
    ("cell",1), ("curb",0), ("convertible",0), ("convertible",1)
]
LABELS = ["Lunch", "Changeover", "On air · wide", "Bagels",
          "Sale 01", "Sale 02", "Sale 03", "The velvet rope",
          "First guest", "Club floor", "The interview", "The Coaster",
          "The bench", "Courtesy car", "Driver position", "Departure"]


def label(c, text, x, y, size, colour, bold=True, face="DejaVu Sans"):
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    paint(c, colour)
    c.move_to(x,y)
    c.show_text(text)


def board(path, project=None):
    cols = 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1220, 2374)
    c = cairo.Context(s)
    fill(c, "1d1622")
    label(c, "UptimeZ", 38, 63, 35, "fff4df")
    label(c, "ON THE HOUSE", 239, 63, 35, "ffbb52")
    label(c, "SEASON 02    /    LOCATIONS", 880, 60, 17, "e6ddd6")
    rect(c, 40, 92, 1138, 2, "855967", None)
    for i, ((name, t), caption) in enumerate(zip(BOARD, LABELS)):
        x, y = 40+290*(i%cols), 124+546*(i//cols)
        with local(c, x,y,.5):
            frame_at(name,t,project).draw(c)
        label(c, f"{i+1:02d}", x, y+511, 16, "ffbb52", face="DejaVu Sans Mono")
        label(c, caption, x+37, y+511, 17, "fff4df")
    label(c, "540 × 960   /   2× native render   /   30 fps", 40, 2340, 17, "ddcbd1", False)
    label(c, "UptimeZ Inc.    ·    set review", 928, 2340, 16, "ddcbd1", False)
    s.write_to_png(str(path))


def gallery(folder, scale=2, project=None):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    inventory = {}
    for name in VIEWS:
        frame = stage(name, project=project)
        frame.render(scale).write_to_png(str(folder/(name+".png")))
        inventory[name] = frame.info()
    write_json(folder/"views.json", inventory)
    board(folder/"locations.png", project)
