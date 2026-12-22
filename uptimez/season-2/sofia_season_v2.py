"""Season 2 · Sofía's faces, poses and hands, episode by episode, v2 (22 Dec 2026): her ARC told in faces.
Tomas: "priskirk veidus season 2, kad būtų įvairovė, kad nesikartotų ir Sofía augtų kaip personažas".
Faces: library_v3/faces/cut (set B, 300-371, 500-510). Two kinds (Tomas, 22 Dec, "darom"):
  BASE (repeat freely, any episode, any shot): talking 312-314, blinks 318-319, listening/reading 360, 361, 320, 321.
  CEO VOICE 315-317: base too, but E18 only (the voice she grows into).
  ARC faces (all the others): ONCE in the season. This table holds each episode's KEY beats only; the boards add
  shots with BASE faces, code faces (moving shots, twist close-ups) and new ARC faces from the reserve.
"code" = her rig's face on a twist close-up (rule 9: the pupils travel). Run it: it fails on a repeat.

The arc (her want: authority of her own, never a faked record):
  I   THE MASK  (E01-E04): a smile for the room that slips when Don turns away; alone, she drops it.
  II  SEEING    (E05-E11): she checks, notes, refuses; learns who really runs the show (Father, Ruby).
  III OWNING    (E13-E18): she stops reacting: composed, knowing, the CEO voice; she ends on a wink she chose,
                           the answer to E01's forced smile (500 -> 347).
Her voice grows too: E01 talks in 312-314 (her voice), E18 in 315-317 (the CEO voice)."""
import sys, json, os
LIB = "/home/claude/uptimez/the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3/faces/cut/faces.json"
NOT_CANON = {"CEO4": "crossed forearms", "C8": "crossed forearms", "A13": "crossed forearms", "226": "a loose hand"}
REPEAT_OK = {"201", "202", "CU", "-"}
BASE = {312, 313, 314, 318, 319, 360, 361, 320, 321}
CEO_VOICE = {315, 316, 317}
S = [  # act, ep, beat, pose, hand, faces (in order), note
 ("I","01","first look in the hall, new season, new suit","D1","202",[500],"ON DUTY: the smile for the room"),
 ("I","01","'Next week she'll want a raise.' (L13)","D4","203",[312,313,314,318],"her own voice, then a smile blink"),
 ("I","01","Don turns away","CU","-",[502,503],"the smile slips, coast clear: the mask, planted"),
 ("I","02","the hall TV: Don a star on Ruby's show","CU","-",[349],"STRAINED: smiling at his fame (cameo, board's call)"),
 ("I","03","the napkin out BEFORE the spill","A12","221",[302],"CHARM"),
 ("I","03","her spoon taps the glass","D6","219",[311],"BETTER"),
 ("I","03","Ruby returns it soaked, she closes her hand on it","D2","215",[307,501],"FREEZE, STILL HERE: the smile held (never a tantrum)"),
 ("I","04","alone in the hall: rehearses the spoon flick (twist ACTION)","D14","217",[504,303],"DROP THE ACT, DEADPAN: alone, the mask is off"),
 ("I","04","the flick lands","D10","218",[301],"SMIRK: the smile Father sees"),
 ("II","05","MENTIONED 0 -> 1, the mugs jump","CU","-",[365],"REALLY? (cameo)"),
 ("II","06","Don pushes inflated sales at her","D9","209",[305],"CONTEMPT"),
 ("II","06","she hands the sheet back blank (twist ACTION)","A9","222",[371,319],"POKER FACE, DEADPAN BLINK: the refusal, nothing shown"),
 ("II","07","a thousand mentions on the counter, one customer","CU","-",[337],"RECHECK: she checks the number (cameo)"),
 ("II","08","CEO mirror: her chair drops to her eyes","SEAT2","225",[308],"DROP"),
 ("II","08","looks up at his throne","D12","208",[309,363],"RESIGNED, then NOTED: she files it (G3 plant)"),
 ("II","09","Don bows alone to the empty hall, her crew filming","CU","-",[332],"HOLDING LAUGHTER (cameo)"),
 ("II","11","her CV under Father's glass, the ring over her photo","D7","204",[306],"EW"),
 ("II","11","sees Father's LIVE CALL give Ruby her orders (WATCHER)","CU","201",["code"],"twist close-up, rule 9"),
 ("II","11","after the call: she knows whose show it is","CU","-",[346],"PLOTTING: the turn of her arc"),
 ("III","13","Fight Night: Don's pat rolls the robot off","CU","-",[356],"AMUSED (cameo)"),
 ("III","15","Ruby's LIVE smile on, the offer","D11","207",[310],"FAKE SMILE: she plays it back"),
 ("III","15","LIVE off: Ruby's face cools (WATCHER, G2 pays)","CU","202",["code"],"twist close-up, rule 9"),
 ("III","15","straightens her lapel","C9","228",[322],"KNOWING"),
 ("III","16","the Client learns to read Don's thumb","CU","-",[335],"I KNEW IT (cameo)"),
 ("III","17","Don approves his own defeat","CU","-",[359],"COMPOSED: she does not gloat (cameo)"),
 ("III","18","'Human approval required.' She reads before she approves (L1)","D13","211",[320,304],"READING, SIDE-EYE: never a faked record"),
 ("III","18","the signature (if she speaks: the CEO voice)","S6","224",[315,316,317],"CEO CLOSED / HALF / OPEN"),
 ("III","18","the throne at exactly the height she wanted (G3 pay)","CEO3","-",[323],"SATISFIED"),
 ("III","18","the last look to camera, in the ivory suit","CEO2","-",[347],"WINK: the answer to E01's 500"),
]
lib = json.load(open(LIB)) if os.path.exists(LIB) else {}
bad, seen, used = [], {}, {}
for act, ep, beat, pose, hand, faces, note in S:
    for x in (pose, hand):
        if x in NOT_CANON: bad.append(f"E{ep} {x}: {NOT_CANON[x]}")
        if x in seen and x not in REPEAT_OK: bad.append(f"E{ep} {x} repeats (E{seen[x]})")
        seen.setdefault(x, ep)
    if pose.startswith("CEO") and ep != "18": bad.append(f"E{ep} {pose}: the ivory suit is E18 only (D80)")
    for f in faces:
        if f == "code": continue
        if lib and str(f) not in lib: bad.append(f"E{ep} face {f} not in the library")
        if f in CEO_VOICE and ep != "18": bad.append(f"E{ep} face {f}: the CEO voice is E18 only")
        if f in BASE or f in CEO_VOICE: continue
        if f in used: bad.append(f"E{ep} face {f} repeats (E{used[f]})")
        used.setdefault(f, ep)
if __name__ == "__main__":
    for act, ep, beat, pose, hand, faces, note in S:
        names = " > ".join(f"{f} {lib[str(f)]['name']}" if str(f) in lib else str(f) for f in faces)
        print(f"{act:3} E{ep} {pose:5} {hand:3} {names:48} {beat}")
    for b in bad: print("FAIL", b)
    print(f"{len(S)} beats · {len(used)} arc faces, each once · base {len(BASE)} + CEO voice 3 repeat freely · "
          f"{len(lib) - len(used) - len(BASE) - len(CEO_VOICE)} arc faces in reserve for the boards")
    sys.exit(1 if bad else 0)
