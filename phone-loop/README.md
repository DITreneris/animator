# phone loop (working title)

16 generated frames `phone_01..16` (1080x1920): a grumpy porcelain head whose open brain holds a cosy parlour
(a man in an armchair reading the paper, lamp, fire, a small door in the brain wall), a candlestick telephone on a
mahogany table, its horn mouthpiece pointed at the head, a little gentleman on red steps shouting into the horn,
a red braided cord up to the brain's door with a glass capsule halfway (a man with a briefcase riding inside).

## Measurements (2 Dec)

- **One master picture with local edits, not 16 renders.** The wall and the base change by 0.0 against the median
  picture; brightness is 53.5-53.6 on every frame. Nothing boils.
- Join 16→1: 0.02 (16 is 1 to within noise). Steps 0.11-0.46: small, so the frames are tweens.
- **Everything that moves goes out and back** (palindromes inside the cycle):
  - the gentleman on the steps leans into the horn and back, frames 2-9 (k matches 11-k), change up to 13.4;
  - the handset twitches on alternate frames 2-8 (9.4 / 1.1 / 9.4): a ring;
  - the capsule rider is redrawn 5-16 and back (6.5→11.5→6.5). At the peak (frames 7-12) his nose grows into a
    long red beak and the wheels under him turn into a brass collar: a morph artefact, unusable;
  - the reader turns his head slightly, 8-15 and back; the face's eyes shift by a few pixels.
- **The capsule never travels.** It sits at the same place on the cord in all 16. The door in the brain never opens.

## Build

The still-plate case: frame 1 is the plate, and it does not boil, so no median is needed. The moving parts are
cut once from frame 1 (the gentleman's two poses from 1 and 5, the handset, the capsule and rider, the reader)
and moved on the clock. The tweened frames are not played: they undo themselves and the capsule rider morphs.

## Open decisions (for the grill)

1. The story the machine tells: who calls, what the capsule carries, does the brain answer.
2. The reset: the loop should end on frame 0 with something new, not rewind.
3. The capsule: up the cord into the door, and what the door does.
4. Title and the maker's plate (series wording from the earlier loops).
