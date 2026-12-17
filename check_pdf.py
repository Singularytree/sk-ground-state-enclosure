"""Optional typesetting check. Compare a freshly rebuilt PDF with the draft."""
from pathlib import Path
import hashlib,sys,fitz
def require(test):
    if not test:raise RuntimeError('PDF comparison failed')
source=Path(__file__).with_name('SK-Ground-State-Enclosure.tex')
pdf=source.with_suffix('.pdf')
print('PyMuPDF',fitz.__version__)
for p in (source,pdf):
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('Comparing extracted text and RGB images at 144 dpi, excluding PDF metadata.')
with fitz.open(pdf) as a,fitz.open(sys.argv[1]) as b:
    require(len(a)==len(b)>0)
    for i,(p,q) in enumerate(zip(a,b)):
        require(p.rect==q.rect and p.get_text()==q.get_text())
        x=p.get_pixmap(dpi=144,alpha=False)
        y=q.get_pixmap(dpi=144,alpha=False)
        require(x.samples==y.samples)
        print('page',i+1,'text and pixels match',hashlib.sha256(x.samples).hexdigest())
    print('PASS',len(a),'pages')
