"""Exercise a disposable copy of the offline album. Standard Python and Chromium."""
from pathlib import Path
from tempfile import TemporaryDirectory
from argparse import ArgumentParser
import base64
import hashlib
import os
import json
import re
import html
import subprocess
import sys
ROOT=Path(__file__).resolve().parent

def expected(file,number):
    b=file.read_bytes()
    if len(b)!=57344 or b[:8]!=b'SEA684.G':raise ValueError(file.name)
    year=b[16]
    stories=[]
    for i in range(12):
        row=list(b[52768+i*8:52768+i*8+8])
        stage=0
        if row[0]:stage=1+(year>=row[1]+1)
        if row[2]:stage=3+(year>=row[3]+2 or year==200)
        stories.append(row+[stage,int(b[52768+96]==i+1)])
    hardship=[]
    for p,owner in enumerate(b[3984:4041]):
        station=ord('AGCCAAAFAHGHAIAIIBBBBCBCCDDBDEDEEEEEEFBFFJFJJJIJJKKKKLLLK'[p])-65
        stress=b[48668+40+station]>=5 or b[2064+128*owner+3]<45 or b[32768+10892+p]!=0 or b[32768+10952+p]>year
        hardship.append(str(int(stress)))
    return dict(id=number,save=base64.b64encode(b).decode('ascii'),stories=stories,hardships=''.join(hardship),when='Winter 883' if year==200 else 'Year '+str(684+year),inExile=b[17] not in b[3984:4041])

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--page',type=Path,default=ROOT/'The-Common-Table.html')
    p.add_argument('--chrome',type=Path,default=Path(os.environ.get('ProgramFiles','C:/Program Files'))/'Google/Chrome/Application/chrome.exe')
    p.add_argument('--examples',type=Path,nargs='*',default=[],help='Generated campaign file(s) or folder(s) with active valid .sav files')
    p.add_argument('--widths',type=int,nargs='+',default=[320,360,375,390,430,520,531,620,760,789,790,850,930,931,1024,1200,1366,1520,1920])
    p.add_argument('--output',type=Path)
    p.add_argument('--pdf',action='store_true',help='Print a full synthetic six-sheet sample and count its pages')
    opts=p.parse_args()
    examples=[]
    for path in opts.examples:
        for f in sorted(path.glob('*.sav')) if path.is_dir() else [path]:examples.append(expected(f,len(examples)))
    spec=json.dumps(dict(widths=opts.widths,examples=examples),separators=(',',':'))
    source=opts.page.read_bytes()
    page=source.decode('utf-8')
    script=(ROOT/'exercise.js').read_text(encoding='utf8')
    instrument='<script>parent.document.title="startup";window.onerror=(m,s,l,c,e)=>parent.checkComplete({errors:[String(m),String(l)]})</script><style>*{animation:none!important;transition:none!important}</style><script>'+script+'\nexercise('+spec+').then(parent.checkComplete).catch(e=>parent.checkComplete({errors:[String(e),e.stack]}))</script>'
    tested=page.replace('</body>',instrument+'</body>')
    with TemporaryDirectory(dir=ROOT,ignore_cleanup_errors=True) as temp:
        temp=Path(temp)
        host=temp/'host.html'
        host.write_text('<!doctype html><meta charset="utf-8"><title>testing</title><script>function checkComplete(v){document.title=JSON.stringify(v);document.querySelector("iframe").remove()}</script><iframe style="border:0;width:1280px;height:930px" srcdoc="'+html.escape(tested,quote=True)+'"></iframe>',encoding='utf8')
        common=[str(opts.chrome),'--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--disable-component-update','--disable-extensions','--hide-scrollbars','--no-default-browser-check','--force-device-scale-factor=1','--user-data-dir='+str(temp/'browser'),'--window-size=1440,1080','--virtual-time-budget=45000']
        def call(options):
            x=subprocess.run([*common,*options],capture_output=True,cwd=temp,timeout=320,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            if x.returncode:raise RuntimeError(x.stderr[-500:])
            return x.stdout
        data=call(['--dump-dom',host.as_uri()]).decode('utf8')
        raw=re.search(r'<title>(.*?)</title>',data)
        if not raw or not raw[1].startswith("{"):raise RuntimeError(data[:240])
        report=json.loads(html.unescape(raw[1]))
        if opts.pdf:
            shot=temp/'sample.html'
            pdf=temp/'sample.pdf'
            shot.write_text(page.replace('</body>','<script>for(let z=0;z<12;z++){goStation(z);choose(2);choose(1)}printPages()</script></body>'),encoding='utf8')
            call(['--no-pdf-header-footer','--print-to-pdf='+str(pdf),shot.as_uri()])
            report['pdfPages']=len(re.findall(rb'/Type\s*/Page\b',pdf.read_bytes()))
            if report['pdfPages']!=6:report['errors'].append('Expected six printed pages')
    report['pageSha256']=hashlib.sha256(source).hexdigest()
    body=json.dumps(report,ensure_ascii=False,indent=2)
    if opts.output:opts.output.write_text(body+'\n',encoding='utf8',newline='\n')
    print(body)
    if report.get('errors') or report['imports']!=len(examples) or report['codas']!=48 or report['voices']!=114:sys.exit(1)
if __name__=='__main__':main()
