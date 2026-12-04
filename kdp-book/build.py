import random, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white, black
from words import THEMES

AUTHOR = "Your Name"          # <-- change before building
TITLE = "Large Print Word Search for Adults"
SUB = "40 Easy-to-Read Themed Puzzles with Solutions"
N = 15
W, H = 612, 792
pdfmetrics.registerFont(TTFont("S", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SerifB", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"))
DIRS = [(0,1),(1,0),(1,1),(-1,1)]  # right, down, diag down-right, diag up-right

def make(words, rng):
    for _ in range(500):
        g = [[None]*N for _ in range(N)]; pl = {}; ok = True
        for w in sorted(words, key=len, reverse=True):
            done = False
            for _ in range(400):
                dr, dc = rng.choice(DIRS)
                r = rng.randrange(N); c = rng.randrange(N)
                er, ec = r+dr*(len(w)-1), c+dc*(len(w)-1)
                if not (0<=er<N and 0<=ec<N): continue
                cells = [(r+dr*i, c+dc*i) for i in range(len(w))]
                if all(g[a][b] in (None, w[i]) for i,(a,b) in enumerate(cells)):
                    for i,(a,b) in enumerate(cells): g[a][b] = w[i]
                    pl[w] = cells; done = True; break
            if not done: ok = False; break
        if ok:
            for r in range(N):
                for c in range(N):
                    if g[r][c] is None: g[r][c] = rng.choice("ABCDEFGHIJKLMNOPRSTUWY")
            return g, pl
    raise RuntimeError("fail")

def verify(g, pl):
    for w, cells in pl.items():
        assert "".join(g[a][b] for a,b in cells) == w

def pnum(c, n):
    c.setFont("S", 11); c.setFillColor(black); c.drawCentredString(W/2, 28, str(n))

def build(path):
    rng = random.Random(2026)
    puzzles = []
    for name, ws in THEMES:
        words = ws.upper().split()
        g, pl = make(words, rng); verify(g, pl)
        puzzles.append((name, words, g, pl))
    c = canvas.Canvas(path, pagesize=(W, H)); c.setTitle(TITLE); c.setAuthor(AUTHOR)
    pg = 0
    def nxt():
        nonlocal pg; c.showPage(); pg += 1
    pg = 1
    # title page
    c.setFont("SerifB", 40); c.drawCentredString(W/2, 560, "LARGE PRINT")
    c.drawCentredString(W/2, 510, "WORD SEARCH")
    c.setFont("Serif", 22); c.drawCentredString(W/2, 450, "for Adults"); 
    c.setFont("Serif", 18); c.drawCentredString(W/2, 400, SUB)
    c.setFont("Serif", 18); c.drawCentredString(W/2, 200, AUTHOR); nxt()
    # copyright
    c.setFont("S", 11)
    y = 600
    for line in [f"Copyright © 2026 {AUTHOR}", "All rights reserved.", "",
                 "No part of this book may be reproduced without written permission",
                 "from the author, except for personal use of the puzzles.", "",
                 "Every puzzle in this book was generated and checked by computer:",
                 "all listed words are in the grid and every solution is provided."]:
        c.drawCentredString(W/2, y, line); y -= 18
    nxt()
    # how to play
    c.setFont("SerifB", 28); c.drawCentredString(W/2, 690, "How to Play")
    c.setFont("S", 16)
    txt = ["1.  Find every word in the list inside the letter grid.",
           "2.  Words run left to right, top to bottom, or on a",
           "     diagonal. There are no backward words.",
           "3.  Circle each word you find, then cross it off the list.",
           "4.  Stuck? Solutions are at the back of the book.",
           "",
           "Tips for easy reading",
           "•  Use a pencil, or a bold marker or highlighter.",
           "•  Look for the first letter of a word, then check the",
           "     letters next to it in each direction.",
           "•  Take your time. There is no clock."]
    y = 620
    for t in txt:
        if t == "Tips for easy reading": c.setFont("SB", 18)
        else: c.setFont("S", 16)
        c.drawString(80, y, t); y -= 30
    nxt()
    # puzzles
    cell = 32; gx = (W-cell*N)/2 + 10; gy_top = H-120
    for i, (name, words, g, pl) in enumerate(puzzles, 1):
        c.setFillColor(black); c.setFont("SerifB", 26)
        c.drawCentredString(W/2+10, H-72, f"Puzzle {i}: {name}")
        c.setLineWidth(1.5); c.rect(gx, gy_top-cell*N, cell*N, cell*N)
        c.setFont("SB", 22)
        for r in range(N):
            for k in range(N):
                c.drawCentredString(gx+k*cell+cell/2, gy_top-r*cell-cell+9, g[r][k])
        c.setFont("SB", 16)
        cols = 3; cw = 170; wy = gy_top-cell*N-34
        for j, w in enumerate(sorted(words)):
            c.drawString(gx+ (j%cols)*cw, wy-(j//cols)*22, w)
        pnum(c, pg); nxt()
    # solutions
    sc = 16; sw = sc*N
    sol_pages = [puzzles[k:k+4] for k in range(0, 40, 4)]
    for sp, grp in enumerate(sol_pages):
        c.setFont("SerifB", 24); c.drawCentredString(W/2+10, H-60, "Solutions")
        for q, (name, words, g, pl) in enumerate(grp):
            num = sp*4+q+1
            x0 = 70 + (q%2)*270 + 10; ytop = H-110-(q//2)*330
            c.setFont("SB", 13); c.setFillColor(black)
            c.drawString(x0, ytop+8, f"Puzzle {num}: {name}")
            sol = {cell_ for cells in pl.values() for cell_ in cells}
            for r in range(N):
                for k in range(N):
                    x = x0+k*sc; y = ytop-r*sc-sc
                    if (r,k) in sol:
                        c.setFillColor(HexColor("#c8c8c8")); c.rect(x,y,sc,sc,fill=1,stroke=0)
                    c.setFillColor(black); c.setFont("SB" if (r,k) in sol else "S", 11)
                    c.drawCentredString(x+sc/2, y+4, g[r][k])
            c.setLineWidth(1); c.rect(x0, ytop-sw, sw, sw)
        pnum(c, pg); nxt()
    # closing
    c.setFont("SerifB", 28); c.drawCentredString(W/2, 520, "Thank You!")
    c.setFont("S", 16)
    for k, t in enumerate(["If you enjoyed this book, a short review on Amazon",
                           "helps other puzzle lovers find it.", "", "Happy puzzling!"]):
        c.drawCentredString(W/2, 470-k*28, t)
    nxt()
    # pad to even page count with blank
    if (pg-1) % 2: nxt()
    c.save(); return pg-1

if __name__ == "__main__":
    n = build("interior.pdf"); print("pages", n)
