"""Recreate the data and recompile Lean from the saved trace. No evaluator runs."""
from fractions import Fraction
from pathlib import Path
import json
from check_binding import verify

if __name__=='__main__':
    rows,node,a,b=json.loads(Path(__file__).with_name('logs').joinpath('trace.json').read_text())
    print('Stored primary row totals and last node. No numerical evaluation in this command.',flush=True)
    verify(Fraction(a),Fraction(b),rows,node,lean=True)
