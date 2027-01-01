"""Measure the native 20-column story table with the game's own SEATYPE1 metrics.
Run from the game directory with python measure.py path/to/people.txt
"""
from pathlib import Path
import argparse
from struct import unpack_from


def require(test, reason):
    if not test:
        raise ValueError(reason)


class Type:
    def __init__(self, atlas):
        self.a = Path(atlas).read_bytes()
        require(self.a[:8] == b'SEATYPE1' and unpack_from('<I', self.a, 8)[0] == len(self.a),
                'Not the SEATYPE1 font atlas')

    def extent(self, text, k):
        # Match the 1/64 pixel kerning and quarter-pixel ink overhang in source/letters.txt.
        a = self.a
        if not text:
            return 0
        base = 16 + k*19968
        prev = base + 19760
        bearing = unpack_from('<b', a, base + (ord(text[0])-32)*208 + 6)[0]
        x = max(0, -64*bearing)
        right = 0
        for char in text:
            i = ord(char)-32
            x += unpack_from('<h', a, prev+16+i*2)[0]
            prev = base + 208*i
            p = (x+8) >> 4
            right = max(right, (p >> 2) + a[prev + 10 + (p & 3)])
            x += unpack_from('<H', a, prev + 4)[0]
        return max(right, (x+32) >> 6)

    def paragraph(self, text, font, width):
        # source/paper.txt para advances by one separating space at a time.
        block = []
        for word in text.split(' '):
            if not block or self.extent(block[-1]+' '+word, font) > width:
                block.append(word)
            else:
                block[-1] += ' '+word
        return block


def verify(path, atlas, partial):
    face = Type(atlas)
    stations = set()
    worst = {}
    rows = Path(path).read_text(encoding='utf-8-sig').splitlines()
    errors = []
    total = 0
    for n, row in enumerate(rows, 1):
        if not row:
            continue
        fields = row.split('|')
        require(len(fields) == 20, f'Line {n} needs 20 fields, got {len(fields)}')
        index = int(fields[0])
        require(index not in stations and 0 <= index < 12, f'Invalid or duplicate station {index}')
        stations.add(index)
        require(all(0 <= int(fields[j]) <= 7 for j in [17,18,19]), f'Invalid choices in {index}')
        for j in range(2,17):
            s = fields[j]
            require(s and s.strip() == s and all(32 <= ord(c) <= 126 for c in s),
                    f'Station {index} field {j} needs printable, trimmed ASCII')
            if j == 2:
                kind, font, width, cap = 'title', 4, 580, 1
            elif j == 3:
                kind, font, width, cap = 'name and role', 2, 580, 1
            elif j in [4,7,10,13,14,15,16]:
                kind, font, width, cap = 'story', 2, 644, 6
            else:
                kind, font, width, cap = 'choice', 2, 585, 1
            lines = face.paragraph(s, font, width) if cap > 1 else [s]
            size = max(face.extent(line, font) for line in lines)
            if size > width or len(lines) > cap:
                errors.append(f'Station {index} field {j}: {len(lines)} lines, {size}px (max {cap} lines, {width}px)')
            record = len(lines),size,index,j
            if record > worst.get(kind, (0,)):
                worst[kind] = record
            total += 1
    require(bool(stations) and (partial or len(stations) == 12), f'Found {len(stations)} stations')
    for label,(count,size,station,j) in worst.items():
        print(f'{label}: {count} lines, {size}px at station {station}, field {j}')
    require(not errors, '\n'.join(errors))
    print('PASS',len(stations),'stations,',total,'text fields at native resolution')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('table')
    p.add_argument('--atlas', default='art/letters.pack')
    p.add_argument('--partial', action='store_true')
    a = p.parse_args()
    verify(a.table, a.atlas, a.partial)
