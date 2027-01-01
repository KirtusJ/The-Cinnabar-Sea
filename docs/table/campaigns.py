"""Bundle exactly the 17 simulated ledgers recorded by the campaign checks."""
from pathlib import Path
import argparse
import hashlib
import zipfile

ROOT = Path(__file__).resolve().parents[2]
RECORD = ROOT / 'checks/people/ports/Saves.txt'
OUTPUT = Path(__file__).with_name('Campaigns.zip')
RELICS = {'Lantern.sav', 'Glass.sav', 'Crown.sav'}

GUIDE = """The Cinnabar Sea | The Empire Below and The Common Table

These campaigns were generated through the simulation. Use a separate
writable folder for the current game. Keep your personal saves elsewhere.
Copy one example into a free manual slot as Cinnabar-1.sav, then load
Ledger 1 from Save / load. On Windows the portable game looks beside
the executable. The Linux game looks in its working directory.

In Lantern (Tao, 708), Glass (Sen, 768) and Crown (Suy, 868), the wake
has been won. Open the night post with U, press I and select the
matching artifact. Press 1 to claim it. Press 2 to use it.

Tao-720-ready and Tao-881-ready let you decide whether to send the mat.
Compare the ordinary and keepsake branches at the same point in time.
The 881 crossing is also available directly at the title with U then 4.
Open a save in The-Common-Table.html to read the household memories
without playing forward.
"""

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('households', type=Path, help='Output of checks/people/examples.ps1')
    parser.add_argument('objects', type=Path, help='Output of checks/pocket/items.ps1')
    args = parser.parse_args()
    files = {'README.txt': GUIDE.encode('utf-8')}
    for row in RECORD.read_text(encoding='utf-8').splitlines()[1:]:
        expected, name = row.split()
        if Path(name).name != name or not name.endswith('.sav') or name in files:
            raise ValueError(name)
        folder = args.objects if name in RELICS else args.households / 'examples'
        data = (folder / name).read_bytes()
        if len(data) != 57344 or hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f'Generated ledger differs from the test record: {name}')
        files[name] = data
    if len(files) != 18 or not RELICS.issubset(files):
        raise ValueError('Expected 14 household ledgers and three wake ledgers')
    with zipfile.ZipFile(OUTPUT, 'w') as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    print('Verified 17 ledgers and wrote', OUTPUT)

if __name__ == '__main__':
    main()
