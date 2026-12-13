"""Saved to Cloud board v5 (10 Dec): the approved opening (ACHOO to the camera, stc_open A) and the film after it.
The sneeze first, then what it did, then why: the press, the pages out of the window, the Cloud full, ah... -> the seam.
Usage: python3 stc_board5.py OUT_270.png OUT_540.png"""
import sys
import stc_board4 as B4
import stc_open as OP
import stc_loop as L

ST = L.ST


def op(f):
    return lambda k: OP.frame(k, f)


def bless(k):
    OP.frame(k, 22)
    L.say(k, "Bless you.", None, name="LAPTOP", key="b5bless")


B4.PANELS = [
    ("0:00", "ACHOO", "", op(0)),
    ("0:00.4", "the page on the lens", "", op(11)),
    ("0:01", "it stays on the glass", "LAPTOP: Bless you.", bless),
    ("0:02", "the gust reaches Pam", "PAM: Nice. Shared.", B4.push(74, 220, 450, 1.7)),
    ("0:04", "her hand: too late", "", B4.push(0, 40, 500, 1.5, src=B4.pam_late)),
    ("0:05", "the page lands on his desk", "", B4.frame(146)),
    ("0:06", "it is him", "", B4.frame(155)),
    ("0:07", "Don and the doodle", "DON: Nice. Shared.", B4.push(272, 14, 470, 1.2)),
    ("0:09", "the question", "DON: Everything backed up?", B4.frame(330)),
    ("0:11", "the finger over the button", "", B4.push(ST[6] + 18, 300, 560, 1.0)),
    ("0:12", "CLICK", "", B4.push(L.PRESS + 1, 300, 560, 1.0)),
    ("0:13", "Saved to cloud: the pages go", "LAPTOP: Saved to cloud.", B4.saved_out),
    ("0:14", "out of the window, to the Cloud", "", B4.out_window),
    ("0:15", "the Cloud is full", "LAPTOP: Storage: full.", B4.frame(ST[7] + 8)),
    ("0:17", "the warning", "RUSH: Don't sneeze.", B4.frame(ST[7] + 50)),
    ("0:18", "ah... ah...  -> 0:00", "", op(-8)),
]

if __name__ == "__main__":
    B4.sheet(sys.argv[1], 270, cols=4)
    B4.sheet(sys.argv[2], 540, cols=4)
