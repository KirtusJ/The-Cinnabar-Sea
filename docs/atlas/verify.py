"""Compare a generated atlas against frozen Humboldt projections and exercise it offline in Chrome.
From the game root, run python docs/atlas/verify.py.
The source tree, a browser and Humboldt are required.
"""
import argparse
import base64
import html
import json
from pathlib import Path
import re
import shutil
import subprocess as sp
import tempfile

HERE = Path(__file__).resolve().parent
GAME = HERE.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--book', type=Path, help='Optional current book. If omitted, build one from game/catalog.')
parser.add_argument('--game',type=Path,default=GAME)
parser.add_argument('--browser',type=Path,default='C:/Program Files/Google/Chrome/Application/chrome.exe')
parser.add_argument('--humboldt',type=Path,default=Path.home()/'Humboldt/humboldt.exe')
parser.add_argument('--page',type=Path,default=HERE/'The-Ninth-Mouth.html')
parser.add_argument('--extra',type=Path,nargs='*',default=[])
args=parser.parse_args()
CREATE=getattr(sp,'CREATE_NO_WINDOW',0)
def run(parts):
    return sp.run(parts,check=True,creationflags=CREATE,capture_output=True,timeout=95).stdout
def hilo(prog,out,*params):
    return run([args.humboldt, 'run',prog,*params,'--memory','1000000000','--steps','50000000000','--output',out])

def specimens(temp):
    src=temp/'source'
    src.mkdir()
    for f in (args.game/'source').glob('*.txt'): shutil.copy(f,src)
    shutil.copy(HERE/'oracle.txt',src)
    # Include some fixture saves in a state immediately after answering a pending letter.
    p=src/'ninthvoyage.txt'
    script=p.read_text('utf8')
    trigger='save=bind(g)'
    assert trigger in script
    p.write_text(script.replace(trigger,'if pending(g) {answer(g,i,0)}\n    '+trigger),encoding='utf8')
    for prog in ('oracle','ninthvoyage'):
        flat=temp/(prog+'.txt')
        hilo(src/'weave.txt',flat,'='+prog,'--read',src)
        run([args.humboldt,'make',flat,'--output',temp/(prog+'.hb')])
    if args.book is None:
        catalog=args.game/'catalog'
        args.book=temp/'book'
        hilo(src/'library.txt',args.book,*(catalog/(ledger+'.txt') for ledger in ('basin','spine','tide','accounts')),'--read',catalog)
    fixtures=[]
    def add(save,tag):
        rows=temp/'results.txt'
        hilo(temp/'oracle.hb',rows,args.book,save,'--allow','functions')
        content=base64.b64encode(save.read_bytes()).decode('ascii')
        fixtures.append([tag,content,[[int(n) for n in row.split()] for row in rows.read_text('ascii').splitlines() if row]])
    cases=[f'{i} {3255+17*i} 6 423 1' for i in range(15)]
    cases.extend(f'13 3255 {s} 4444 1 12' for s in (0,7,16,22,24,66,82,168,182,200))
    cases.extend(['13 3255 200 0 1','6 231 200 2 1','5 111 200 3 1','12 231 200 1 1'])
    for i,params in enumerate(cases):
        save=temp/(str(i)+'.sav')
        hilo(temp/'ninthvoyage.hb',save,args.book,'='+params,'--allow','functions')
        add(save,params)
    for path in args.extra:add(path,path.name)
    return fixtures

def run_checks(temp,fixtures):
    test=temp/'test.html'
    script=(HERE/'checks.js').read_text(encoding='utf8').replace('/*specimens*/',json.dumps(fixtures).replace('<',r'\u003c'))
    page=args.page.read_text('utf8').replace('</body>','<script>'+script+'</script></body>')
    test.write_text(page,encoding='utf8')
    out=run([args.browser,'--headless','--hide-scrollbars','--disable-gpu','--disable-background-networking','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+str(temp/'profile'),'--window-size=1380,1040','--virtual-time-budget=10000','--dump-dom',test.as_uri()])
    match=re.search(r'<pre id="results">(.+?)</pre>',out.decode('utf8','replace'),re.S)
    if not match:raise RuntimeError('No test report. Browser did not finish.')
    report=json.loads(html.unescape(match[1]))
    print(json.dumps(report,indent=2))
    return report.get('complete') and not report['errors']
try:
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        ok=run_checks(tmp,specimens(tmp))
    if not ok:raise SystemExit(1)
except sp.CalledProcessError as e:
    print(e.cmd,e.stderr.decode('utf8','replace')[:900]);raise
