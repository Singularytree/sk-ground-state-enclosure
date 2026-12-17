from audit_lower import lower
from audit_upper import upper
from fractions import Fraction
if __name__=='__main__':
    a,b=lower(),upper()
    if not Fraction('0.76316659')<a<=b<Fraction('0.76316674'):
        raise ArithmeticError('audit bounds out of range')
    print("Independent arithmetic replay passed")
