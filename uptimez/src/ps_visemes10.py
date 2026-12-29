"""PICK A SIDE v10: every take's mouth shapes, as episode 13 and 16 (docs/rules-lipsync.md 3): Rhubarb 1.13, phonetic, the line's text.
-> ps_voices/visemes/<take>.json"""
import json, os, subprocess
RB = os.environ.get("RHUBARB", "/home/claude/rhubarb/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb")
T = {k: v["text"] for k, v in json.load(open("ps_voices/takes/takes.json")).items()}
T.update({"v10_who": "Who invited you?", "v10_general": "General Pam?", "v16_step": "General Pam? Your step!", "v10_her": "Her too.", "v10_denied": "Access denied.", "v10_ceo": "Border breach. One C E O."})
if __name__ == "__main__":
    for k, text in T.items():
        open("/tmp/_dlg.txt", "w").write(text); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "ps_voices/takes/%s.wav" % k, "-ar", "16000", "-ac", "1", "/tmp/_rh.wav"], check=True)
        out = "ps_voices/visemes/%s.json" % k; subprocess.run([RB, "-q", "-r", "phonetic", "-f", "json", "-d", "/tmp/_dlg.txt", "--extendedShapes", "GHX", "-o", out, "/tmp/_rh.wav"], check=True)
        print(k, text, " ".join("%s%.2f" % (c["value"], c["start"]) for c in json.load(open(out))["mouthCues"]))
