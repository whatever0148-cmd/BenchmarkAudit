from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from matplotlib import get_data_path
from pathlib import Path
from tables import report
for name,file in [('R','DejaVuSans'),('B','DejaVuSans-Bold'),('S','DejaVuSerif')]:
    fm.registerFont(TTFont(name,str(Path(get_data_path())/'fonts/ttf'/(file+'.ttf'))))
c=Canvas('BenchmarkAudit.pdf',pagesize=(612,842))
c.setTitle('Which labels protect a benchmark winner?')
c.setAuthor('Prepared for Muhammad Ahmad with OpenAI Codex')
ink='#142840'
teal='#006B63'
light='#E4F4F0'
gray='#466075'
def txt(x,y,s,f='R',size=10,color=ink,right=False):
    c.setFont(f,size)
    c.setFillColor(color)
    (c.drawRightString if right else c.drawString)(x,y,str(s))
def box(x,y,w,h,color):
    c.setFillColor(color)
    c.rect(x,y,w,h,fill=1,stroke=0)
def page(n,body,b,draw):
    y=766
    if draw:
        txt(46,806,'AI   /   BENCHMARK RELIABILITY                                  RESEARCH NOTE     01','B',8,teal)
        txt(566,806,'16 DEC 2026','B',8,gray,True)
        box(46,790,520,1,teal)
        box(46,42,520,1,gray)
        txt(46,24,'MUHAMMAD AHMAD     /     WORKING DRAFT     /     AUTHOR REVIEW PENDING','B',7.6,gray)
        txt(566,24,f'{n:02}   /   08','B',8,teal,True)
    for line in body.strip().splitlines():
        if not line:continue
        if line.startswith('@'):
            if line=='@diagram':
                if draw:
                    for i,label in enumerate(['Row','Atlas','Birch','Cedar','Review']):
                        txt(52,y-i*18,label,'B',9,gray)
                    for i,h in enumerate('ABCDE'):
                        x=170+i*86
                        if i>=2: box(x-18,y-81,80,95,light)
                        for j,val in enumerate([h,0,int(h!='B'),int(h!='A'),'Confirm' if i>=2 else 'Open']):
                            txt(x,y-18*j,val,'B' if j in [0,4] else 'R',9,teal if i>=2 else ink)
                    txt(52,y-98,'All references are 0. The same three confirmations protect both comparisons.','R',9,gray)
                y-=124
                continue
            if line=='@refs':
                y-=5
                if draw:txt(46,y,'References   /   Click a title to open the source','B',10,teal)
                y-=16
                for l in Path('references.tsv').read_text().splitlines():
                    s,url=l.split('\t')
                    if draw:
                        sz=min(8.3,516/fm.stringWidth(s,'R',1))
                        txt(46,y,s,'R',sz,gray)
                        c.linkURL(url,(46,y-2,566,y+8),relative=0)
                    y-=11
                continue
            rows=report()[:12] if line=='@main' else report()[12:]
            y-=4
            for i,row in enumerate([['Data','k','N','Pos','LB','Union','Reuse','Pool','Progress','Opt','Hit']]+rows):
                if draw:
                    box(46,y-5,520,15,ink if not i else (light if i%2 else '#F4F8FA'))
                    for j,(x,v) in enumerate(zip([51,137,164,194,238,285,334,379,446,511,558],row)):
                        txt(x,y,str(v).capitalize() if j==0 else v,'B' if j==9 or not i else 'R',8.5,'#FFFFFF' if not i else (teal if j==9 else ink),j>0)
                y-=15
            y-=8
            continue
        f,sz,color,x='S',b,ink,46
        if line.startswith('# '):
            line=line[2:]
            f,sz='B',min(24,517/fm.stringWidth(line,'B',1))
        elif line.startswith('## '):line,f,sz,color=line[3:],'B',12,teal
        elif line.startswith('### '):
            line,f,sz,color=line[4:],'B',12,teal
            y-=5
        elif line.startswith('> '):
            line,f,sz,color,x=line[2:],'B',b-.5,teal,58
            y-=5
        lines=simpleSplit(line,f,sz,520-2*(x-46))
        step=sz*1.34
        if draw and x==58:
            box(46,y-(len(lines)-1)*step-7,520,len(lines)*step+8,light)
            box(46,y-(len(lines)-1)*step-7,3,len(lines)*step+8,teal)
        for l in lines:
            if draw:txt(x,y,l,f,sz,color)
            y-=step
        y-=7 if x==46 else 13
    return y
for n,body in enumerate(Path('paper.md').read_text().split('\n---\n'),1):
    b=11.6 if n==1 else 11.2
    while page(n,body,b,False)<46:b-=.1
    print(n,round(b,1),round(page(n,body,b,True)))
    c.showPage()
c.save()
