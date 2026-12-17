"""Fault injections in a disposable copy. Use --lean to test the kernel too."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import upper
import check_binding as cb
here=Path(__file__).resolve().parent

def run():
    original=(here/'formal'/'Result.lean').read_bytes()
    checks=(here/'formal'/'Entry.lean').read_text(encoding='utf-8')
    cb.check_bytes(original,original)
    for name in ('lowerExact','upperExact'):
        # Mutate only the active definition. The genuine one survives in a comment.
        s=original.decode()
        start=s.index('def '+name+' : ℝ :=')
        end=s.index('\n',s.index('/',start))
        real=s[start:end]
        n,d=real.split(':=')[1].split('/')
        bad='/-\n'+real+'\n-/\ndef '+name+' : ℝ := ('+str(int(n)+1)+' : ℝ) / '+d.strip()
        mutated=(s[:start]+bad+s[end:]).encode()
        try:cb.check_bytes(mutated,original)
        except ArithmeticError:print('REJECT commented original, active numerator +1 in',name,'(whole-file check)')
        else:raise ArithmeticError('comment bypass accepted')
        if '--lean' in sys.argv:
            with TemporaryDirectory() as work:
                env=cb.workspace(work,mutated,checks)
                cb.compile_file(work,env,'Result')
                r=cb.compile_file(work,env,'Entry',negative=True)
                err=r.stdout+r.stderr
                print(err)
                line='2' if name=='lowerExact' else '3'
                if r.returncode==0 or ('Entry.lean:'+line+':') not in err or 'rfl' not in err:
                    raise RuntimeError('expected failed equality in Entry.lean')
                print('REJECT active numerator +1 in',name,'(Lean equality)')
    if '--literals-only' in sys.argv:return
    with TemporaryDirectory() as work:
        d=Path(work)
        # Vary each input in the same proportion and floor to the control grid.
        trial=d/'weak.txt'
        vals=[int(x) for x in (here/'a64.txt').read_text().split()]
        trial.write_text(''.join(str(97*x//100)+'\n' for x in vals))
        upper.params(trial)
        print('PASS changed trial is admissible')
        try:upper.upper(trial)
        except ArithmeticError as e:
            if str(e)!='upper check failed':raise
            print('REJECT admissible changed trial in primary checker')
        else: raise ArithmeticError('changed trial accepted')
if __name__=='__main__':run()
