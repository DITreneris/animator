"""Dr. Otto: mouth shapes from the phonemes.   python3 wom_01_lips.py -> voices01/lips.json"""
import os, sys, json, shutil
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices01"); os.environ["KOKORO_DIR"] = "/tmp/kkm"; sys.path[:0] = [H, os.path.join(H, "..", "..", "02-risen")]
import e02_lips as LP
LP.HERE = "/tmp/ottolips"; shutil.rmtree(LP.HERE, ignore_errors=True); shutil.copytree(D, LP.HERE + "/voices"); out = {}
for n, t in dict(ruby_teeth=["Everyone's asking about my teeth."], ruby_new_idea=["New idea?"], vale_new_idea=["New idea?"], vale_obviously=["Obviously."], otto_an_ad=["An ad?", "How much?"], vale_empty_chair=["Less than an empty chair."], ruby_changed=["This man changed my life!"], client_need_that=["I need that."], client_fix_it=["Fix it by Friday."], client_or_i_sue=["Or I sue."], client_he_buys_ads=["Don.", "He buys ads."], client_sell_him=["Sell him."]).items():
    LP.SAID[n] = t; q = LP.Line(n, 0.); out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in q.seq]; print(n, "".join(c for _, _, c in q.seq))
json.dump(out, open(os.path.join(D, "lips.json"), "w"))
