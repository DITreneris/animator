"""MMR v6 / Hoodyz (21 Dec): Hoody's Gemini hand library v1, sliced into one PNG per pose + index.json + contact sheet.
D = painted on his rig (sheet_hoody.py D work frame: arms in rig coordinates, paste-ready after a cut).
G1, G2 = Tomas's free gesture sheets (arms NOT in rig coordinates: reference for prompts and new rig poses)."""
import json, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
SHEETS = {
 'D': ('hoody_sheet_D_gemini.jpg', True, ['rest', 'clasped', 'pocket', 'fist_hip', 'fists_hips', 'point_side', 'point_down',
       'palm_up_begging', 'palm_chest', 'wave', 'high_five', 'thumbs_up', 'cup_waist', 'cup_two_hands', 'cup_upside_down_over_palm', 'table_flat']),
 'P': ('hoody_sheet_P_canon.jpg', True, ['cup_held_hip', 'cup_two_hands', 'cup_upside_down_over_palm', 'coin_pinch', 'coin_on_palm',
       'coins_into_cupped_hands', 'bill_by_corner', 'bill_stretched', 'cash_stack_on_palm', 'bills_fanned', 'pig_hug', 'pig_shaken_upside_down',
       'phone_one_hand', 'laptop_tucked', 'lever_knob', 'pig_held_out']),
 'G1': ('hoody_sheet_G1_gestures.jpg', False, ['think_chin', 'shrug_wide', 'present_side', 'one_finger_up', 'arms_crossed', 'scratch_head',
       'hands_clasped_chest', 'two_thumbs_up', 'finger_up_high', 'point_side_index', 'stop_two_palms', 'pray', 'phone_two_hands',
       'laptop_table', 'chin_in_hands_table', 'arms_up_cheer']),
 'G2': ('hoody_sheet_G2_gestures.jpg', False, ['shrug_smirk', 'think_eyes_up', 'arms_crossed', 'one_finger_up', 'hello_both_hands',
       'peace_wink', 'two_thumbs_up', 'hands_on_hips', 'phone_two_hands', 'book_open', 'drink_cup', 'clap_happy', 'hands_behind_back',
       'hand_on_heart', 'salute', 'seated_hands_on_knees']),
}
os.makedirs(os.path.join(HERE, 'poses'), exist_ok=True)
index, tiles = [], []
for sid, (fn, rig, names) in SHEETS.items():
    im = Image.open(os.path.join(HERE, fn)).convert('RGB'); C = im.width // 4
    for i, n in enumerate(names):
        x, y = (i % 4) * C, (i // 4) * C
        cell = im.crop((x + 6, y + 6, x + C - 6, y + C - 6))
        out = 'poses/%s_%02d_%s.png' % (sid, i + 1, n); cell.save(os.path.join(HERE, out))
        index.append(dict(id='%s.%d' % (sid, i + 1), name=n, file=out, sheet=fn, cell=i + 1, on_rig=rig)); tiles.append((sid, i + 1, n, cell))
json.dump(index, open(os.path.join(HERE, 'index.json'), 'w'), indent=1)
T = 240; cols = 8; rows = (len(tiles) + cols - 1) // cols
cs = Image.new('RGB', (cols * T, rows * (T + 22)), (40, 40, 46)); d = ImageDraw.Draw(cs)
for k, (sid, i, n, cell) in enumerate(tiles):
    x, y = (k % cols) * T, (k // cols) * (T + 22)
    cs.paste(cell.resize((T - 4, T - 4)), (x + 2, y + 2)); d.text((x + 4, y + T), '%s.%d %s' % (sid, i, n), fill=(255, 220, 120))
cs.save(os.path.join(HERE, 'hoody_hands_library_v1_contact.png')); print(len(index), 'poses')
