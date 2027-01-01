"""Verify the reserved space in two generations of synthetic campaigns.

Usage: python -B register.py checks/below/legacy.dat path/to/old/Examples
Pass --humboldt PATH --book PATH --game PATH to exercise native restoration too.
All input files are read-only. Never use player folders for these checks.
"""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import shutil

SHEET = 57344
PAYLOAD = 32768
POST = PAYLOAD + 15900
FIRST = PAYLOAD + 20000
LAST = PAYLOAD + 20480
NAMES = [f'{c}-{y}-{role}.sav' for c,y in [('Yun',684),('Tao',720),('Hei',731)]
         for role in ['control','action']] + ['Yun-883.sav']


def require(test, why):
    if not test:
        raise ValueError(why)


def inspect(name, data, postal):
    require(len(data)==SHEET and data[:8]==b'SEA684.G', f'{name} is not a current-size ledger')
    # The ordinary game file checksum in source/folio.txt.
    total = 721
    for byte in data[16:]:
        total = (total*31+byte)&0xffffffff
    require(total==int.from_bytes(data[8:12],'little'),f'{name} checksum')
    require(bool(data[POST])==postal,f'{name} post commission')
    require(data[FIRST:LAST] == bytes(480), f'{name} writes in the people register')
    return data


def check(legacy, examples):
    raw = legacy.read_bytes()
    require(len(raw)==14*SHEET, 'Expected exactly fourteen legacy fixtures')
    positions = []
    for i in range(14):
        positions.append(inspect(f'legacy {i}',raw[i*SHEET:(i+1)*SHEET],False))
    for name in NAMES:
        positions.append(inspect(name,(examples/name).read_bytes(),True))
    print(f'PASS {len(positions)} ledgers, 14 legacy and 7 postal, 480 zero bytes at [{FIRST},{LAST})')
    return b''.join(positions)


def native(hb, book, game, data):
    with TemporaryDirectory(prefix='people-ledgers-') as tmp:
        out = Path(tmp)
        src = out/'src'
        src.mkdir()
        for f in (game/'source').glob('*.txt'):
            shutil.copyfile(f,src/f.name)
        shutil.copyfile(Path(__file__).with_name('registercheck.txt'),src/'registercheck.txt')
        (out/'cases.dat').write_bytes(data)
        def run(*args):
            subprocess.run([str(hb),'run',*map(str,args),'--allow','functions','--memory','900000000',
                            '--steps','15000000000'],cwd=out,check=True)
        run(src/'weave.txt','=registercheck','--read',src,'--output',out/'driver.txt')
        run(out/'driver.txt',book,out/'cases.dat')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('legacy',type=Path)
    p.add_argument('examples',type=Path)
    p.add_argument('--humboldt',type=Path)
    p.add_argument('--book',type=Path)
    p.add_argument('--game',type=Path,default=Path.cwd())
    a=p.parse_args()
    cases=check(a.legacy,a.examples)
    if a.humboldt or a.book:
        require(a.humboldt and a.book,'Supply both --humboldt and --book')
        native(a.humboldt.resolve(),a.book.resolve(),a.game.resolve(),cases)
