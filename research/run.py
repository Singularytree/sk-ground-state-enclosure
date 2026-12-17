"""Local replay. Requires only the Python standard library."""
from fractions import Fraction as F
import json,sys
from check_binding import verify
from lower import lower
from upper import upper
LO,HI=F(76316659,10**8),F(76316674,10**8)
def verdict(a,b):
    if not (LO<a<=b<HI<F(764,1000) and HI-LO<F(1,10**6)):
        raise ArithmeticError("outside claim")
    print(json.dumps({"interval":[str(LO),str(HI)]}))
if __name__=='__main__':
    rows=[];node=[]
    a,b=lower(rows=rows),upper(node=node)
    verify(a,b,rows,node,lean='--lean' in sys.argv)
    verdict(a,b)
