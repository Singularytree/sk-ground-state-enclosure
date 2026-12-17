"""Portable offline entry point. No package installation and no network calls."""
import hashlib, sys, json, os, subprocess, importlib.util
from fractions import Fraction
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
count=0
for row in Path('SHA256SUMS').read_text(encoding='ascii').splitlines():
    expected,name=row.split('  ',1)
    if hashlib.sha256(Path(name).read_bytes()).hexdigest()!=expected:
        sys.exit('Hash mismatch for '+name)
    count+=1
if count<10:sys.exit('Incomplete hash file')
print('OK SHA-256',count,'files',flush=True)
if '--hashes' in sys.argv:sys.exit(0)
os.chdir(root/'research')
full='--full' in sys.argv
def invoke(name,*argv):
    print('Running',name,flush=True)
    subprocess.run([sys.executable,'-B','-u',name]+list(argv),check=True)
if full and importlib.util.find_spec('flint') is None:sys.exit('The independent run requires python-flint. See README.md.')
invoke('tests.py',*(['--full'] if full else []))
lo,hi=map(Fraction,json.loads(Path('claim.json').read_text())['interval'])
if [lo,hi]!=[Fraction(76316659,10**8),Fraction(76316674,10**8)]:sys.exit('Unexpected claim')
invoke('run.py',*(['--lean'] if '--lean' in sys.argv else []))
if full:invoke('audit.py')
print('PASS primary and independent replays' if full else 'PASS primary replay',flush=True)
if '--lean' not in sys.argv:print('Lean not invoked. See README.md for --lean and proof scope.')
