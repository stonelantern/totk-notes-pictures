"""Makes the file that the app fetches, voice-memory-pictures.zip, out of pictures/, and says what the app has to be told of it (the line
SET in app/voicepictures.py of https://github.com/stonelantern/totk-notes: its number, size and SHA-256).

  python make_set.py [NUMBER]

The same pictures give the same file, byte for byte, on any PC. A new set is a new number: a tag v<number> makes its release
(.github/workflows/release.yml)."""
import hashlib
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'voice-memory-pictures.zip'
IDS = [f'{who}-{n}' for who, count in (('zelda', 150), ('rauru', 35), ('kohga', 55)) for n in range(1, count + 1)]
TEXT = """The pictures of the 240 voice memories for TotK Notes, a fan-made map app for The Legend of Zelda: Tears of the Kingdom on PC
(https://github.com/stonelantern/totk-notes). The app fetches them by itself: there is nothing to do with this file.
The Legend of Zelda and Tears of the Kingdom are trademarks of Nintendo, and what the pictures show is Nintendo's.
"""


def main():
    folder = os.path.join(HERE, 'pictures')
    there = sorted(os.listdir(folder))
    lost, odd = [i for i in IDS if f'{i}.webp' not in there], [n for n in there if n[:-5] not in IDS or not n.endswith('.webp')]
    if lost or odd:
        sys.exit(f'missing: {lost}; not a memory\'s: {odd}')
    out = os.path.join(HERE, NAME)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_STORED) as z:
        for name, data in [('README.txt', TEXT.encode()), *((f'{i}.webp', open(os.path.join(folder, f'{i}.webp'), 'rb').read()) for i in IDS)]:
            if name.endswith('.webp') and (data[:4] != b'RIFF' or data[8:12] != b'WEBP'):
                sys.exit(f'{name} is no WebP picture')
            entry = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.create_system, entry.external_attr = 3, 0o644 << 16
            z.writestr(entry, data)
    whole = open(out, 'rb').read()
    number = sys.argv[1] if len(sys.argv) > 1 else '1'
    print(f"SET = {{'no': {int(number.lstrip('v'))}, 'pictures': {len(IDS)}, 'size': {len(whole)}, 'sha256': '{hashlib.sha256(whole).hexdigest()}'}}")


if __name__ == '__main__':
    main()
