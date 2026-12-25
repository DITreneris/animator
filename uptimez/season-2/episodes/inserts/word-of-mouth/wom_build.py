"""Word of Mouth: checks wom_scenes.py and generates the pages from it.
  python3 wom_build.py            check, then write scripts/, wom-lines-v1.md, wom-orders-v1.md (exit 1 on any fault)
  python3 wom_build.py validate   plant 12 faults; every one must be caught
"""
import copy, os, re, sys
from collections import OrderedDict
import wom_scenes as W
H = os.path.dirname(os.path.abspath(__file__))
WPS, PAD = 2.6, 0.4          # spoken words a second; air per speaker turn (an estimate until the takes exist)
LO, HI = 28.0, 32.0          # the format's ~30 s
FLASH = re.compile(r"white wipe|flash to|full white|black frame", re.I)


def talk(sh):
    return sum(len(t.split()) / WPS + PAD for _, t, _ in sh["line"])


def total(ep):
    return round(sum(s["s"] for s in ep["shots"]), 1)


def base(n):
    return n.split(" (")[0]


def check(eps):
    f = []
    for ep in eps:
        t, tag = 0.0, f"#{ep['n']}"
        if not LO <= total(ep) <= HI:
            f.append(f"{tag} LENGTH {total(ep)} s")
        ids = [s["id"] for s in ep["shots"]]
        if len(set(ids)) != len(ids):
            f.append(f"{tag} IDS repeated")
        gags = [(sh, sh["gag"]) for sh in ep["shots"] if sh["gag"]]
        if len(gags) != 1:
            f.append(f"{tag} GAG {len(gags)} declared")
        beats = set()
        for i, sh in enumerate(ep["shots"]):
            if sh["gag"] and t + sh["gag"][0] > 1.0:
                f.append(f"{tag} GAG at {t + sh['gag'][0]:.1f} s, after 0:01")
            if sh["gag"] and not sh["gag"][1]:
                f.append(f"{tag} GAG not named")
            beats |= set(re.findall(r"\d", sh["beat"]))
            if sh["s"] < 0.5:
                f.append(f"{tag} {sh['id']} {sh['s']} s: under half a second is not seen")
            if talk(sh) > sh["s"] + 0.05:
                f.append(f"{tag} {sh['id']} LINE needs {talk(sh):.1f} s, has {sh['s']}")
            for who, text, _ in sh["line"]:
                if base(who).lower() not in [base(c).lower() for c in sh["cast"]]:
                    f.append(f"{tag} {sh['id']} {who} speaks but is not in the frame")
                if sh["where"] == "strap" and not ("TV" in who or "LIVE" in sh["set"] or "studio" in sh["set"]):
                    f.append(f"{tag} {sh['id']} STRAP on a video shot (straps are live only)")
            if FLASH.search(sh["join"]):
                f.append(f"{tag} {sh['id']} FLAT COLOUR FRAME in a join (lessons 114, 157)")
            t += sh["s"]
        if not ep["shots"][-1]["join"].startswith("→ frame 0"):
            f.append(f"{tag} LOOP not declared")
        if set("012345678") - beats:
            f.append(f"{tag} BEATS missing {sorted(set('012345678') - beats)}")
        cold = sum(s["s"] for s in ep["shots"] if s["beat"] == "open")
        if abs(cold - ep["cold"]) > 0.01 or cold > 1.2:
            f.append(f"{tag} COLD OPEN {cold} s (G2: 1.2 at most)")
        orders = [l for s in ep["shots"] for l in s["line"] if l[2].startswith("fixed")]
        if len(orders) != 1 or orders[0][1] != ep["order"] or base(orders[0][0]) != "Client":
            f.append(f"{tag} F4: the Client's order must be said once")
        if len(ep["protect"]) != 5 or len(ep["reads"]) != 5:
            f.append(f"{tag} G1/G4 need five rows each")
    if sum(e["cold"] > 0 for e in eps) > len(eps) / 2:
        f.append("SERIES G2: more than half have a cold open")
    if [e["n"] for e in eps if e["rewind"]] != [4]:
        f.append("SERIES G3: only #4 rewinds")
    if [e["n"] for e in eps if e["merge23"]] != [2, 6]:
        f.append("SERIES G4: beats 2+3 merge only in #2 and #6")
    for k in ("device", "opening", "victim", "price", "ruby"):
        if len({e[k] for e in eps}) != len(eps):
            f.append(f"SERIES anti-template: '{k}' repeats")
    th = [e["thick"] for e in eps]
    if any(b <= a for a, b in zip(th, th[1:])):
        f.append("SERIES F1: the envelope must get thicker")
    for e in eps:
        if ("Sofía" in e["seller"]) != (e["n"] >= 5):
            f.append(f"SERIES G1/D87: seller of #{e['n']}")
    return f


def validate():
    def plant(fn):
        e = copy.deepcopy(W.EPISODES); fn(e); return check(e)
    P = OrderedDict([
        ("too long", (lambda e: e[0]["shots"][3].update(s=9), "LENGTH")),
        ("gag late", (lambda e: e[1]["shots"][0].update(gag=(1.6, "x")), "after 0:01")),
        ("line too long", (lambda e: e[2]["shots"][1].update(s=1.0), "LINE needs")),
        ("speaker off", (lambda e: e[0]["shots"][2].update(cast=["Otto"]), "not in the frame")),
        ("strap on video", (lambda e: e[2]["shots"][9].update(where="strap", line=[("Mom", "One.", "")]), "STRAP")),
        ("white wipe", (lambda e: e[0]["shots"][0].update(join="white wipe"), "FLAT COLOUR")),
        ("no order", (lambda e: [s.update(line=[]) for s in e[4]["shots"] if s["id"] == "7a"], "F4")),
        ("second rewind", (lambda e: e[5].update(rewind=True), "G3")),
        ("four cold opens", (lambda e: [e[i].update(cold=1.2) for i in range(4)], "more than half")),
        ("thin envelope", (lambda e: e[4].update(thick=2), "thicker")),
        ("same device", (lambda e: e[1].update(device=e[0]["device"]), "anti-template")),
        ("Don sells #5", (lambda e: e[4].update(seller="Don"), "D87")),
    ])
    bad = 0
    for name, (fn, want) in P.items():
        ok = any(want in x for x in plant(fn)); bad += not ok
        print(("caught  " if ok else "MISSED  ") + name)
    return bad


def page(ep):
    o = [f"# Word of Mouth #{ep['n']}: *{ep['title']}* · script v1", "",
         "Generated from `../wom_scenes.py` by `../wom_build.py`: change it there, never here. "
         "**Every line is a proposal** until Tomas picks it, except the Client's order (F4).", "",
         "| | |", "|---|---|", f"| Place | {ep['place']} |", f"| Length | {total(ep)} s, {len(ep['shots'])} shots, 9:16 |",
         f"| Sponsor card | {ep['target']} |", f"| Victim | {ep['victim']}: {ep['weakness']} |", f"| Price | {ep['price']} |",
         f"| Who sells after it | {ep['seller']} |", f"| Opens on | {ep['opening']} |", f"| Cuts by | {ep['device']} |",
         f"| Envelope | {ep['thick']} of 6 in thickness; Ruby {ep['ruby']} |", f"| Loop | {ep['loop']} |", "",
         f"**Story.** {ep['logline']}", "", f"**The one joke.** {ep['mechanism']}. **The picture:** {ep['icon']}.", ""]
    g = next(s for s in ep["shots"] if s["gag"])["gag"]
    o += [f"**0:01.** At {g[0]} s: {g[1]}.", "", "## Shots", "",
          "| Shot | Time | Set · size | What happens | What it does to someone | Line (proposal) | Out by |", "|---|---|---|---|---|---|---|"]
    t = 0.0
    for s in ep["shots"]:
        ln = "<br>".join(f"{w.upper()}: \"{x}\"<br>*or: {a}*" if not a.startswith("fixed") else f"{w.upper()}: \"{x}\" **(fixed)**" for w, x, a in s["line"])
        ln += f"<br>({s['where']})" if s["line"] else ""
        snd = f" *Sound: {s['sound']}.*" if s["sound"] else ""
        o.append(f"| **{s['id']}** | {t:.1f}–{t + s['s']:.1f} | {s['set']} · {s['size']} | {s['action']}.{snd} | {s['reaction'] or '—'} | {ln or '—'} | {s['join']} |")
        t = round(t + s["s"], 1)
    o += ["", "## Protect list (the bottom goes first)", ""] + [f"{i}. {p}" for i, p in enumerate(ep["protect"], 1)]
    o += ["", f"If it runs long, shorten in this order: {ep['cutlist']}.", "", "## State of the props and rooms", ""] + [f"- {x}." for x in ep["state"]]
    o += ["", "## Hands", "", "| Shot | Who | What the hand does | From | Status |", "|---|---|---|---|---|"]
    for s in ep["shots"]:
        o += [f"| {s['id']} | {w} | {j} | {src} | {st} |" for w, j, src, st in s["hands"]]
    o += ["", "## The mute test", "", "Two fresh viewers, frames only, no script. Pass: both tell back at least four of these five.", ""]
    o += [f"{i}. {p}" for i, p in enumerate(ep["reads"], 1)]
    return "\n".join(o) + "\n"


def lines():
    o = ["# Word of Mouth: every line on one sheet (v1)", "", "Generated from `wom_scenes.py`. Tomas picks: **A** the line, **B** the alternative, or his own wording. "
         "Nothing is voiced before the pick.", "", "| # | Shot | Who | A | B | Shown as | Room for it |", "|---|---|---|---|---|---|---|"]
    for ep in W.EPISODES:
        for s in ep["shots"]:
            for w, x, a in s["line"]:
                o.append(f"| {ep['n']} | {s['id']} | {w} | \"{x}\" | {a} | {s['where']} | {len(x.split()) / WPS + PAD:.1f} of {s['s']} s |")
    return "\n".join(o) + "\n"


def orders():
    o = ["# Word of Mouth: hands and rooms, counted (v1)", "", "Generated from `wom_scenes.py`. HAVE = the cell or frame exists. REUSE = made once in an earlier shot of this series. EDIT = one Gemini edit of it (a badge off, a new screen, a prop). "
         "ORDER = a new Gemini paint on the shot's own work frame (the rig's hands drawn in as the guide, one frame per request). ROW = the gesture needs its row on the hands page first.", "",
         "| # | HAVE | REUSE | EDIT | ORDER | ROW |", "|---|---|---|---|---|---|"]
    tot = dict.fromkeys(("HAVE", "REUSE", "EDIT", "ORDER", "ROW"), 0)
    for ep in W.EPISODES:
        c = dict.fromkeys(tot, 0)
        for s in ep["shots"]:
            for h in s["hands"]:
                c[h[3]] += 1; tot[h[3]] += 1
        o.append(f"| {ep['n']} {ep['title']} | " + " | ".join(str(c[k]) for k in tot) + " |")
    o += ["| **all** | " + " | ".join(f"**{tot[k]}**" for k in tot) + " |", "", "A gesture used in several shots is counted at each shot.", "",
          "## Rooms", "", "| Room | Episodes | Shots |", "|---|---|---|"]
    r = OrderedDict()
    for ep in W.EPISODES:
        for s in ep["shots"]:
            r.setdefault(s["set"], []).append((ep["n"], s["id"]))
    for k, v in sorted(r.items(), key=lambda kv: -len(kv[1])):
        o.append(f"| {k} | {', '.join('#' + str(n) for n in sorted({a for a, _ in v}))} | {len(v)} |")
    o += ["", "## To paint, episode by episode", ""]
    for ep in W.EPISODES:
        o += [f"### #{ep['n']} {ep['title']}", ""]
        o += [f"- **{s['id']}** {w}: {j} ({src}) — {st}" for s in ep["shots"] for w, j, src, st in s["hands"] if st not in ("HAVE", "REUSE")] + [""]
    return "\n".join(o)


if __name__ == "__main__":
    if sys.argv[1:] == ["validate"]:
        sys.exit(1 if validate() else 0)
    faults = check(W.EPISODES)
    for ep in W.EPISODES:
        print(f"#{ep['n']} {ep['title']:<12} {total(ep):>5} s  {len(ep['shots'])} shots  {sum(len(s['line']) for s in ep['shots'])} lines")
    if faults:
        print("\n".join(faults)); sys.exit(1)
    os.makedirs(os.path.join(H, "scripts"), exist_ok=True)
    for ep in W.EPISODES:
        open(os.path.join(H, "scripts", f"wom-0{ep['n']}-{ep['slug']}-script-v1.md"), "w").write(page(ep))
    open(os.path.join(H, "wom-lines-v1.md"), "w").write(lines())
    open(os.path.join(H, "wom-orders-v1.md"), "w").write(orders())
    print("pages written, 0 faults")
