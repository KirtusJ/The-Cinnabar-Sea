'''From game/, run python -B path/to/districts.py catalog/voices.txt.

By default this checks the native type metrics as well as district identity.
The measure.py helper may sit beside this script or in ../register.
'''
from pathlib import Path
import argparse
import hashlib
import sys


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def verify(filename, geometry=True):
    # library.txt packs these three sources in order. Ledger field numbers start at 0.
    courts = []
    for zone in ('basin', 'spine', 'tide'):
        f = Path('catalog') / (zone + '.txt')
        rows = f.read_text(encoding='utf-8-sig').splitlines()
        courts.extend(row.split('|') for row in rows)
    check([row[0] for row in courts] == list(map(str, range(15))), 'Court order changed')
    check(all(len(row) == 35 for row in courts), 'Court field count changed')
    # Confirm the functions we mirror, so a future schema change needs review.
    land = ''.join(Path('source/land.txt').read_text().split())
    ledger = ''.join(Path('source/ledger.txt').read_text().split())
    check('fnhouse(p){return(p+3)/4}' in land, 'Check house() in source/land.txt')
    check('fnhome(i){returnhi(0,i*4-3)}' in land, 'Check home() in source/land.txt')
    check('fnlocale(g,p){returng[6][house(p)][29+p-home(house(p))]}' in ledger,
          'Check locale() in source/ledger.txt')
    rows = [line.split('|') for line in filename.read_text(encoding='ascii').splitlines()]
    check(len(rows) == 57, 'Expected 57 rows')
    passages = []
    for p, row in enumerate(rows):
        h = (p+3)//4
        expected = courts[h][29 + p - max(0, h*4 - 3)]
        check(len(row) == 4 and row[:2] == [str(p), expected], (p, expected, row[:2]))
        for text in row[2:]:
            check(0 < len(text) <= 120 and all(32 <= ord(c) < 127 for c in text)
                  and text.strip() == text and '  ' not in text, (p, text))
            passages.append(text)
    check(len(set(passages)) == 114, 'Repeated passage')
    print('PASS 57 IDs and names, 15 houses, 114 unique readings, longest', max(map(len, passages)))
    if geometry:
        sys.path.append(str(Path(__file__).resolve().parent.parent / 'register'))
        from measure import Type
        face = Type('art/letters.pack')
        for font in [0, 1]:
            lines = [face.paragraph(text, font, 345) for text in passages]
            count = max(map(len, lines))
            width = max(face.extent(line, font) for group in lines for line in group)
            check(count <= 2 + font and width <= 345, (font, count, width))
            print('PASS font', font, 'maximum rows', count, 'widest line', width)
    print('SHA256', hashlib.sha256(filename.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path, nargs='?', default=Path('catalog/voices.txt'))
    parser.add_argument('--text-only', action='store_true')
    args = parser.parse_args()
    verify(args.file, not args.text_only)
