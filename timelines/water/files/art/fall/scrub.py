"""Blender keeps the tail of old paths in its fixed text fields. Blank them: python scrub.py (Python 3.14 or later)"""
import re,pathlib
from compression import zstd
p=pathlib.Path(__file__).with_name('fall.blend'); d=zstd.decompress(p.read_bytes()); n=0
for k in(rb'[A-Za-z]:\\[ -~]{3,1020}',rb'[ -~]{0,1020}(?:\\AppData\\|\\scratch-|_raw_fall)[ -~]{0,1020}'):
    d,c=re.subn(k,lambda m:bytes(len(m[0])),d); n+=c
assert not re.search(rb'(?i)users\\|appdata|scratch-|claude',d); p.write_bytes(zstd.compress(d,9)); print('blanked',n,'size',p.stat().st_size)
