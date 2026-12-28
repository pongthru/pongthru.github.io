"""Puts pictures of the apps into assets/shots/. Run: python3 shots.py <folder>, then python3 build.py

The folder is what site-shots.ts and site-shots-phone.ts wrote in pongthru's own repository. Needs ffmpeg and cwebp."""
import json
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).parent / 'assets/shots'
FROM = Path(sys.argv[1])
MAC, PHONE = (720, 1200, 1800), (360, 640)
SHOTS = {'mac-whatsapp': MAC, 'mac-slack': MAC, 'mac-telegram': MAC, 'phone-list': PHONE, 'phone-maya': PHONE, 'phone-launch': PHONE}
OUT.mkdir(exist_ok=True)
for old in OUT.iterdir():
    old.unlink()
about = {}
for name, widths in SHOTS.items():
    looks = {'': FROM / f'{name}-light.png', '-dark': FROM / f'{name}-dark.png'}
    if not looks['-dark'].exists():
        looks = {'': FROM / f'{name}.png'}
    for look, source in looks.items():
        for width in widths:
            png = OUT / f'{name}{look}-{width}.png'
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', source, '-map_metadata', '-1', '-vf', f'scale={width}:-2:flags=lanczos', png], check=True)
            subprocess.run(['cwebp', '-quiet', '-metadata', 'none', '-q', '84', png, '-o', png.with_suffix('.webp')], check=True)
            if look or width != max(widths):
                png.unlink()
    height = int(subprocess.run(['sips', '-g', 'pixelHeight', OUT / f'{name}-{max(widths)}.png'], capture_output=True, text=True, check=True).stdout.split()[-1])
    about[name] = {'widths': widths, 'height': height, 'dark': '-dark' in looks}
(OUT / 'shots.json').write_text(json.dumps(about, indent='\t') + '\n')
