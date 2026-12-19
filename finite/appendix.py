"""Optional typesetting step. Requires ReportLab, pypdf and Python typst."""
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab
import typst
from verify import CASES, check

ROOT = Path(__file__).resolve().parent
W,H = A4
ink, accent, muted, rule = map(HexColor, ("#192d3c","#006760","#47606e","#abc4c4"))
left, right = 59.5, W-59.5


def draw_appendix():
    fonts = Path(reportlab.__file__).resolve().parent / "fonts"
    names = {"Times-Roman":"Vera", "Times-Italic":"VeraIt", "Times-Bold":"VeraBd", "Courier":"Vera"}
    for face in set(names.values()):
        pdfmetrics.registerFont(TTFont(face, str(fonts/(face+".ttf"))))
    stream = BytesIO()
    c = Canvas(stream, pagesize=A4, invariant=True)
    def label(x,y,s,font="Times-Roman",size=11,color=ink,align="left"):
        c.setFont(names[font],size*(0.94 if font=="Courier" else 0.88))
        c.setFillColor(color)
        printer = {"left":c.drawString,"right":c.drawRightString,"center":c.drawCentredString}
        printer[align](x,H-y,s)
    def line(x,y,width):
        c.setStrokeColor(rule)
        c.setLineWidth(.48)
        c.line(x,H-y,x+width,H-y)
    def frame(page,title,sub):
        label(left,34,"DIFFERENCE TRIANGLE SETS","Times-Bold",8.8,accent)
        label(right,34,"INTEGER CERTIFICATES","Times-Bold",8.8,accent,"right")
        line(left,42,right-left)
        label(left,79,title,"Times-Bold",17,accent)
        label(left,102,sub,"Times-Roman",11)
        line(left,H-44,right-left)
        label(left,H-30,"18 December 2026","Times-Roman",9,muted)
        label(right,H-30,str(page),"Times-Roman",9,muted,"right")
    def panel(i,col,top,dy):
        n,k,m,s = CASES[i]
        raw = (ROOT/"rulers"/f"n{n}-k{k}.txt").read_text(encoding="ascii")
        missing = check(raw,n,k,m,s)
        data = [row.split() for row in raw.splitlines()[1:]]
        x = left+col*250
        width = right-left-250
        label(x,top,f"({n}, {k})","Times-Bold",12)
        label(x+width,top,f"M = {m}     S = {s}","Times-Italic",11,accent,"right")
        line(x,top+5,width)
        for j,row in enumerate(data):
            y = top+7+(j+1)*dy
            for h,value in enumerate(row):
                label(x+(h+.5)*width/(k+1),y,value,"Courier",10,ink,"center")
        line(x,y+6,width)
        return missing
    frame(3,"Appendix A. Six marks per ruler",
          "Each panel is a separate family. Read the marks from left to right, including the initial zero.")
    for i in range(6):
        panel(i,i%2,(131,319,528)[i//2],13.2)
    label(left,775,"In the last panel 225 of the 246 possible distances occur. The omitted distances are listed in the data package.",
          "Times-Italic",9.9,muted)
    c.showPage()
    frame(4,"Appendix B. Seven or eight marks per ruler",
          "The first three panels have k = 6. The last has k = 7 and contains 336 distinct distances.")
    for i in range(6,10):
        panel(i,i%2,136 if i<8 else 394,15.1)
    label(left,681,"Distance coverage","Times-Bold",13,accent)
    label(left,700,"Each strip runs from 1 to the scope of its panel. White spaces mark unused distances.","Times-Roman",10.4)
    for i in range(6,10):
        n,k,m,s = CASES[i]
        leave = set(check((ROOT/"rulers"/f"n{n}-k{k}.txt").read_text(),n,k,m,s))
        y = 716+16*(i-6)
        label(left,y+7,f"({n}, {k})","Times-Roman",9.6,muted)
        w = (right-left-91)/m
        c.setFillColor(accent)
        for h in range(m):
            if h+1 not in leave:
                c.rect(left+43+h*w,H-y-7,w+.01,7,fill=1,stroke=0)
        label(right,y+7,f"{len(leave)} gaps","Times-Roman",9.6,muted,"right")
    c.showPage()
    c.save()
    return stream.getvalue()


def build():
    article = PdfReader(BytesIO(typst.compile(str(ROOT/"paper.typ"))))
    if len(article.pages)!=2:
        raise ValueError("unexpected pagination")
    writer = PdfWriter()
    writer.append(article)
    writer.append(PdfReader(BytesIO(draw_appendix())))
    writer.add_metadata({"/Title":"Ten upper bounds for difference triangle sets"})
    with (ROOT/"paper.pdf").open("wb") as f:
        writer.write(f)


if __name__ == "__main__":
    build()
