# Ruby presents Dr. Otto (reusable, two figures)
From Tomas's Gemini picture (`ruby-tv/01-otto/film/ad/hero.png`), used in *Ruby TV 1* at 0:04. Each on clear ground, 1080x1920, both at their places in that picture: lay Otto first, then Ruby.

| File | What |
|---|---|
| `ruby_palm.png` | Ruby with the microphone, her other palm showing someone to her right |
| `ruby_palm_no_mouth.png` | the same without a mouth, for drawn lips (`ad_shots.two`: centre (283, 974), turned 4.5 degrees, scale .93) |
| `otto_arms_crossed.png` | Otto, mask down, arms crossed, the grin |

- Eyes: Ruby (213, 846), (376, 858); Otto (726, 727), (914, 727).
- **Frame edges cut them:** Ruby's hair on the left, Otto's shoulder and ear on the right, both at the bottom. Keep those on the frame's edge.
- What she hid of him is drawn: his outer sleeve, his ear, the coat behind her hand. His other hand is tucked under the arm and his pocket is gone.
- Another guest can stand in Otto's place: compare heads, not heights (`../ruby-mic/README.md`).
- `make_layers.py` writes the files again from `ad_shots.py`.
