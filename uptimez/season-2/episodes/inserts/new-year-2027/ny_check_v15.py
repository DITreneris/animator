"""Step 3 check: in every frame where Don is in the slot, the bar's end against his head (pixels at 1080; + = gap, - = overlap); and the bar never goes back more than the wind-up."""
import sys; sys.argv = ["x", "/dev/null"]
import ny_film_v15 as M, numpy as np, math
rows = []; prev = None; worst_back = 0
for n in range(M.NF):
    t = n / M.FPS
    if not (t < M.POP or t >= M.IN): prev = None; continue
    x1, _ = M.bar_x(t); bar = M.GX + M.G * 2 * x1; d, T = M.stuck_M(t); k = M.pick(t)[0]
    lay = M.swing(d.draw(T, 18, 22), M.sway(t) if k != "R" else 0); band = (np.abs(lay[470:610, :, :3].astype(int) - [168, 197, 246]).sum(2) < 40) & (lay[470:610, :, 3] > 200) if k == "R" else lay[500:575, :, 3] > 128
    cols = np.where(band.sum(0) > 2)[0]; left = int(cols.min()) - (3 if k == "R" else 0); wind = M.windup(t) > 0; rows.append((n, t, k, left - bar, wind))
    if prev is not None and not wind and t < M.POP: worst_back = min(worst_back, x1 - prev)
    if not wind: prev = x1
r = [q for q in rows if not q[4]]; w = [q for q in rows if q[4]]
print("frames checked", len(rows)); print("contact (not wind-up): gap min %.1f max %.1f px" % (min(q[3] for q in r), max(q[3] for q in r)))
print("wind-up frames %d: gap max %.1f px" % (len(w), max(q[3] for q in w))); print("bar's largest step back outside wind-up: %.1f units" % worst_back)
bad = [q for q in r if abs(q[3]) > 4]; print("frames over 4 px:", [(q[0], round(q[1], 2), q[2], round(q[3], 1)) for q in bad][:20])
