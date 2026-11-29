"""Annotate a Fusion manual render in the Voron assembly-manual style.

    venv/Scripts/python.exe tools/manual_annotate.py <manual_views.json> <view name> <raw.png> <out.png>

Labels come from the view's "labels" list, in pixels of the rendered image. A label that comes
closer than MARGIN px to the drawing is an error: the script names it and the clear room around it.

A "path" label draws a cable over the drawing, through points given in mm in design axes
("points_mm"). It needs the camera the render wrote beside the raw picture (<raw.png>.json).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG = (247, 248, 250)        # page background (#F7F8FA)
PILL = (119, 165, 215)      # hardware callout blue (#77A5D7)
HL = (160, 190, 230)        # hardware fill, softened from Fusion's selection blue
RED = (239, 65, 53)         # note heading (#EF4135)
GREY = (156, 149, 158)      # note body (#9C959E)
COLOURS = {'red': RED, 'blue': (45, 110, 200), 'grey': GREY}
PATH_WIDTH = 9              # px, a cable drawn over the picture
FONT = Path(__file__).parent / 'fonts' / 'Nunito[wght].ttf'
PILL_SIZE = 34              # px at 1920 wide
NOTE_SIZE = 30
MARGIN = 40                 # px of clear paper between any label and the drawing
GHOST = 735                 # r+g+b from here up is paper: Fusion leaves a faint grey mirror image
                            # of the model under it (measured 750-764 of 765)


def font(size):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_name('Regular')
    return f


def recolour(img):
    """White paper -> off-white, Fusion selection blue -> soft blue; black lines stay."""
    px = img.load()
    ink = Image.new('1', img.size)
    ipx = ink.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r + g + b < 690:
                ipx[x, y] = 1
            if b > r + 60 and b > 150:
                k = min(1.0, (r + g + b) / 3 / 175)
                px[x, y] = tuple(int(HL[i] * k) for i in range(3))
            elif r + g + b >= GHOST:
                px[x, y] = BG
            else:
                px[x, y] = (r * BG[0] // 255, g * BG[1] // 255, b * BG[2] // 255)
    return ink


def pill_box(d, label):
    f = font(PILL_SIZE)
    tw = d.textlength(label['text'], font=f)
    ph = int(PILL_SIZE * 1.75)
    pw = int(tw + ph * 1.1)
    cx, cy = label['at']
    return (cx - pw // 2, cy - ph // 2, cx + pw // 2, cy + ph // 2), f


def note_box(d, label):
    f = font(NOTE_SIZE)
    x, y = label['at']
    step = int(NOTE_SIZE * 1.5)
    rows = [label['title']] + label.get('lines', [])
    w = max(d.textlength(t, font=f) for t in rows)
    return (x, y, int(x + w), y + step * len(rows)), f


def to_px(cam, p):
    """A point in mm (design axes) to pixels of the picture, with the camera of the render."""
    d = [p[i] - cam['target_mm'][i] for i in range(3)]
    w, h = cam['size']
    s = cam['px_per_mm']
    return (w / 2 + sum(d[i] * cam['right'][i] for i in range(3)) * s,
            h / 2 - sum(d[i] * cam['up'][i] for i in range(3)) * s)


def smooth(pts, steps=24):
    """A Catmull-Rom curve through the points, so a cable bends instead of kinking."""
    if len(pts) < 3:
        return pts
    q = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = q[i - 1], q[i], q[i + 1], q[i + 2]
        for k in range(steps):
            t = k / steps
            out.append(tuple(0.5 * (2 * p1[a] + (p2[a] - p0[a]) * t
                                    + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t * t
                                    + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * t ** 3)
                             for a in range(2)))
    return out + [pts[-1]]


def draw_path(d, cam, label):
    """A solid cable; "dashed": true for the stretch that runs hidden inside a part."""
    colour = COLOURS[label.get('colour', 'red')]
    pts = smooth([to_px(cam, p) for p in label['points_mm']])
    r = PATH_WIDTH / 2
    run = 0.0
    for a, b in zip(pts, pts[1:]):
        length = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        for k in range(int(length) + 1):            # a dot every pixel draws a smooth line
            t = k / max(length, 1)
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            if not label.get('dashed') or (run + k) % (PATH_WIDTH * 3.5) < PATH_WIDTH * 1.5:
                d.ellipse((x - r, y - r, x + r, y + r), fill=colour)
        run += length


def clear_room(ink, box):
    """Smallest distance (px, capped at MARGIN) from the box to any ink."""
    x0, y0, x1, y1 = box
    for m in range(MARGIN + 1):
        region = ink.crop((max(0, x0 - m), max(0, y0 - m), x1 + m, y1 + m))
        if region.getbbox():
            return m
    return MARGIN + 1


def main(views_path, name, raw, out):
    spec = json.loads(Path(views_path).read_text(encoding='utf-8'))
    view = next(v for v in spec['views'] if v['name'] == name)
    img = Image.open(raw).convert('RGB')
    if view.get('style') == 'shaded':   # an overview keeps the model's colours; only labels are added
        ink = img.convert('L').point(lambda v: 255 if v < 250 else 0).convert('1')
    else:
        ink = recolour(img)
    if not ink.getbbox():
        sys.exit(f'{raw} is blank: the render showed nothing (check "show" and the camera)')
    d = ImageDraw.Draw(img)

    problems = []
    cam_file = Path(str(raw) + '.json')
    cam = json.loads(cam_file.read_text(encoding='utf-8')) if cam_file.exists() else None
    for label in view.get('labels', []):
        if label['type'] == 'path':
            if cam is None:
                sys.exit(f'{cam_file} is missing: render the view again, a path needs its camera')
            draw_path(d, cam, label)
            continue
        box, f = (pill_box if label['type'] == 'pill' else note_box)(d, label)
        room = clear_room(ink, box)
        text = label.get('text') or label.get('title')
        if box[0] < 0 or box[1] < 0 or box[2] > img.width or box[3] > img.height:
            problems.append(f'"{text}" at {label["at"]}: runs off the picture (box {list(box)})')
        elif room <= MARGIN:
            problems.append(f'"{text}" at {label["at"]}: only {room}px from the drawing (need {MARGIN})')
        if label['type'] == 'pill':
            d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=PILL)
            cx, cy = label['at']
            d.text((cx, cy), label['text'], font=f, fill='white', anchor='mm')
        else:
            x, y = label['at']
            step = int(NOTE_SIZE * 1.5)
            d.text((x, y), label['title'], font=f, fill=COLOURS[label.get('colour', 'red')])
            for i, line in enumerate(label.get('lines', [])):
                d.text((x, y + step * (i + 1)), line, font=f, fill=GREY)

    img.save(out)
    print('saved', out)
    if problems:
        print('LABELS MISPLACED:\n  ' + '\n  '.join(problems))
        sys.exit(1)


if __name__ == '__main__':
    main(*sys.argv[1:5])
