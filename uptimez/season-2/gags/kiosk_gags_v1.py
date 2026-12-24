"""Reusable kiosk gags v1 (22 Dec; Tomas: "make a few gags for reuse"). Each gag is a list of pieces from
kiosk-pay-library/ (folder, frames); this prints a strip per gag (stills only, no render).
  python3 kiosk_gags_v1.py [out]"""
import os, sys, cv2, numpy as np
S2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(S2, "kiosk-pay-library")
EXT = os.path.join(S2, "episodes/04-first-contract/set/set_gemini/exterior")
OUT = sys.argv[1] if len(sys.argv) > 1 else "."

GAGS = {
    "K1_bottomless": ("Father pays; the stack in his hand never gets thinner. Second pass: the bag on the counter is full.",
        [("close", [1, 4, 7]), ("front_solo", [1, 6, 12, 16]), ("3q", [12, 14]), ("close", [1, 4, 7])]),
    "K2_coming_soon": ("The queue waits at an empty kiosk; the cut answers why: the empty dome (AI-2).",
        [("ext", [4, 2]), ("back_wait_empty", [1, 5, 9, 13, 16]), ("dome", [16])]),
    "K3_out_of_reach": ("Benny holds the bagel out; the Client's hand reaches past it, twice; it lands on the third.",
        [("back_bagel", [1, 4, 8, 12, 16, 1, 16])]),
    "K4_count_again": ("Father counts a bill, looks at it, puts it back, peels the same bill again (stingy loop).",
        [("close", [1, 3, 5, 7, 5, 3, 1])]),
}


def frame(folder, i):
    if folder == "ext":
        p = os.path.join(EXT, "kiosk_ext_%02d.jpg" % i)
    elif folder == "dome":                   # a push-in on the empty dome, same angle as back_wait (no flip)
        im = cv2.imread(os.path.join(LIB, "back_wait_empty", "%02d.png" % i))[330:870, 0:304]
        im = cv2.resize(im, (180, 320), interpolation=cv2.INTER_CUBIC)
        cv2.putText(im, "dome push-in", (4, 314), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
        return im
    else:
        p = os.path.join(LIB, folder, "%02d.png" % i)
    im = cv2.resize(cv2.imread(p), (180, 320), interpolation=cv2.INTER_AREA)
    cv2.putText(im, "%s %s" % (folder, i), (4, 314), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
    return im


if __name__ == "__main__":
    for name, (what, pieces) in GAGS.items():
        tiles = [frame(f, i) for f, idx in pieces for i in idx]
        strip = np.hstack(tiles)
        head = np.full((40, strip.shape[1], 3), 245, np.uint8)
        cv2.putText(head, name + ": " + what[:110], (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (30, 30, 30), 1, cv2.LINE_AA)
        cv2.imwrite(os.path.join(OUT, name + ".png"), np.vstack([head, strip]))
        print(name, len(tiles), "tiles")
