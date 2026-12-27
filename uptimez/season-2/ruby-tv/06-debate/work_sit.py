"""Gemini order 3: Ruby and Cain in the studio's armchairs, the bag beside his chair (Tomas, 27 Dec, 17:40: sitting first, walking after).
All ours: the studio with Ruby from Ruby TV 2 (44a_sofa), Cain from the dinner (cain_dinner_16x9), his shoes from turn_08, her microphone arm from ruby_palm, the bag.   python3 work_sit.py -> gemini/3_sit_work.png"""
import os, cv2, cairo, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); S2 = H_ + '/../..'; im = cv2.imread(S2 + '/ruby-tv/02-suzan/film/gemini/44a_sofa.jpg'); src = im.copy(); H, W = im.shape[:2]
INK = (.20, .10, .09); CREAM, SHADE, RED, WALL, PURP, GOLD = (.965, .94, .875), (.87, .80, .69), (.72, .055, .145), (.885, .82, .70), (.612, .357, .376), (.86, .72, .42)
def ink(f):
    global im
    b = np.zeros((H, W, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); f(c); s.flush(); a = b[..., 3:] / 255.; im = (im * (1 - a) + b[..., :3]).clip(0, 255).astype(np.uint8)
def poly(c, P, col, lw=8):
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*(INK if lw else col)); c.set_line_width(lw or 2); c.stroke()
def lay(q, k, x, y, ax, ay):
    global im
    m = np.float32([[k, 0, x - ax * k], [0, k, y - ay * k]]); a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), m, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); w = (p[..., 3:] / 255).clip(0, 1); im = (im * (1 - w) + p[..., :3]).clip(0, 255).astype(np.uint8)
def cut(q, P): m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); q = np.dstack([q[..., :3], np.minimum(m, q[..., 3] if q.shape[2] == 4 else 255)]); return q
# 1. the guest's place, empty
def empty(c):
    poly(c, [(890, 880), (1300, 880), (1300, 1328), (890, 1328)], PURP, 0); poly(c, [(890, 880), (929, 880), (929, 1328), (890, 1328)], (.855, .62, .57), 0); poly(c, [(1023, 880), (1050, 880), (1050, 1328), (1023, 1328)], GOLD, 0)
    poly(c, [(890, 1326), (1300, 1326), (1300, 1350), (890, 1350)], GOLD, 0); poly(c, [(890, 1350), (960, 1350), (960, 1520), (890, 1520)], WALL, 0)
    poly(c, [(1235, 1640), (1449, 1640), (1449, 1655), (1235, 1655)], GOLD, 0); poly(c, [(1365, 1500), (1449, 1500), (1449, 1632), (1365, 1632)], WALL, 0); poly(c, [(1360, 1655), (1449, 1655), (1449, 2110), (1225, 2110), (1225, 1920), (1330, 1840)], RED, 0)
    poly(c, [(940, 1500), (950, 1380), (985, 1335), (1040, 1328), (1290, 1328), (1335, 1345), (1354, 1385), (1340, 1520), (1172, 1575), (1160, 1720), (940, 1720)], CREAM); poly(c, [(800, 1700), (1150, 1700), (1150, 1800), (800, 1790)], CREAM); poly(c, [(745, 1800), (1150, 1805), (1200, 1895), (750, 1860)], CREAM, 0); poly(c, [(770, 1870), (1000, 1885), (1000, 2060), (780, 2060)], RED, 0); c.move_to(750, 1860); c.line_to(1200, 1898); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
ink(empty); im[880:1500, 868:930] = src[880:1500, 864:865]; im[880:1326, 930:1022] = src[872, 980]; im[880:1326, 1051:1300] = src[872, 1120]; im[1350:1500, 1356:1449] = src[1420, 1420]
im[1490:1860, 1155:1380] = src[1490:1860, 1155:1380]; z = src[1488:1800, 545:690][:, ::-1]; im[1488:1800, 723:868] = z
im[1350:1530, 868:938] = src[1420, 860]; ink(lambda c: poly(c, [(1360, 1656), (1449, 1656), (1449, 2110), (1245, 2110), (1245, 1900), (1338, 1835)], tuple(src[1700, 712][::-1] / 255.), 0))
im[1500:1655, 1385:1449] = src[1560, 1440]; im[1636:1654, 1385:1449] = src[1645, 712]
# 2. Cain sits
k, dx, dy = .80, -527, 900; D = cv2.imread(S2 + '/episodes/inserts/word-of-mouth/gemini_cain/cain_dinner_16x9.jpg'); BLUE, REDS = (.16, .33, .68), (.86, .17, .19); t8 = cv2.imread(S2 + '/characters/politician/turn_08.png', -1); t8[:600] = 0; lay(t8, 1.75, 912, 2050, 320, 728)
ink(lambda c: (poly(c, [(985, 1530), (1235, 1530), (1222, 1680), (1040, 1712), (1010, 1850), (925, 1850), (918, 1680), (940, 1620)], REDS), poly(c, [(900, 1530), (1040, 1530), (1010, 1610), (930, 1670), (922, 1850), (822, 1850), (806, 1680), (822, 1610)], BLUE)))
BODY = [(1718, 160), (1728, 118), (1770, 88), (1850, 72), (1940, 76), (2010, 95), (2065, 130), (2100, 175), (2118, 225), (2112, 275), (2098, 312), (2098, 345), (2088, 375), (2068, 402), (2048, 402), (2042, 440), (2080, 470), (2180, 512), (2198, 540), (2222, 640), (2240, 760), (2232, 806), (2180, 822), (2052, 842), (2040, 836), (2036, 812), (1990, 808), (1940, 838), (1890, 838), (1866, 826), (1864, 808), (1840, 806), (1770, 796), (1722, 786), (1706, 765), (1712, 720), (1760, 640), (1790, 590), (1802, 560), (1820, 525), (1870, 505), (1918, 498), (1880, 490), (1866, 470), (1858, 425), (1836, 390), (1838, 350), (1832, 320), (1830, 290), (1828, 250), (1836, 215), (1790, 220), (1745, 222), (1722, 200)]
lay(cut(D, BODY), k, dx, dy, 0, 0)
ink(lambda c: (poly(c, [(838, 1488), (872, 1452), (934, 1470), (926, 1534), (880, 1546), (842, 1526)], BLUE, 0), poly(c, [(928, 1470), (946, 1474), (940, 1536), (922, 1532)], (.97, .97, .98), 5), poly(c, [(893, 1846), (912, 1846), (908, 1990), (898, 1990)], (.12, .2, .45), 0)))                       # the candle glass off his sleeve
# 3. her microphone arm; the watch hand's old forearm goes
ink(lambda c: (poly(c, [(262, 1480), (300, 1470), (396, 1530), (392, 1585), (262, 1590)], (.97, .95, .89), 0), poly(c, [(262, 1590), (398, 1580), (398, 1625), (262, 1625)], (.13, .12, .15), 0)))
im[1560:1625, 215:262] = src[1560:1625, 215:262]; Q = lambda X, Y: ((X - 731) / .677, Y / .677); A = [(733, 975), (738, 1003), (748, 1018), (766, 1020), (800, 1003), (858, 972), (893, 938), (901, 952), (930, 953), (936, 918), (950, 912), (951, 880), (946, 852), (934, 843), (951, 835), (953, 784), (947, 780), (954, 755), (946, 730), (918, 718), (888, 730), (880, 755), (887, 780), (881, 786), (879, 832), (889, 842), (872, 868), (864, 896), (850, 895), (826, 908), (818, 925), (770, 950)]
lay(cut(cv2.imread(S2 + '/runway/reusable/ruby-otto-hero/ruby_palm.png', -1), [Q(*p) for p in A]), .62, 408, 1190, 282, 1005)
# 4. the suitcase's place becomes the side of the chair; the bag
ink(lambda c: (poly(c, [(1232, 1735), (1358, 1735), (1345, 1838), (1230, 1892)], tuple(src[1700, 1290][::-1] / 255.), 0), poly(c, [(1349, 1830), (1449, 1830), (1449, 1960), (1235, 1960), (1235, 1897)], tuple(src[1700, 712][::-1] / 255.), 0), c.move_to(1361, 1655), c.line_to(1347, 1832), c.line_to(1200, 1900), c.set_source_rgb(.30, .19, .15), c.set_line_width(6), c.stroke())); im[1634:1656, 1370:1449] = src[1634:1656, 712:713]
lay(cv2.imread(H_ + '/art/bag_jammed.png', -1), .36, 1262, 2060, 600, 800); cv2.imwrite(H_ + '/gemini/3_sit_work.png', im)
