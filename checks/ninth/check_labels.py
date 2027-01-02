"""Compare the application's translated labels with the original Humboldt weave.

Pass the Windows, Linux or Tailorbird build directory. No game is launched.
"""
import hashlib
import re
import sys
from pathlib import Path


def fields(blob):
    count = int.from_bytes(blob[:4], "little")
    assert 0 < count <= 256
    pos = 4
    for _ in range(count):
        size = int.from_bytes(blob[pos:pos + 4], "little")
        assert 0 < size <= len(blob) - pos - 4
        yield blob[pos + 4:pos + 4 + size]
        pos += 4 + size
    assert pos == len(blob)


def unpack(path):
    if (path / "labels.bin").is_file():
        system = path / "os"
        app = (system / "programs/cinnabar.txt").read_bytes()
        # busiest.txt moves functions. Read the text from before that step.
        if (path / "pressed.txt").is_file():
            app = (path / "pressed.txt").read_bytes()
        program = (path / "cinnabar.hb").read_bytes()
        banks = list(fields((path / "labels.bin").read_bytes()))
        manifest = (system / "system.txt").read_text(encoding="utf-8").splitlines()
        for i, bank in enumerate(banks):
            assert f"file sea.{i} sea.{i}" in manifest
            assert bank == (system / f"sea.{i}").read_bytes()
        width = int(re.search(rb'decimal\(j/(\d+)\)', app)[1])
    else:
        app = (path / "app.txt").read_bytes()
        if (path / "pressed.txt").is_file():
            app = (path / "pressed.txt").read_bytes()
        program = (path / "app.hb").read_bytes()
        base = (path / "base.arc").read_bytes()
        archive = (path / "app.arc").read_bytes()
        assert base[4:] == archive[4:len(base)]
        parts = list(fields(archive))
        assert parts[3] == program
        banks = parts[7:]
        width = int(re.search(rb'7\+j/(\d+)', app)[1])
    # The Ash desktop build raises the static HB03 ceiling only in its
    # two generated stages. Stock builds and Tailorbird keep their limit.
    ceiling = 0x40000
    if not (path / "labels.bin").is_file():
        maker, translator = path / "ashmake.hn", path / "ashcode.hn"
        if maker.is_file() and translator.is_file():
            assert b"const LARGEST = 0x60000" in maker.read_bytes()
            assert b"if len(f) > 0x60000 { return 2 }" in translator.read_bytes()
            ceiling = 0x60000
    assert len(program) <= ceiling
    assert int(re.search(rb'i=2\*\(j%(\d+)\)', app)[1]) == width
    return app, banks, width, len(program)


def check(path):
    woven = (path / "woven.txt").read_bytes()
    app, banks, width, size = unpack(path)
    original = re.findall(rb'^data TT_[0-9] = "(.*?)"$', woven, re.M)
    source = woven.split(b"data TT_0 = ")[0]
    body = app.split(b"\nfn wmPress(j)")[0]
    old = rb"TT_([0-9])\[([0-9]+):([0-9]+)\]"
    new = rb"wmPress\(([0-9]+)\)"
    assert re.sub(old, b"@", source) == re.sub(new, b"@", body)
    references = re.findall(old, source)
    ids = list(map(int, re.findall(new, body)))
    assert len(ids) == len(references) > 0
    assert set(ids) == set(range(1 + max(ids)))
    assert len(banks) == 1 + max(ids) // width
    words = []
    for ref, i in zip(references, ids):
        index, a, b = map(int, ref)
        part = banks[i // width]
        offset = (i % width) * 2
        start = int.from_bytes(part[offset:offset + 2], "little")
        end = int.from_bytes(part[offset + 2:offset + 4], "little")
        assert 0 < start < end <= len(part)
        assert part[start:end] == original[index][a:b]
        words.append(part[start:end])
    print(f"{len(ids)} lookups, {len(set(ids))} strings in {len(banks)} banks. All byte identical.")
    print(f"Largest bank {max(map(len, banks))} bytes. HB03 size {size} bytes.")
    print("Text sequence SHA-256", hashlib.sha256(b'\0'.join(words)).hexdigest())


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Use Python without -O to run the checks.")
    if len(sys.argv) != 2:
        sys.exit("Usage: python check_labels.py BUILD_DIRECTORY")
    check(Path(sys.argv[1]))
