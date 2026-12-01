#!/usr/bin/env python3
"""Build a looping GIF from separated source marks on white paper."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw


def overlaps(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def render(recipe_path, output):
    recipe_path = Path(recipe_path).resolve()
    data = json.loads(recipe_path.read_text())
    source = (recipe_path.parent / data['source']).resolve()
    original = Image.open(source).convert('RGBA')
    image = Image.new('RGBA', original.size, 'white')
    image.alpha_composite(original)
    image = image.convert('RGB')
    width, height = image.size
    size = tuple(data.get('size', image.size))
    fps = data.get('fps', 20)
    duration = data['duration']
    reset = data.get('reset_at', duration)
    if fps <= 0 or 100 % fps or duration <= 0 or not 0 < reset <= duration:
        raise ValueError('Use a positive fps dividing 100 and 0 < reset_at <= duration')
    if len(size) != 2 or min(size) <= 0 or abs(size[0]/size[1] - width/height) > .01:
        raise ValueError('Output size must preserve source aspect ratio')
    count = round(duration * fps)
    if abs(count/fps-duration) > 1e-6:
        raise ValueError('Duration must contain a whole number of frames')
    events = data.get('events', [])
    removals = data.get('remove', [])
    protected = data.get('protected', [])
    for box in [e['box'] for e in events] + removals + protected:
        if len(box) != 4 or not all(isinstance(v, int) for v in box):
            raise ValueError('Boxes must contain four integer source coordinates')
        x0, y0, x1, y1 = box
        if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
            raise ValueError(f'Box outside source: {box}')
    for box in [e['box'] for e in events] + removals:
        if any(overlaps(box, fixed) for fixed in protected):
            raise ValueError(f'Animated/removal box touches a protected region: {box}')
    for event in events:
        if event.get('mode', 'left-to-right') not in ('left-to-right', 'right-to-left', 'appear'):
            raise ValueError('Unsupported reveal mode')
        start, length = event['start'], event.get('draw_seconds', 0)
        if start < 0 or length < 0 or start + length > reset:
            raise ValueError('Event must finish before reset')
    base = image.copy()
    draw = ImageDraw.Draw(base)
    for x0, y0, x1, y1 in [e['box'] for e in events] + removals:
        draw.rectangle((x0, y0, x1-1, y1-1), fill='white')
    palette = image.resize(size).quantize(colors=128)
    frames = []
    for index in range(count):
        t = index/fps
        frame = base.copy()
        if t < reset:
            for event in events:
                if t < event['start']:
                    continue
                x0, y0, x1, y1 = event['box']
                mode = event.get('mode', 'left-to-right')
                length = event.get('draw_seconds', 0)
                progress = 1 if length == 0 or mode == 'appear' else min(1, (t-event['start'])/length)
                span = round((x1-x0)*progress)
                if mode == 'right-to-left':
                    x0 = x1-span
                else:
                    x1 = x0+span
                if x1 > x0:
                    frame.paste(image.crop((x0, y0, x1, y1)), (x0, y0))
        frames.append(frame.resize(size, Image.Resampling.LANCZOS).quantize(palette=palette, dither=Image.Dither.NONE))
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(output, save_all=True, append_images=frames[1:], duration=1000//fps,
                   loop=0, disposal=2, optimize=False)
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('recipe', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    print(render(args.recipe, args.output))
