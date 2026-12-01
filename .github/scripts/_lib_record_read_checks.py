"""Synthetic read-recording transactions; never opens real reading records or an archive."""
from __future__ import annotations
import contextlib,importlib.util,io,pathlib,sys,tempfile
from unittest.mock import patch

CASES=['success','census-before','census-after','sync-failure','missing-asof','missing-log','log-write-failure','dry-run','no-thread','log-only']

def run(path):
 sys.path.insert(0,str(path.parent))
 spec=importlib.util.spec_from_file_location('record_probe',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 result=[]
 for mode in CASES:
  with tempfile.TemporaryDirectory() as tmp:
   root=pathlib.Path(tmp);lic=root/'LICENSES';lic.mkdir();scripts=root/'.github/scripts';scripts.mkdir(parents=True);(root/'docs/architecture').mkdir(parents=True)
   data={'LICENSES/READ-THREADS.txt':'# early\r\n','LICENSES/READ-THREADS-2010.txt':'# late\r\n','LICENSES/THREAD-CANDIDATES.txt':'# candidates\r\n','LICENSES/AS-OF.md':'| **未読スレッドの残り** | **2020-01-01 · source** | **候補 1 本のうち 0 本を読んだ。1 本は読んでいない**（直近の 1 件: previous）。 **それより前の history |\n','LICENSES/READ-THREADS-LOG.md':'# Read log\n\n','docs/architecture/file-size-budget.md':'original size table\r\n'}
   for rel,value in data.items():(root/rel).write_bytes(value.encode())
   for field in ['asof','log']:
    if mode=='missing-'+field:(lic/('AS-OF.md' if field=='asof' else 'READ-THREADS-LOG.md')).unlink()
   census='''from pathlib import Path
import sys
root=Path(__file__).resolve().parents[2]
lic=root/'LICENSES'
mode=MODE
if '--pin' in sys.argv:
 (lic/'THREAD-CANDIDATES.txt').write_text('# changed\\n')
 (lic/'THREAD-CANDIDATES-2010.txt').write_text('2020-01-01\\tSynthetic review thread\\n')
if mode=='census-before':sys.exit(7)
read=int('2020-01-01' in (lic/'READ-THREADS-2010.txt').read_text())
print(f'AS-OF: 候補 1 本のうち {read} 本を読んだ。{1-read} 本は読んでいない')
if mode=='census-after':sys.exit(7)
'''.replace('MODE',repr(mode))
   (scripts/'census_decision_statements.py').write_text(census)
   (scripts/'sync_size_table.py').write_text("from pathlib import Path\nimport sys\np=Path(__file__).resolve().parents[2]/'docs/architecture/file-size-budget.md'\np.write_text('synchronized table\\n')\nsys.exit("+('8' if mode=='sync-failure' else '0')+")\n")
   def snapshot():return {str(f.relative_to(root)):f.read_bytes() for f in sorted(root.rglob('*')) if f.is_file() and '.github' not in f.parts}
   before=snapshot();args=['--entry','synthetic reading','--start','2020-01-01','--subject','Synthetic review thread','--date','2020-01-02']
   if mode in ['dry-run','no-thread','log-only']:args+=['--'+mode]
   original=pathlib.Path.write_text
   def write(file,*a,**kw):
    if mode=='log-write-failure' and file==lic/'READ-THREADS-LOG.md':raise OSError('synthetic write failure')
    return original(file,*a,**kw)
   output=io.StringIO()
   with patch.object(m,'ROOT',root),patch.object(m,'L',lic),patch.object(pathlib.Path,'write_text',write),contextlib.redirect_stdout(output):
    try:rc=m.main(args)
    except (OSError,ValueError) as exc:rc='uncaught '+type(exc).__name__
   after=snapshot();failure=mode in CASES[1:7]
   valid=(isinstance(rc,int) and rc!=0 and before==after and '書いた (' not in output.getvalue()) if failure else (rc==0 and (before==after if mode=='dry-run' else '書いた (' in output.getvalue()))
   if mode=='success':valid=valid and '候補 1 本のうち 1 本を読んだ。0 本は読んでいない' in (lic/'AS-OF.md').read_text()
   if mode=='no-thread':valid=valid and before['LICENSES/READ-THREADS-2010.txt']==after['LICENSES/READ-THREADS-2010.txt']
   if mode=='log-only':valid=valid and '直近の 1 件: previous' in (lic/'AS-OF.md').read_text() and 'synthetic reading' in (lic/'READ-THREADS-LOG.md').read_text()
   result.append({'case':mode,'rc':rc,'passed':valid,'preserved':before==after})
 return result
