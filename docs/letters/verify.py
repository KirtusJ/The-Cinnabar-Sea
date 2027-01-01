"""Rebuild the campaign probes in a temporary folder, then exercise the offline reader."""
import argparse
import base64
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import sys

ROOT=Path(__file__).resolve().parent
def simulate(tmp,game,hb,book):
    src=tmp/'src'
    src.mkdir()
    for f in (game/'source').glob('*.txt'):shutil.copy(f,src)
    shutil.copy(ROOT/'postmark.txt',src)
    def call(*args):subprocess.run([str(hb),*map(str,args)],cwd=tmp,check=True)
    call('run',src/'weave.txt','=postmark','--read',src,'--output','trial.txt')
    call('make','trial.txt','--output','trial.hb')
    call('run','trial.hb',book,'--allow','functions','--memory','900000000','--steps','180000000000','--output','states.bin')
    data=(tmp/'states.bin').read_bytes()
    width=57344+60
    if len(data)!=11*width:raise ValueError('Unexpected number of native snapshots')
    return [base64.b64encode(data[i:i+width]).decode('ascii') for i in range(0,len(data),width)]
def exercise(tmp,reader,records,chrome,widths,extra):
    htmlpage=reader.read_text(encoding='utf8')
    tests=(ROOT/'check.js').read_text(encoding='utf8')
    qa='\n<script>\n'+tests+'\ncheckReader('+json.dumps(records)+','+json.dumps(widths)+','+json.dumps(extra)+').then(report=>parent.result(report));\n</script>'
    page=htmlpage.replace('</body>',qa+'</body>')
    host=tmp/'test.html'
    host.write_text("""<!doctype html><meta charset="utf-8"><title>waiting</title>
    <script>function result(report){document.title=JSON.stringify(report);}</script>
    <style>iframe{width:1280px;height:720px;border:0}</style>
    <iframe srcdoc=\""""+html.escape(page,quote=True)+'"></iframe>',encoding='utf8')
    argv=[chrome,'--headless=new','--disable-background-networking','--no-first-run','--no-default-browser-check','--disable-extensions','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1440,900','--virtual-time-budget=17000','--dump-dom','--user-data-dir='+str(tmp/'chrome'),host.as_uri()]
    result=subprocess.run(argv,cwd=tmp,capture_output=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0),timeout=130)
    if result.returncode:raise RuntimeError(result.stderr[-600:])
    doc=result.stdout.decode('utf8')
    title=re.search(r'<title>(.*?)</title>',doc)
    if not title or title[1]=='waiting':raise RuntimeError('Missing report. Check browser version and diagnostics. '+result.stderr[-300:].decode('utf8','replace'))
    report=json.loads(html.unescape(title[1]))
    return report
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game',type=Path,default=ROOT.parents[1])
    parser.add_argument('--page',type=Path,default=ROOT/'The-Empty-Address.html')
    parser.add_argument('--browser',type=Path,default=Path(os.environ.get('PROGRAMFILES','C:/Program Files'))/'Google/Chrome/Application/chrome.exe')
    parser.add_argument('--humboldt',type=Path,default=Path.home()/'Humboldt'/('humboldt.exe' if os.name=='nt' else 'humboldt'))
    parser.add_argument('--book',type=Path,default=ROOT.parents[2]/'build/book')
    parser.add_argument('--widths',type=int,nargs='+',default=[320,375,390,460,530,600,768,801,900,1024,1100,1280,1366,1440,1920])
    parser.add_argument('--extra',type=Path,nargs='*',default=[],help='Additional automated saves to check in the scratch browser')
    parser.add_argument('--output',type=Path)
    a=parser.parse_args()
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='test-',ignore_cleanup_errors=True) as folder:
        p=Path(folder)
        records=simulate(p,a.game.resolve(),a.humboldt.resolve(),a.book.resolve())
        report=exercise(p,a.page.resolve(),records,a.browser.resolve(),a.widths,[base64.b64encode(path.read_bytes()).decode('ascii') for path in a.extra])
    text=json.dumps(report,ensure_ascii=False,indent=2)+'\n';print(text)
    if a.output:a.output.write_text(text,encoding='utf8')
    if report['errors'] or report['imports']!=10 or report['branches']!=48 or not report['picker']:sys.exit(1)
if __name__=='__main__':main()
