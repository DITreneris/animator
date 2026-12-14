"""My AI Made Me Rich v5, stage 7: Tomas's recordings -> separate takes, each measured and run through speech recognition.
  python3 vo/takes.py            reads vo/raw/rec*.wav, writes vo/takes/<rec>_t<n>.wav and prints a table
A take = a run of voice (20 ms frames above the noise floor + 12 dB) with gaps under 0.35 s bridged, longer than 0.12 s.
ASR: sherpa-onnx + Whisper base.en in $ASR_DIR (default ~/asr/sherpa-onnx-whisper-base.en)."""
import os, sys, glob, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000


def load(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return a, w.getframerate()


def save(p, a, sr):
    with wave.open(p, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def segments(a, sr, gap=.35, minlen=.12):
    n = int(sr * .02); fr = a[:len(a) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    floor = np.percentile(db, 10); on = db > floor + 12
    segs = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            segs.append([i, j]); i = j
        else: i += 1
    merged = []
    for s in segs:
        if merged and (s[0] - merged[-1][1]) * .02 < gap: merged[-1][1] = s[1]
        else: merged.append(s)
    out = [(s * .02, e * .02) for s, e in merged if (e - s) * .02 >= minlen]
    return out, floor, db


def recogniser():
    import sherpa_onnx
    d = os.environ.get('ASR_DIR', os.path.expanduser('~/asr/sherpa-onnx-whisper-base.en'))
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=os.path.join(d, 'base.en-encoder.onnx'), decoder=os.path.join(d, 'base.en-decoder.onnx'),
                                                      tokens=os.path.join(d, 'base.en-tokens.txt'), language='en', task='transcribe')


def asr(rec, a, sr):
    s = rec.create_stream(); pad = np.zeros(int(sr * .3), np.float32)
    s.accept_waveform(sr, np.concatenate([pad, a, pad])); rec.decode_stream(s); return s.result.text.strip()


if __name__ == '__main__':
    rec = recogniser(); os.makedirs(os.path.join(HERE, 'takes'), exist_ok=True)
    for p in sorted(glob.glob(os.path.join(HERE, 'raw', 'rec*.wav'))):
        a, sr = load(p); name = os.path.basename(p)[:-4]
        segs, floor, db = segments(a, sr)
        print('%s  %.1f s  noise floor %.0f dBFS  peak %.1f dBFS  whole: "%s"' % (name, len(a) / sr, floor, 20 * np.log10(np.abs(a).max() + 1e-9), asr(rec, a, sr)))
        for k, (s, e) in enumerate(segs, 1):
            seg = a[max(0, int((s - .05) * sr)):int((e + .08) * sr)]
            save(os.path.join(HERE, 'takes', '%s_t%d.wav' % (name, k)), seg, sr)
            pk = 20 * np.log10(np.abs(seg).max() + 1e-9)
            print('   t%d  %5.2f-%5.2f s  %.2f s  peak %5.1f dBFS  "%s"' % (k, s, e, e - s, pk, asr(rec, seg, sr)))
