"""Exact sound times for the lips. Kokoro decides a length for every phoneme before it speaks; this reads those lengths out (an extra output on its own graph), speaks each line again and finds our cut take inside it.
python3 times.py -> voices/times.json: {line: [[phoneme, start s, end s], ...]} in the take's own time."""
import os, json, numpy as np, soundfile as sf, onnx, onnxruntime as rt, scipy.signal as sg
from kokoro_onnx import Kokoro
HERE = os.path.dirname(os.path.abspath(__file__)); V = HERE + '/voices/'; M = os.environ.get("KOKORO_DIR", "/home/claude/models").rstrip("/") + "/"
if __name__ == '__main__':
    m = onnx.load(M + 'kokoro-v1.0.onnx'); cs = [n for n in m.graph.node if n.name == '/encoder/CumSum'][0].input[0]; m.graph.output.append(onnx.helper.make_tensor_value_info(cs, onnx.TensorProto.INT64, None))
    try: S = rt.InferenceSession(m.SerializeToString(), providers=['CPUExecutionProvider'])
    except Exception: m.graph.output[-1].type.tensor_type.elem_type = onnx.TensorProto.FLOAT; S = rt.InferenceSession(m.SerializeToString(), providers=['CPUExecutionProvider'])
    K = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); T = json.load(open(V + 'takes.json')); out = {}
    for k, q in T.items():
        ph = K.tokenizer.phonemize(q['text'], 'en-gb' if q['voice'][0] == 'b' else 'en-us'); tk = K.tokenizer.tokenize(ph); inv = {v: c for c, v in K.tokenizer.vocab.items()}; st = K.get_voice_style(q['voice'])[len(tk)]
        a, d = S.run(None, dict(tokens=[[0, *tk, 0]], style=np.asarray(st, np.float32).reshape(1, -1), speed=np.array([q['speed']], np.float32))); a = a.reshape(-1); d = np.asarray(d).reshape(-1).astype(float); w, sr = sf.read(V + k + '.wav')
        u = len(a) / d.sum() / sr; F = lambda x: np.log(1e-3 + np.abs(sg.stft(x, sr, nperseg=600, noverlap=480)[2])[2:200:3]); A, W = F(a), F(w); W = W - W.mean(1, keepdims=True); r = [np.corrcoef((A[:, i:i + W.shape[1]] - A[:, i:i + W.shape[1]].mean(1, keepdims=True)).ravel(), W.ravel())[0, 1] for i in range(max(1, A.shape[1] - W.shape[1] + 1))]; r = np.array(r); o = int(r.argmax()) * 120; b = np.concatenate([[0], np.cumsum(d)]) * u - o / sr
        out[k] = [[inv[t], round(float(b[i + 1]), 3), round(float(b[i + 2]), 3)] for i, t in enumerate(tk)]; print(k, ph, 'unit %.4f match %.3f' % (u, r.max()), ' '.join('%s%.2f' % (c, x) for c, x, _ in out[k]))
    json.dump(out, open(V + 'times.json', 'w'), ensure_ascii=False)
