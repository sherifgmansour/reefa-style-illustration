#!/usr/bin/env python3
"""Verify GIF timing and produce samples selected by time, not frame index."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw


def inspect(path, contact_sheet=None):
    image = Image.open(path)
    loop = image.info.get('loop')
    frames, ends, elapsed = [], [], 0
    for index in range(image.n_frames):
        image.seek(index)
        delay = image.info.get('duration', 0)
        if delay <= 0:
            raise ValueError(f'Frame {index} has no positive duration')
        elapsed += delay
        ends.append(elapsed)
        frames.append(image.convert('RGB').copy())
    if loop != 0:
        raise ValueError('Expected an infinite loop (loop=0)')
    if len(frames) < 2:
        raise ValueError('Output is not animated')
    if contact_sheet:
        thumb_w = 480
        thumb_h = round(image.height*thumb_w/image.width)
        sheet = Image.new('RGB', (thumb_w*3, (thumb_h+28)*2), 'white')
        draw = ImageDraw.Draw(sheet)
        for j in range(6):
            t = round(j*(elapsed-1)/5)
            index = next(i for i, end in enumerate(ends) if end > t)
            x, y = j%3*thumb_w, j//3*(thumb_h+28)
            sheet.paste(frames[index].resize((thumb_w, thumb_h)), (x, y))
            draw.text((x+8, y+thumb_h+6), f'{t/1000:.2f}s', fill='black')
        Path(contact_sheet).parent.mkdir(parents=True, exist_ok=True)
        sheet.save(contact_sheet)
    return {'path': str(path), 'size': list(image.size), 'frames': len(frames),
            'duration_ms': elapsed, 'loop': loop}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('gif', type=Path)
    parser.add_argument('--contact-sheet', type=Path)
    args = parser.parse_args()
    print(json.dumps(inspect(args.gif, args.contact_sheet), indent=2))
