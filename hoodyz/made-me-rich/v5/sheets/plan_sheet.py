"""Plan sheet (top view) of the STREET set with the street cameras S1-S6, the car's path and the 180-degree line,
plus a small HOME plan. Geography from scene.py: the camera faces the church; the street runs off to the church's
right into depth and ends at a T junction; the casino stands behind the cross street, facing the camera."""
import os, math, cairo
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1500, 1700
S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
def col(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def rect(x, y, w, h, fill, line='#333333', lw=3):
    c.rectangle(x, y, w, h); c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgb(*col(line)); c.set_line_width(lw); c.stroke()
def text(s, x, y, size=24, colr='#111111', bold=True, center=False):
    c.select_font_face('DejaVu Sans', 0, 1 if bold else 0); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - (e.width / 2 if center else 0), y); c.set_source_rgb(*col(colr)); c.show_text(s)
def arrow(pts, colr, lw=5, dash=None):
    c.save(); c.set_source_rgb(*col(colr)); c.set_line_width(lw); c.set_dash(dash or [])
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke(); c.restore()
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1, y1); c.line_to(x1 - 22 * math.cos(a - .4), y1 - 22 * math.sin(a - .4)); c.line_to(x1 - 22 * math.cos(a + .4), y1 - 22 * math.sin(a + .4)); c.close_path()
    c.set_source_rgb(*col(colr)); c.fill()
def cam(name, x, y, aim, fov, length, colr, shots):
    a = math.atan2(aim[1] - y, aim[0] - x); f = math.radians(fov) / 2
    c.move_to(x, y); c.line_to(x + length * math.cos(a - f), y + length * math.sin(a - f)); c.line_to(x + length * math.cos(a + f), y + length * math.sin(a + f)); c.close_path()
    c.set_source_rgba(*col(colr), .16); c.fill_preserve(); c.set_source_rgba(*col(colr), .9); c.set_line_width(2.5); c.stroke()
    c.arc(x, y, 22, 0, 2 * math.pi); c.set_source_rgb(*col(colr)); c.fill()
    text(name, x, y + 8, 20, '#ffffff', center=True); text(shots, x, y + 50, 21, colr, center=True)
c.set_source_rgb(*col('#f4f1ea')); c.paint()
text('MY AI MADE ME RICH v5: STREET plan (top view) + cameras, 15 Dec', 30, 48, 30)
text('North = into the picture (away from the camera). Solid = now; dashed orange = the proposal (shots 5+6 as one wide).', 30, 84, 19, '#555555', False)
# the T junction's cross street and the casino behind it
rect(150, 300, 1200, 120, '#8d939c', '#555555'); text('CROSS STREET (T junction)', 560, 372, 22, '#ffffff')
rect(640, 150, 440, 140, '#5a2448', '#2a0f20'); text('CASINO', 790, 215, 28, '#ffd54a'); text('door', 830, 270, 18, '#ffffff', False)
c.rectangle(820, 280, 70, 10); c.set_source_rgb(*col('#ffd54a')); c.fill()
# the street, running from the camera's side into depth, right of the church
rect(760, 420, 300, 820, '#8d939c', '#555555'); arrow([(910, 1180), (910, 470)], '#ffffff', 3, [18, 18]); text('THE STREET', 930, 820, 22, '#ffffff')
# the church, its steps facing the camera; the near pavement in front
rect(230, 560, 470, 430, '#e9edf2', '#555555'); text('CHURCH', 380, 740, 30); text('GOD SAVES', 390, 780, 18, '#2f5a3a')
rect(260, 990, 410, 80, '#d5dbe3', '#555555'); text('steps', 560, 1040, 20, '#333333', False)
rect(60, 1070, 1300, 170, '#cfd3d8', '#999999', 2); text('near pavement', 80, 1100, 18, '#555555', False)
# people
def dot(x, y, r, colr, label, dy=-18):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col(colr)); c.fill(); text(label, x, y + dy, 18, colr, center=True)
dot(420, 1030, 14, '#1d2b4f', 'Hoody (steps)', -22); dot(490, 1048, 9, '#e08a2c', 'cat', 30)
dot(470, 1300, 14, '#1d2b4f', 'Hoody (8-9)', 38)
# the car now: in front of the steps, facing right; its path in from the left, then away into the street
rect(330, 1120, 330, 110, '#e0242f', '#7a0e15'); text('CAR (6-9)', 430, 1185, 22, '#ffffff')
dot(560, 1150, 10, '#ffffff', '', 0); dot(470, 1150, 10, '#ffd34d', '', 0); text('MY AI', 545, 1112, 16, '#7a0e15'); text('Eva', 455, 1112, 16, '#7a0e15')
arrow([(20, 1175), (320, 1175)], '#e0242f', 6); text('6: in from the left,', 70, 1140, 18, '#e0242f'); text('stops with a bounce', 70, 1210, 18, '#e0242f')
arrow([(670, 1175), (880, 1175), (910, 1060), (910, 440)], '#e0242f', 6, [4, 0]); text('9: away to the casino', 930, 1010, 18, '#e0242f')
# the proposal
c.save(); c.set_dash([14, 10]); c.rectangle(770, 1100, 280, 105); c.set_source_rgb(*col('#ff8c1a')); c.set_line_width(4); c.stroke(); c.restore()
text('PROPOSAL: car stops at', 1070, 1130, 18, '#ff8c1a'); text('the corner (sankryža)', 1070, 1155, 18, '#ff8c1a')
arrow([(420, 1030), (600, 1070), (760, 1150)], '#ff8c1a', 4, [12, 8]); text('Hoody gets up, walks 2-3 steps', 520, 960, 18, '#ff8c1a')
# the 180-degree line: Hoody <-> the car
text('All street cameras look north from the camera side: no reverse angle, screen direction kept (car always moves left -> right).', 30, 1290, 18, '#7a3cc8')
# cameras
cam('S1', 640, 1620, (650, 600), 44, 1340, '#1f77b4', '5, 11, 13  WIDE')
cam('S2', 470, 1470, (470, 1160), 34, 280, '#2ca02c', '6  MED (car)')
cam('S3', 560, 1380, (520, 1140), 24, 220, '#d62728', '7  CU')
cam('S4', 520, 1560, (560, 900), 40, 720, '#9467bd', '8, 9  MED-WIDE')
cam('S5', 1180, 560, (860, 290), 30, 260, '#8c564b', '12  CU Eva (casino door)')
cam('S6', 300, 1430, (430, 1030), 40, 330, '#17becf', '14  MED steps')
# HOME inset
rect(1100, 1330, 370, 330, '#fbeee0', '#555555'); text('HOME (1-4)', 1120, 1365, 22)
rect(1140, 1460, 180, 60, '#a5713d', '#5b3a1c'); text('desk', 1200, 1497, 16, '#ffffff', False); dot(1200, 1440, 10, '#1d2b4f', 'Hoody', -16); dot(1275, 1445, 9, '#ffffff', '', 0); text('MY AI', 1255, 1430, 14, '#555555')
rect(1360, 1380, 80, 20, '#bfe0f2', '#555555'); text('window', 1355, 1420, 14, '#555555', False)
cam('A', 1230, 1640, (1230, 1450), 44, 150, '#1f77b4', ''); text('A: 1, 3 MED', 1120, 1600, 16, '#1f77b4'); text('B: 2 insert (laptop)', 1290, 1580, 14, '#2ca02c'); text('C: 4 CU', 1120, 1625, 16, '#d62728')
text('K: 10 insert, inside the casino (the slot machine)', 640, 135, 18, '#5a2448')
S.write_to_png(os.path.join(HERE, 'sheets/mmr5_plan_sheet.png')); print('ok')
