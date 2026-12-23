"""The contract-signing piece for every season 2 client (Tomas 23 Dec: "renderink kaip gabala, paskui uzdek antspaudus
ir dedam i library prie kiekvienos serijos"). One clip per client: E04 7.1 (P10 handover, pushed) hard cut to 7.2
(P1 signing, sped 1.4 s -> 1.0 s), the contract carrying that client's guarantee seal (split/s2_guarantee_seal.py).
The end is open: the clip stops on the last signing frame, for whatever is glued after it (Ruby's show, Mr. Vale's
podcast...). mp4s stay out of git.

  python3 build_library_v1.py [client ...]     # default: all four
writes library/contract_sign_<client>_v1.mp4 and library/contract_sign_<client>_v1_last.png (the open end)."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
E04 = os.path.join(HERE, "..", "..", "..", "episodes", "04-first-contract")
sys.path.insert(0, E04)
import cv2
import takes
import e04_client_take_cut_v1 as C71          # 7.1: P10 0.3-2.5 s, push 1.32x
import e04_sign_insert_v1 as SI               # contract words, seal, palm nudge (as 5.1)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "split"))
import s2_guarantee_seal as G

SIGN_IN, SIGN_OUT, SIGN_SHOT = 1.45, 2.85, 1.0   # 7.2, as e04_client_sign_cut_v1
OUT = os.path.join(HERE, "library")


def piece(client):
    yield from C71.frames()
    for f in takes.frames("p1", SIGN_IN, SIGN_OUT, shot=SIGN_SHOT):
        yield SI.nudge(SI.overlay(f, x_mark=False, seal=client))


def build(client):
    os.makedirs(OUT, exist_ok=True)
    mp4 = os.path.join(OUT, f"contract_sign_{client}_v1.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{takes.W}x{takes.H}", "-r", str(takes.FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", mp4],
                         stdin=subprocess.PIPE)
    n = 0; last = None
    for f in piece(client):
        p.stdin.write(f.tobytes()); n += 1; last = f
    p.stdin.close(); p.wait()
    cv2.imwrite(os.path.join(OUT, f"contract_sign_{client}_v1_last.png"), last)
    return mp4, n


if __name__ == "__main__":
    for cl in sys.argv[1:] or G.CLIENTS:
        print(*build(cl))
