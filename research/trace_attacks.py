"""Inject three independent +1 discrepancies in a disposable Lean project."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,re
import check_binding as cb

def alter(s,number):
    word=str(number)
    if s.count(word)!=1:raise RuntimeError('ambiguous fault injection')
    return s.replace(word,str(number+1))

def run():
    rows,node,_,_=json.loads((cb.base/'logs'/'trace.json').read_text())
    src=(cb.base/'formal'/'Result.lean').read_text(encoding='utf-8')
    changed=alter(alter(src,rows[0]),node[0]).encode('utf-8')
    with TemporaryDirectory() as work:
        env=cb.workspace(work,changed,'')
        file=Path(work)/'a64.txt'
        arr=file.read_text().splitlines()
        arr[0]=str(int(arr[0])+1)
        file.write_bytes(('\n'.join(arr)+'\n').encode())
        for mod in ('Result','Core'):cb.compile_file(work,env,mod)
        test=cb.compile_file(work,env,'Main',negative=True)
        if test.returncode==0:raise RuntimeError('invalid compilation accepted')
        text=test.stdout+test.stderr
        source=(cb.base/'formal'/'Main.lean').read_text(encoding='utf-8').splitlines()
        failures=set()
        for line in text.splitlines():
            match=re.search(r'Main\.lean:(\d+):\d+: error:',line)
            if match:
                i=int(match[1])
                name=next(s.split()[1] for s in reversed(source[:i]) if s.startswith('theorem '))
                failures.add(name)
                print('rejected at',name,line.split('Main.lean:')[-1])
        if failures!={'file_check','row_check','upper_arithmetic'}:
            print(text[:2000])
            raise RuntimeError('expected three specific Lean failures')
        print('PASS rejected one-unit changes to a64 input, first row and final node')
if __name__=='__main__':run()
