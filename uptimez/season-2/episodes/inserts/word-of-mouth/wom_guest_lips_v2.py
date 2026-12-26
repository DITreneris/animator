"""Mouth shapes and word starts of the opening's acted lines.   python3 wom_guest_lips_v2.py -> voices_guest_v2/lips.json"""
import os, sys, json, shutil
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_guest_v2"); os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [H, os.path.join(H, "..", "..", "02-risen")]
import e02_lips as LP, wom_guest_voices_v2 as G
LP.HERE = "/tmp/guestlips2"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
for n, _, P in G.L:
    t = " ".join(p[0] for p in P).replace("Be... my", "Be my").replace("@ˈO, bˈY!", "Oh, boy!").replace("@ˌI æm nˈɑt pˈAɪŋ!", "I am not paying!").replace("@ˌI fˈWnd ɐ ɡˈɛst.", "I found a guest.").replace("@twˈɛlv ɡɹˈand, ɹˈuːbi.", "Twelve grand, Ruby.").replace("@mˈɪstəɹ vˈAl, ˌI ɔlɹˈɛdi pˈAd dˈɑn!", "Mister Vale, I already paid Don!").replace("@dˈɒn, kˈʌm ɒn mI pˈɒdkɑːst.", "Don, come on my podcast.").replace("@həlˈQ. ðɪs ɪz mˈɪstə vˈAl. wˈɜːd əv mˈWθ.", "Hello. This is Mister Vale. Word of Mouth.").replace("@tədˈAz ɡˈɛst, dˈɒn, fɹɒm ˈʌptImz.", "Today's guest, Don, from Uptimes."); LP.SAID[n] = [t]; q = LP.Line(n, 0.); w = [sum(x for _, x in LP.phones(p)) for p in t.split()]; a, b = q.seq[0][0], q.seq[-1][1]; out[n] = {"lips": [[round(x, 3), round(y, 3), c] for x, y, c in q.seq], "words": [round(a + (b - a) * sum(w[:i]) / sum(w), 3) for i in range(len(w))]}; print(n, "".join(c for _, _, c in q.seq), out[n]["words"])
json.dump(out, open(os.path.join(D, "lips.json"), "w"))
