"""Season 2 gate: Ruby is in every episode (Tomas 20 Dec, at the split sets' lock: "itraukiam patikra, kad Ruby butu
visame season 2"). Reads the episode table of season-2-concept-v3.md (one row per episode: number, title, beat, the
0:01 joke) and ruby-season-plan.json (episode -> how Ruby is in it, filled from Tomas's picks; a row there wins over
the concept text). An episode passes when its row or its plan entry names Ruby (or her show: GOOD MORNING, RUBY!,
"on air", "her show"). Exit 1 lists the episodes with no Ruby; nothing is ever filled in automatically.
  python3 ruby_season_gate.py [concept.md] [plan.json]"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONCEPT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "season-2-concept-v3.md")
PLAN = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "ruby-season-plan.json")
HITS = re.compile(r"\bRuby\b|GOOD MORNING, RUBY|\bon air\b|\bher show\b", re.I)


def episodes(path):
    rows = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*(\d{2})\s*\|\s*([^|]+)\|(.*)", line)
        if m:
            rows[int(m.group(1))] = (m.group(2).strip(), m.group(3))
    return rows


def main():
    rows = episodes(CONCEPT)
    plan = json.load(open(PLAN)) if os.path.exists(PLAN) else {}
    missing = []
    for n in range(1, 19):
        title, text = rows.get(n, ("(no row)", ""))
        how = plan.get("%02d" % n)
        ok = bool(how) or bool(HITS.search(text))
        src = "plan: " + how if how else ("concept" if ok else "-")
        print("%s  %02d  %-28s %s" % ("OK  " if ok else "MISS", n, title[:28], src))
        if not ok:
            missing.append(n)
    print("RUBY IN EVERY EPISODE: %s" % ("PASS" if not missing else "FAIL, no Ruby in %s" % ", ".join("%02d" % m for m in missing)))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
