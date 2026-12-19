"""One editable SVG for a shot, including empty actor layers in draw order."""
from io import BytesIO
from pathlib import Path
import re
from xml.etree import ElementTree as ET
import cairo


SVG = "http://www.w3.org/2000/svg"
INKSCAPE = "http://www.inkscape.org/namespaces/inkscape"
XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INKSCAPE)
ET.register_namespace("xlink", XLINK)


def _paths(frame, name):
    """Cairo supplies path data and gradients. Give clip IDs a unique prefix."""
    buf = BytesIO()
    surface = cairo.SVGSurface(buf, *frame.spec.size)
    frame.draw(cairo.Context(surface), only=name)
    surface.finish()
    root = ET.fromstring(buf.getvalue())
    ids = {e.attrib["id"]: f"{name}_ref{i}" for i,e in enumerate(root.iter())
           if "id" in e.attrib}
    for e in root.iter():
        for key, val in list(e.attrib.items()):
            if key == "id":
                e.set(key, ids[val])
            elif key.endswith("href") and val.startswith("#"):
                e.set(key, "#"+ids[val[1:]])
            elif "url(#" in val:
                e.set(key, re.sub(r"url\(#([^)]+)\)",
                                  lambda m: "url(#"+ids[m.group(1)]+")", val))
    return list(root)


def svg(frame, path, scale=2):
    """Keep the original coordinates in the viewBox, multiply only output pixels."""
    w,h = frame.spec.size
    root = ET.Element(f"{{{SVG}}}svg", {
        "width": f"{int(w*scale)}px", "height": f"{int(h*scale)}px",
        "viewBox": f"0 0 {w} {h}", "overflow": "hidden"})
    ET.SubElement(root, f"{{{SVG}}}title").text = frame.spec.title
    for name in frame.order:
        slot = name in frame.slots
        group = ET.SubElement(root, f"{{{SVG}}}g", {
            "id": name, f"{{{INKSCAPE}}}groupmode": "layer",
            f"{{{INKSCAPE}}}label": ("Actor · " if slot else "")+name})
        if not slot:
            group.extend(_paths(frame, name))
    ET.ElementTree(root).write(Path(path), encoding="utf-8", xml_declaration=True)
