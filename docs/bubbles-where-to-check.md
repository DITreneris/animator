# Where to check a speech bubble (27 Nov 2026)

This page is a map for UptimeZ. [`rules-bubbles.md`](rules-bubbles.md) wins when they disagree. Open this page to find the file or the outside source, then go there. It adds no tail length, no skin, and no module.

The picture of the place table is [`uptimez/the-blueprint/rough_work/canon/bp_canon_sheet_v1.png`](../uptimez/the-blueprint/rough_work/canon/bp_canon_sheet_v1.png). The full frames and the joint crops are in that folder. The side tip is on cheek skin and the earring hangs below the tail. `bp_canon_side_fail.png` and `bp_canon_card_fail.png` are the earlier check: the tip in the gold, and the card on the Client's hair. `speech.py` was not changed. `bp_canon_check.py` refuses a tail or a box on the earring, a size that does not fit at 26, and a card that is not wall.

## In the repo

| Question | Open |
|---|---|
| Which place (`side`, `reframe`, `overhead`, `above`, `below`, `strap`, `card`, `shout`, `pitch`) | [`rules-bubbles.md`](rules-bubbles.md), the place table. Reply with the row before drawing. A place that is not in the table stops the work |
| The pixels (tail 10–20, safe rects, rail, type 26, `MAX_W` 220) | `uptimez/src/speech_gate.py`. A 1920×1080 review is device pixels. Divide by 2 |
| Draw a new episode | `speech.draw` in `uptimez/src/speech.py` |
| Did the drawing pass | `speech_gate.check` on the pixels. Coordinates the drawer just returned do not count |
| A film already shipped | `bc_sb.bubble`, `kit.bubble`, `fs_animatic.speech`, `xmas_bubbles`. Leave them on that drawer |
| Which canon is current | The sheet [`bp_canon_sheet_v1.png`](../uptimez/the-blueprint/rough_work/canon/bp_canon_sheet_v1.png), and [`uptimez/CANON.md`](../uptimez/CANON.md), section Bubbles. The rules page wins |
| What a review may not change by itself | The last section of [`rules-bubbles.md`](rules-bubbles.md). On 27 Nov that list was Nunito or Inter, a new corner radius or paper fill or stroke, a tail outside 10–20, a box on the hair, a new module |
| A hand on the same still | [`rules-hands-and-phones.md`](rules-hands-and-phones.md). A bubble fix does not move a hand |
| An old fault | [`lessons.md`](lessons.md) only after the rules page. A tail shape is not grepped out of the lessons. A lesson becomes a rule here only after `speech_gate.selftest` fails on that fault |

## Outside, checked 27 Nov 2026

The search was 2D animation speech bubbles, Python, GitHub, best practices. High-star repositories find balloons that are already drawn. The drawing code is small.

### The outline

| Source | What it shows | What this series does |
|---|---|---|
| [3b1b/manim `manimlib/mobject/svg/drawings.py`](https://github.com/3b1b/manim/blob/master/manimlib/mobject/svg/drawings.py) `SpeechBubble` | A rounded rectangle boolean-unioned with a triangle, then 20 extra curves. The stem is half the box height. The base sits at 20–30% of the bottom edge. `pin_to` flips to the speaker's side | A separate triangle, `[(edge, tip−11), tip, (edge, tip+11)]`, 10–20 user pixels, aimed at 15. The union is the other serious geometry. Lesson 203: a new module that passed its own check looked worse |
| `ThoughtBubble` in the same file | A cloud of circles, then three shrinking circles at radii 0.1, 0.15, 0.2 | Speech, overhead, and a named card. There is no thought cloud |
| [Manim Community issue 628](https://github.com/ManimCommunity/manim/issues/628) (2020) | `SpeechBubble` left the community core because it needed an SVG that was not shipped | The live 3b1b class is geometry. An SVG balloon is the old class in the same file |
| [leejjoon/mpl-speech-bubble](https://github.com/leejjoon/mpl-speech-bubble), [writeup 30 Nov 2023](https://leejjoon.github.io/jjl-mpl-blog/posts/mpl-20231130-intro_speech_bubble/) | `skia-pathops` merges the box and the wedge. Two patches leave a seam. A proof of concept, Matplotlib only | Read it for the seam. [Matplotlib #24564](https://github.com/matplotlib/matplotlib/issues/24564) closed on 25 Feb 2026 and left the shape to third-party code |
| [MerZlin `pet/speech_bubble.py`](https://github.com/MerZlin/dsh-pet-indesktop/blob/main/pet/speech_bubble.py) | Qt `united().simplified()`. The path is cached when the window only moves. The tip is clamped in from the corners | The same union. The cache is for a live window |

### The words

| Source | What it shows |
|---|---|
| [miya805843/ComfyUI-Speech-Bubble](https://github.com/miya805843/ComfyUI-Speech-Bubble), created 23 Oct 2026 | Pillow on a finished image. Ellipse, rounded rectangle, thought, shout. Drawn at 2× and scaled down with Lanczos |
| [ahmet360/manga-studio](https://github.com/ahmet360/manga-studio) | A script line `speaker \| text \| position \| type`. The image model is told not to paint the words |
| [andfrom/diletteri](https://github.com/andfrom/diletteri) | SVG letters flowed inside an oval, a cloud, or a rectangle |
| `speech.draw` | The words are already Cairo on the frame. Lilita One; a new film calls `speech.series_look()` first: size 30, widest row 300 |

### Where the box sits

These pages say what [`rules-bubbles.md`](rules-bubbles.md) already requires. Open one when a review asks for a long tail or a box on the head.

- [Jim Shooter, lettering memo](https://storytelling.jimshooter.com/lettering/). A short straight pointer from the middle of the balloon to the mouth. Balloons stay off heads. A balloon resting on a head is the fault that makes you redraw.
- [Balloon Tales, tails and joins](https://balloontales.com/creating-tails-and-joins/) (John Roshell). The tail sits on the curve from the balloon's center to the mouth. The balloon stays out of the look between two faces.
- [Evan Waterman, general tips](https://evanjwaterman.com/guide/lettering/general-tips/). A working tail is about half the gap to the mouth. A very long tail is distance or a shout, used rarely. Tails do not cross. Tail width stays the same through the book. Wider means louder.
- [Classical Comics, 4 Jun 2024](https://www.classicalcomics.com/blogs/news/let-s-talk-lettering). Leave the wall in the sketch. Tails keep one length. Balloons cover empty background.

### A pop

[PITO, speech bubbles](https://docs.pitomd.com/pfx/guides/bubbles/). The pop is 0.3 s, the overshoot is 1.08, the next line waits 0.5 s, the tip defaults to `[0.5, 0.72]` of the head box, and the shadow stays off the face. This series holds the box still. The bubble is on from the first syllable and gone one drawing after the last word. Only the tail follows the mouth.

### The wrong pile

| Repo | Why it turns up | What it is |
|---|---|---|
| [ogkalu2/comic-translate](https://github.com/ogkalu2/comic-translate) (~3015 stars) | "best speech bubble python" | Finds balloons (RT-DETR-v2, trained on 11k comic images), reads them, inpaints, writes a translation into the existing box |
| [alicewish/MomoTranslator](https://github.com/alicewish/MomoTranslator) (~233) | the same search | An OpenCV finder |
| [TareHimself/comic-localizer](https://github.com/TareHimself/comic-localizer) (~107) | the same search | YOLO, then inpaint |
| [tapesymbolstate/comicode](https://github.com/tapesymbolstate/comicode) | five bubble types and a Manim-like API | The README calls the project a failed experiment |
| [Yash-Kavaiya/manim-video-generator-actor](https://github.com/Yash-Kavaiya/manim-video-generator-actor) | `SpeechBubble.grow_animation` | A wrapper. The geometry is in 3b1b/manim |
| [drknowhow/kinescript](https://github.com/drknowhow/kinescript), [pymotion-studio](https://pypi.org/project/pymotion-studio/) | a preset named `bubbles` | Soap particles. Each particle comes from its index and a seed |

A search for `speech bubble python github` returns the finders. A search for `manim SpeechBubble drawings.py` or `mpl-speech-bubble skia-pathops` returns the drawing.

## Before drawing

1. Name the place from [`rules-bubbles.md`](rules-bubbles.md) and reply with the row.
2. Measure the wall beside the mouth, in user pixels, against the other heads as they were drawn.
3. Measure the mouth under the hair crown. More than 20 px and `above` is not available on that camera. On Blueprint PUSH, Sofía's mouth is 53 px under the crown.
4. If that wall cannot hold the line in at most three rows at the film's size (30 and `MAX_W` 300 with `series_look()`), the place is `reframe`. A painted size under it is that squeeze.
5. One still, full size, and a crop of the joint between the box and the tail, before any render. In that crop the tip is on skin.
6. `speech_gate.check` on the pixels. A clear gate is not a pass while the tip sits on a prop on the cheek, a named card sits on hair outside the face circle, or the painted size is under 26.

A web result that asks for a new module, a tail outside 10–20, or a box on the hair goes back to the last section of [`rules-bubbles.md`](rules-bubbles.md). Tomas picks.
