"""Exact sound times for the lips, as 01-otto/film/times.py; Father's blended voice too (matched by loudness, since his take is pitched). -> voices/times.json"""
import os, sys, json, numpy as np, soundfile as sf, onnx, onnxruntime as rt
from kokoro_onnx import Kokoro
R0 = __import__('os').path.abspath(__file__).split('season-2/')[0]; V = R0 + 'season-2/ruby-tv/04-door/voices/'; M = os.environ['KOKORO_DIR'] + '/'; os.chdir(R0 + 'src'); sys.path.insert(0, R0 + 'src'); import sound_on as so, dh_voices as dh
m = onnx.load(M + 'kokoro-v1.0.onnx'); cs = [n for n in m.graph.node if n.name == '/encoder/CumSum'][0].input[0]; m.graph.output.append(onnx.helper.make_tensor_value_info(cs, onnx.TensorProto.INT64, None))
try: S = rt.InferenceSession(m.SerializeToString(), providers=['CPUExecutionProvider'])
except Exception: m.graph.output[-1].type.tensor_type.elem_type = onnx.TensorProto.FLOAT; S = rt.InferenceSession(m.SerializeToString(), providers=['CPUExecutionProvider'])
K = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); z = dh.FATHER[dh.FATHER_VOICE]; dad = so.blend(*z[0]); out = {}
for k, q in json.load(open(V + 'takes.json')).items():
    v = dad if q['voice'] == 'dad' else K.get_voice_style(q['voice']); tk = K.tokenizer.tokenize(K.tokenizer.phonemize(q['text'], 'en-us')); inv = {b: a for a, b in K.tokenizer.vocab.items()}
    a, d = S.run(None, dict(tokens=[[0, *tk, 0]], style=np.asarray(v[len(tk)], np.float32).reshape(1, -1), speed=np.array([q['speed']], np.float32))); a = a.reshape(-1); d = np.asarray(d).reshape(-1).astype(float); w, sr = sf.read(V + k + '.wav'); u = len(a) / d.sum() / sr
    E = lambda x: np.log(3e-3 + np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')[::120])); A, W = E(a / np.abs(a).max()), E(w / np.abs(w).max()); n = len(W); A = np.pad(A, (0, max(0, n - len(A) + 1)), constant_values=A.min()); r = [np.corrcoef(A[i:i + n], W)[0, 1] for i in range(len(A) - n + 1)]; o = int(np.argmax(r)) * 120; b = np.concatenate([[0], np.cumsum(d)]) * u - o / sr
    out[k] = [[inv[t], round(float(b[i + 1]), 3), round(float(b[i + 2]), 3)] for i, t in enumerate(tk)]; print(k, 'match %.3f' % max(r), 'len %.2f' % (len(w) / sr), ' '.join('%s%.2f' % (c, x) for c, x, _ in out[k]))
json.dump(out, open(V + 'times.json', 'w'), ensure_ascii=False)
