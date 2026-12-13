"""Saved to Cloud: draw every frame at 540 (no file) and run the hand and arm gates on all of them.
Usage: python3 stc_gates.py"""
import collections
import cairo
import kit
import hands_lr
import stc_loop as L


def main():
    for f in range(L.N):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
        L.frame(kit.Ctx(cairo.Context(s), (f // 4) % 3), f)
    hf, af = hands_lr.check(), hands_lr.check_arms()
    bar = lambda i: max(j for j, s in enumerate(L.ST) if s <= i - 1) + 1
    print("hand faults by bar:", dict(collections.Counter(bar(x[0]) for x in hf)), hf[:3])
    print("arm faults by bar:", dict(collections.Counter(bar(x[0]) for x in af)), [a[1][:70] for a in af[:3]])
    return len(hf) + len(af)


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
