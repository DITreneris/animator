"""Prop sheet: current design plus three alternatives, full frame and 270 px."""
import os, cairo
from math import pi
import film as g
from kit import *
gold = g.gold
cream = g.cream

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prop_sheet')
os.makedirs(OUT, exist_ok=True)

def blank(bg='a7dafa'):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    g.c = c = cairo.Context(surf)
    c.set_line_cap(1); c.set_line_join(1)
    c.set_source_rgb(*hx(bg)); c.paint()
    return surf

def save_pair(surf, name):
    full = os.path.join(OUT, name + '.png')
    small = os.path.join(OUT, name + '_270.png')
    surf.write_to_png(full)
    dst = cairo.ImageSurface(cairo.FORMAT_RGB24, 270, 480)
    dc = cairo.Context(dst)
    dc.scale(270 / 1080, 480 / 1920)
    dc.set_source_surface(surf, 0, 0)
    dc.paint()
    dst.write_to_png(small)

def sheet_label(text):
    g.label(text, 540, 280, 54, INK, 860)

# --- bell ---
def bell_current(x, y):
    g.bell(x, y, 0, 1.28)

def bell_b(x, y):
    g.at(x, y, 1.28)
    g.box(-16, -70, 32, 70, 10, hx('8a4a2a'))
    g.oval(0, 8, 78, 70, YEL, 10)
    g.box(-86, 62, 172, 28, 12, gold)
    g.oval(0, 108, 22, 22, gold)
    g.c.restore()

def bell_c(x, y):
    g.at(x, y, 1.28)
    g.box(-10, -78, 20, 54, 8, hx('bd6742'))
    g.c.move_to(-92, 78); g.c.curve_to(-70, -10, -40, -36, 0, -40)
    g.c.curve_to(40, -36, 70, -10, 92, 78); g.c.close_path(); fs(g.c, hx('ffd24a'), 10)
    g.box(-98, 68, 196, 26, 10, gold)
    g.oval(0, 112, 18, 18, INK, 0)
    g.c.restore()

def bell_d(x, y):
    g.at(x, y, 1.28)
    g.oval(0, -58, 16, 16, hx('bd6742'))
    g.c.move_to(-70, 20); g.c.line_to(-88, 96); g.c.line_to(88, 96); g.c.line_to(70, 20)
    g.c.curve_to(40, -28, -40, -28, -70, 20); g.c.close_path(); fs(g.c, YEL, 10)
    g.box(-96, 86, 192, 22, 8, gold)
    g.oval(0, 122, 20, 20, gold)
    g.c.restore()

# --- horn ---
def horn_current(x, y):
    g.horn(x, y, 1, 0, 1.24)

def horn_b(x, y):
    g.at(x, y, 1.24)
    g.box(-48, -18, 70, 150, 18, RED)
    g.box(-46, 28, 66, 58, 6, cream, 6)
    g.c.move_to(-20, -48); g.c.line_to(48, -48); g.c.line_to(188, -128); g.c.line_to(188, 118)
    g.c.line_to(48, 42); g.c.line_to(-20, 42); g.c.close_path(); fs(g.c, RED, 10)
    g.oval(188, -5, 28, 124, hx('982336'), 10)
    g.c.restore()

def horn_c(x, y):
    g.at(x, y, 1.24)
    g.box(-28, 8, 56, 128, 16, hx('2b3348'))
    g.c.move_to(-18, -8); g.c.line_to(36, -8); g.c.line_to(170, -86); g.c.line_to(170, 78)
    g.c.line_to(36, 28); g.c.line_to(-18, 28); g.c.close_path(); fs(g.c, hx('ff5a3c'), 10)
    g.oval(170, -4, 22, 84, hx('c43328'), 10)
    g.box(-8, 48, 28, 36, 8, YEL, 6)
    g.c.restore()

def horn_d(x, y):
    g.at(x, y, 1.24)
    g.box(-36, -4, 64, 142, 20, RED)
    g.c.arc(78, 8, 92, -1.15, 1.15); g.c.set_source_rgb(*RED); g.c.set_line_width(28); g.c.stroke()
    g.oval(150, 8, 18, 78, hx('982336'), 10)
    g.box(-34, 40, 60, 48, 6, cream, 6)
    g.c.restore()

# --- quilt ---
def quilt_current():
    g.quilt(90, 980, 900, 620)

def quilt_b():
    g.box(90, 980, 900, 620, 77, hx('6eb6e8'), 12)
    for j in range(1, 6):
        g.line([(90 + 900 * j / 6, 1060), (90 + 900 * j / 6, 1580)], 6, hx('3d86b8'))
    g.box(89, 980, 902, 91, 43, hx('b9e0f7'), 10)

def quilt_c():
    g.box(90, 980, 900, 620, 40, gold, 12)
    for i in range(4):
        for j in range(5):
            g.box(130 + j * 170, 1100 + i * 110, 120, 80, 16, hx('ffda82') if (i + j) % 2 == 0 else hx('e59333'), 6)
    g.box(89, 980, 902, 91, 43, hx('ffda82'), 10)

def quilt_d():
    g.box(90, 980, 900, 620, 90, hx('f08a2c'), 12)
    g.wave(140, 1180, 780, 90, -.08, hx('d88931'))
    g.wave(140, 1360, 780, 90, .1, hx('d88931'))
    g.wave(140, 1540, 780, 90, -.06, hx('d88931'))
    g.box(89, 980, 902, 100, 48, hx('ffda82'), 10)

# --- clock ---
def clock_current():
    g.clock(540, 980, 1.35, '7:00')

def clock_b():
    g.at(540, 980, 1.35)
    g.oval(0, 10, 210, 210, hx('fc7559'), 12)
    g.oval(0, 10, 168, 168, INK, 0)
    g.label('7:00', 0, 18, 92, hx('fff3ab'), 280)
    g.c.restore()

def clock_c():
    g.at(540, 980, 1.35)
    g.box(-230, -90, 460, 200, 28, hx('2b3348'), 10)
    g.box(-206, -66, 412, 152, 18, hx('1a2030'), 0)
    g.label('07:00', 0, 16, 100, hx('7dffb3'), 340)
    g.c.restore()

def clock_d():
    g.at(540, 980, 1.35)
    g.box(-210, -100, 420, 210, 48, WHITE, 12)
    g.box(-186, -76, 372, 162, 32, hx('fc7559'), 0)
    g.label('7:00', 0, 12, 104, INK, 320)
    g.c.restore()

g.f = 0
for name, draw in [
    ('bell_A_current', bell_current),
    ('bell_B', bell_b),
    ('bell_C', bell_c),
    ('bell_D', bell_d),
]:
    surf = blank()
    sheet_label(name.replace('_', ' '))
    draw(540, 980)
    save_pair(surf, name)

for name, draw in [
    ('horn_A_current', horn_current),
    ('horn_B', horn_b),
    ('horn_C', horn_c),
    ('horn_D', horn_d),
]:
    surf = blank()
    sheet_label(name.replace('_', ' '))
    draw(430, 1040)
    save_pair(surf, name)

for name, draw in [
    ('quilt_A_current', quilt_current),
    ('quilt_B', quilt_b),
    ('quilt_C', quilt_c),
    ('quilt_D', quilt_d),
]:
    surf = blank()
    sheet_label(name.replace('_', ' '))
    draw()
    save_pair(surf, name)

for name, draw in [
    ('clock_A_current', clock_current),
    ('clock_B', clock_b),
    ('clock_C', clock_c),
    ('clock_D', clock_d),
]:
    surf = blank('354875')
    sheet_label(name.replace('_', ' '))
    draw()
    save_pair(surf, name)

print('PROP SHEET', OUT)
