import pymupdf as pdf
from PIL import Image
doc=pdf.open('BenchmarkAudit.pdf')
assert len(doc)==8
sheet=Image.new('RGB',(4*245,2*337),'#bbb')
for i,page in enumerate(doc):
    p=page.get_pixmap(matrix=pdf.Matrix(.4,.4))
    sheet.paste(Image.frombytes('RGB',(p.width,p.height),p.samples),(245*(i%4),337*(i//4)))
    assert all(0<=x[0]<x[2]<=612 and 0<=x[1]<x[3]<=842 for x in page.get_text('blocks'))
assert len(doc[6].get_links())==10
sheet.save('proof.png')
