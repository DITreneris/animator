"""One Star v32, stage 3 step 2: the hand-jobs table as data (plan section 7b v2). Every row names its job on the rules
page through canon_enforce.job() before anything is drawn; a job with no row (None) is a ROW test first (section 0.2).
Sources: CUT an existing Gemini cut-out of that pose (laid on v32's rig, checked on the still); LIB a library cell to
paint from on v32's own work frame (a reference, never cut out); NEW a new Gemini paint; CODE a coded canon row
(inserts, the robot); ROW no job-table row yet.

  python3 os32_hands_table.py         -> checks every job name, prints the markdown table and the counts
"""
import canon_enforce as ce

# (v31 shot, v32 camera, who, what the hands do, [jobs], source, id)
TABLE = [
    ("1.1 open", "WIDE, DON", "Don", "his phone in one hand, the other hanging", ["phone_grip", "quiet"], "NEW (LIB Don D1 + phone) + CUT D-stand", "OS-D1"),
    ("1.1 (0.4)", "DON_CU, DON", "Don", "both arms thrown up in shock", [None], "ROW (silhouettes, 2 cold viewers, a new row)", "OS-D3"),
    ("1.1 (0.6)", "DON", "Don", "relief: a hand to his chest", ["palm"], "LIB Don D9", "OS-D2"),
    ("1.1 (1.0)", "DON_CU, DON", "Don", "horror: hands on his head", [None], "ROW (as OS-D3)", "OS-D4"),
    ("1.1, 1.4", "DON, ROBOT_CU", "robot", "catches the phone, holds it up, tosses it back", [], "CODE (robot gripper, canon)", "-"),
    ("1.4", "DON", "Don", "a raised finger to the visor, the other hanging", ["point", "quiet"], "CUT D-point", "D-point"),
    ("2.1", "DON", "Don", "phone at his chest, the other hanging", ["phone_grip", "quiet"], "NEW (phone) + CUT D-stand", "OS-D5"),
    ("3.1", "DON", "Don", "points at the robot, then hangs", ["point", "quiet"], "LIB Don D6 + CUT D-stand", "OS-D6"),
    ("3.2 (R1)", "DOOR, WIDE", "Client", "walks in, hands at his sides", ["quiet"], "CTM 2.1's walk (ctm_walk21: the rig's K1 on top), checked at stage 6", "R1"),
    ("3.2", "SOFIA, WIDE", "Sofía", "the clipboard at her hip, the other hanging", ["clutch", "quiet"], "NEW (the HR-card paint's method, E16 2.5) + CUT S2", "OS-S1"),
    ("3.3", "OTS", "Don", "holds the printout up by its top corners", ["board_two"], "NEW (the printout in os32_printout's look)", "OS-D7"),
    ("3.4", "insert", "Client", "a finger traces the plan", ["point_t"], "CODE (point_t)", "-"),
    ("3.4b", "CLIENT", "Client", "holds the printout's lower edge in both hands", ["clutch", "clutch"], "NEW", "OS-C2"),
    ("3.5", "CLIENT, CLIENT_CU", "Client", "the crumpled ball (B+) raised in a fist, the other hanging", ["fist", "quiet"], "LIB Client D11 (the arm) + NEW (the ball in the fist)", "OS-C3"),
    ("3.5b", "DON", "Don", "hands hanging, hit", ["quiet"], "CUT D-stand", "D-stand"),
    ("4.1", "AT_DOOR", "Pam", "STOP palm raised, the roll to her chest in the other", ["palm", "wrap_palm"], "LIB Pam G5 + NEW (the roll)", "OS-P1"),
    ("4.2b", "AT_DOOR", "Pam", "points down at his pocket", ["point"], "LIB Pam D7", "OS-P2"),
    ("4.2b", "AT_DOOR", "Client", "one hand in his pocket, the other hanging", ["quiet"], "CUT K1", "K1"),
    ("4.3a", "CLIENT_CU", "Client", "pulls the torn piece (TEAR7) out of his pocket", ["pinch"], "NEW (close)", "OS-C4"),
    ("4.3s", "insert", "Client", "holds the torn piece up", ["clutch"], "NEW (the piece = os32_printout.piece7)", "OS-C5"),
    ("4.4", "AT_DOOR", "Pam", "hands hanging", ["quiet"], "CUT P-D1 (os32_pam_hands)", "P-D1"),
    ("4.4", "AT_DOOR", "robot", "holds the HUMAN sign on its pole", [], "CODE (robot gripper, canon)", "-"),
    ("5.1", "AT_DOOR", "Pam", "her phone in one hand", ["phone_grip", "quiet"], "NEW (phone) + CUT P-D1", "OS-P3"),
    ("5.1", "AT_DOOR", "Client", "his phone held out", ["phone_grip", "quiet"], "NEW (phone)", "OS-C6"),
    ("5.2", "insert", "Pam", "writes the number on the tape", ["pinch"], "CODE (pinch v9.1, the pen)", "-"),
    ("5.3", "insert", "Client", "taps SAVE", ["tap_insert"], "CODE (tap_insert v10)", "-"),
    ("5.4c", "WIDE", "Don, Pam", "hands hanging", ["quiet"], "CUT D-stand, CUT P-D1", "-"),
    ("6.1", "CLIENT", "Client", "phone at his chest, thumb typing", ["phone_grip"], "NEW (as OS-C6 if the pose is the same)", "OS-C6"),
    ("6.2", "insert", "Client", "taps the update", ["tap_insert"], "CODE (tap_insert v10)", "-"),
    ("6.3", "DESK", "Pam", "turns her phone face down on the desk", ["palm"], "LIB Pam D16 (hands flat on a table)", "OS-P4"),
    ("6.5", "SOFIA", "Sofía", "arms hanging, the clipboard under her arm", ["quiet"], "CUT S2 + NEW (the clipboard)", "OS-S2"),
    ("6.6a", "DON, DON_CU", "Don", "the phone clutched in both hands at his chest", ["phone_grip", "phone_grip"], "NEW (Sofía A7's two-hand hold as the reference)", "OS-D8"),
]


def check():
    for row in TABLE:
        for j in row[4]:
            if j is not None:
                ce.job(j)                    # raises on a name that is not a row


def markdown():
    out = ["| v31 shot | v32 camera | Who | Hands do | Job (rules page) | Source | Id |", "|---|---|---|---|---|---|---|"]
    for shot, cam, who, does, jobs, src, id_ in TABLE:
        j = " + ".join("`%s`" % x if x else "**no row**" for x in jobs) or "robot (code)"
        out.append("| %s | %s | %s | %s | %s | %s | %s |" % (shot, cam, who, does, j, src, id_))
    ids = {r[6] for r in TABLE}
    new = sorted({r[6] for r in TABLE if r[5].startswith("NEW") or "+ NEW" in r[5] or r[5].startswith("LIB")})
    row = sorted({r[6] for r in TABLE if r[5].startswith("ROW")})
    cut = sorted({r[6] for r in TABLE if r[5].startswith("CUT") and r[6] != "-" and r[6] not in new}
                 | {"D-stand", "P-D1", "S2"})
    out.append("")
    out.append("**Count:** %d Gemini paints to make (%s); %d poses from existing cut-outs (%s); %d jobs without a row "
               "(%s); inserts and the robot in code." % (len(new), ", ".join(new), len(cut), ", ".join(cut), len(row), ", ".join(row)))
    return "\n".join(out)


if __name__ == "__main__":
    check()
    print(markdown())
