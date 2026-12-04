from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from build import *
PAGES = 54
IN = 72
spine = PAGES*0.002252*IN
bleed = 0.125*IN
tw, th = 8.5*IN, 11*IN
CW = 2*tw + spine + 2*bleed; CH = th + 2*bleed
c = canvas.Canvas("cover.pdf", pagesize=(CW, CH)); c.setTitle(TITLE)
c.setFillColor(HexColor("#12355b")); c.rect(0,0,CW,CH,fill=1,stroke=0)
fx = bleed + tw + spine            # front panel left edge
# decorative letter tiles on front
import random
rng = random.Random(7); size = 40
c.setFont("SB", 26)
for r in range(5):
    for k in range(10):
        x = fx + 0.35*IN + k*size*1.0 + (tw-0.7*IN-10*size)/2 + 0
        y = bleed + 0.5*IN + r*size
        c.setFillColor(HexColor("#ffd23f")); c.roundRect(x,y,size-4,size-4,6,fill=1,stroke=0)
        c.setFillColor(HexColor("#12355b")); c.drawCentredString(x+(size-4)/2,y+9,rng.choice("ABCDEFGHIJKLMNOPRSTUWY"))
c.setFillColor(white)
cx = fx + tw/2
c.setFont("SerifB", 54); c.drawCentredString(cx, CH-2.0*IN, "LARGE PRINT")
c.setFont("SerifB", 62); c.drawCentredString(cx, CH-3.0*IN, "WORD SEARCH")
c.setFillColor(HexColor("#ffd23f")); c.setFont("SerifB", 30); c.drawCentredString(cx, CH-3.7*IN, "for Adults")
c.setFillColor(white); c.setFont("Serif", 22)
c.drawCentredString(cx, CH-4.6*IN, "40 Easy-to-Read Themed Puzzles")
c.drawCentredString(cx, CH-5.0*IN, "with Solutions")
c.setFont("Serif", 20); c.drawCentredString(cx, CH-6.0*IN, "Cozy • Relaxing • Brain-Boosting")
c.setFont("SerifB", 22); c.drawCentredString(cx, bleed+4.0*IN, AUTHOR)
# back cover
bx = bleed + tw/2
c.setFont("SerifB", 28); c.drawCentredString(bx, CH-2.0*IN, "Relax. Search. Smile.")
c.setFont("S", 16)
for i,t in enumerate(["• 40 themed puzzles, one per page","• Large, easy-to-read letters",
                      "• 15 words in every puzzle","• Full solutions at the back","• Forward words only: no backward searching",
                      "• Perfect for gifts, travel and quiet afternoons"]):
    c.drawCentredString(bx, CH-3.0*IN-i*0.42*IN, t)
c.setFillColor(white); c.rect(bleed+tw-0.6*IN-2*IN, bleed+0.6*IN, 2*IN, 1.2*IN, fill=1, stroke=0)
c.save(); print("cover size in:", CW/IN, CH/IN, "spine in:", spine/IN)
