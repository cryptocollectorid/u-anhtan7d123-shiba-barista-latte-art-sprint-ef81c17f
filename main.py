# A focused Shiba Inu barista pours latte art. Flat illustration,
# pure stdlib rasterizer, deterministic.
INK = (70, 48, 40)
def draw():
    vgrad(0, 780, (214, 232, 216), (186, 216, 196))           # cafe wall
    # arched window left
    rrect_o(70, 90, 320, 470, 110, (196, 230, 240), (255, 250, 238), 10)
    circle(140, 185, 36, (255, 205, 84))
    ellipse(200, 400, 110, 36, (255,255,255)); ellipse(130, 340, 70, 26, (255,255,255))
    line(195, 95, 195, 470, 11, (255, 250, 238))
    # shelf with cups right
    rect(690, 300, 975, 322, (150, 100, 64))
    for x, c in ((725,(216,72,72)),(800,(240,170,70)),(875,(110,165,200))):
        rrect_o(x, 238, x+52, 300, 9, c, INK, 5)
        arc(x+58, 268, 17, 17, -80, 80, 9, c)
    # hanging lamps
    for x in (470, 760):
        line(x, 0, x, 92, 7, INK)
        poly_o([(x-58,150),(x+58,150),(x+26,92),(x-26,92)], (240, 170, 70), INK, 6)
        circle(x, 162, 17, (255, 226, 140))
        ellipse(x, 205, 90, 46, (255, 226, 140, 60))
    # bunting
    bez((330,60),(520,140),(700,140),(900,55), 5, INK)
    for i, c in enumerate([(216,72,72),(240,170,70),(110,165,200),(120,190,130),(232,140,170)]):
        x = 400 + i*105; y = 108 - abs(i-2)*13
        poly_o([(x,y),(x+56,y+4),(x+28,y+58)], c, INK, 4)
    # counter
    rect(0, 780, 1024, 1024, (150, 100, 64))
    rect(0, 780, 1024, 812, (176, 124, 80))
    for x in range(90, 1024, 180):
        line(x, 812, x, 1024, 6, (128, 84, 52))
    shadow(430, 800, 230, 30); shadow(755, 905, 165, 30)
    # ---- shiba body + apron (behind counter) ----
    ORANGE, CREAM, DARK = (232, 148, 74), (252, 238, 214), (196, 110, 48)
    ell_o(430, 700, 200, 215, ORANGE, INK, 7)
    ellipse(430, 745, 130, 165, CREAM)
    poly_o([(330,610),(530,610),(565,880),(295,880)], (64, 140, 148), INK, 7)  # apron
    line(355, 612, 392, 512, 20, (64, 140, 148))              # straps
    line(505, 612, 468, 512, 20, (64, 140, 148))
    rrect_o(382, 742, 478, 828, 14, (52, 118, 126), INK, 5)  # pocket
    ellipse(430, 788, 21, 16, CREAM)                          # paw print on pocket
    for dx, dy in ((-24,-17),(-8,-24),(8,-24),(24,-17)):
        circle(430+dx, 788+dy, 8, CREAM)
    circle(520, 660, 20, (240, 170, 70))                      # badge (blank)
    # resting paw on counter
    bez((300,660),(225,720),(215,780),(255,800), 62, ORANGE)
    ell_o(262, 798, 52, 30, CREAM, INK, 6)
    # ---- head ----
    poly_o([(298,318),(300,150),(408,248)], ORANGE, INK, 7)   # ears
    poly_o([(562,318),(560,150),(452,248)], ORANGE, INK, 7)
    poly([(322,288),(324,195),(385,252)], (244, 180, 150))
    poly([(538,288),(536,195),(475,252)], (244, 180, 150))
    ell_o(430, 408, 185, 168, ORANGE, INK, 7)
    ellipse(352, 478, 88, 82, CREAM)                          # cream cheeks
    ellipse(508, 478, 88, 82, CREAM)
    ellipse(430, 505, 92, 70, CREAM)                          # muzzle
    # red hachimaki headband
    arc(430, 400, 182, 164, 195, 345, 42, (216, 72, 72))
    circle(612, 330, 24, (216, 72, 72))
    poly_o([(612,330),(672,300),(660,362)], (216, 72, 72), INK, 5)
    poly_o([(612,340),(668,368),(628,402)], (196, 56, 56), INK, 5)
    circle(430, 262, 21, (255, 246, 226))                     # blank emblem disc
    # focused eyes looking down-right at the pour
    for cx in (362, 498):
        ell_o(cx, 425, 33, 38, (255,255,255), INK, 5)
        circle(cx+11, 440, 21, (52, 36, 28))
        circle(cx+17, 431, 7, (255,255,255))
    line(322, 368, 398, 388, 13, DARK)                        # determined brows
    line(538, 368, 462, 388, 13, DARK)
    ellipse(430, 478, 34, 25, (44, 34, 32))                   # nose
    ellipse(418, 468, 11, 7, (255,255,255,160))
    arc(430, 505, 30, 22, 25, 155, 7, INK)                    # small concentrated mouth
    rellipse(430, 548, 20, 27, 0, (244, 140, 155))            # tongue tip of focus
    ellipse(312, 500, 30, 17, (246, 160, 140, 170))
    ellipse(548, 500, 30, 17, (246, 160, 140, 170))
    # ---- pouring arm + milk pitcher ----
    bez((545,640),(640,600),(665,540),(700,520), 60, ORANGE)
    # pitcher, tilted, spout at lower right
    poly_o([(648,432),(772,462),(748,585),(655,560)], (196, 205, 214), INK, 7)
    poly([(648,432),(772,462),(766,498),(652,470)], (226, 233, 240))
    poly_o([(748,470),(812,500),(766,528)], (196, 205, 214), INK, 6)  # spout
    arc(648, 498, 34, 46, 95, 265, 16, (150, 160, 172))       # handle
    ell_o(668, 545, 46, 36, CREAM, INK, 6)                    # paw gripping pitcher
    for dx in (-20, 0, 20):
        line(668+dx, 522, 668+dx, 548, 5, DARK)
    # milk stream
    bez((798,512),(806,600),(772,680),(758,742), 13, (255, 252, 244))
    bez((798,512),(806,600),(772,680),(758,742), 5, (255, 255, 255))
    # ---- cup with latte heart on saucer ----
    ellipse(755, 902, 150, 30, (255, 250, 238))
    ellipse(755, 894, 150, 30, (240, 230, 210))
    poly_o([(648,752),(862,752),(838,888),(672,888)], (216, 72, 72), INK, 7)
    poly([(648,752),(862,752),(856,800),(654,800)], (240, 120, 110))
    arc(866, 815, 44, 42, -82, 82, 20, (216, 72, 72))         # handle
    ellipse(755, 752, 107, 30, (255, 246, 230))               # rim
    ellipse(755, 752, 92, 24, (150, 92, 52))                  # latte surface
    heart(755, 748, 34, (252, 238, 214))                      # latte heart
    for x in (700, 812):                                      # steam
        bez((x,700),(x-24,655),(x+24,620),(x,575), 9, (255,255,255,170))
    # scattered coffee beans on counter
    for x, y, a in ((120,880,25),(175,925,-20),(905,955,40),(950,885,-30),(585,955,15)):
        rellipse(x, y, 21, 14, a, (92, 56, 34))
        bez((x-14,y-6),(x-4,y+4),(x+5,y-4),(x+14,y+6), 4, (60, 36, 20))

import math, os, struct, zlib

W = 1024
SS = 2
S = W * SS
buf = bytearray(S * S * 3)

def _span(y, x0, x1, c):
    if y < 0 or y >= S: return
    x0 = max(0, int(x0)); x1 = min(S - 1, int(x1))
    if x1 < x0: return
    i = (y * S + x0) * 3
    n = x1 - x0 + 1
    if len(c) == 3:
        buf[i:i + n * 3] = bytes(c) * n
    else:
        a = c[3] / 255.0; ia = 1 - a
        for k in range(n):
            j = i + k * 3
            buf[j] = int(c[0] * a + buf[j] * ia)
            buf[j+1] = int(c[1] * a + buf[j+1] * ia)
            buf[j+2] = int(c[2] * a + buf[j+2] * ia)

def rect(x0, y0, x1, y1, c):
    for y in range(int(y0*SS), int(y1*SS)+1):
        _span(y, x0*SS, x1*SS, c)

def vgrad(y0, y1, c0, c1):
    for yy in range(int(y0), int(y1)+1):
        t = (yy - y0) / max(1, (y1 - y0))
        c = tuple(int(c0[i] + (c1[i]-c0[i]) * t) for i in range(3))
        rect(0, yy, W, yy+1, c)

def ellipse(cx, cy, rx, ry, c):
    y0, y1 = int((cy-ry)*SS), int((cy+ry)*SS)
    for y in range(y0, y1+1):
        dy = (y/SS - cy) / ry
        if abs(dy) >= 1: continue
        dx = rx * math.sqrt(1 - dy*dy)
        _span(y, (cx-dx)*SS, (cx+dx)*SS, c)

def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)

def poly(pts, c):
    p = [(x*SS, y*SS) for x, y in pts]
    ys = [q[1] for q in p]
    for y in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for i in range(len(p)):
            x1, y1 = p[i]; x2, y2 = p[(i+1) % len(p)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            _span(y, xs[i], xs[i+1], c)

def rellipse(cx, cy, rx, ry, deg, c, n=56):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(n):
        t = 2*math.pi*i/n
        ex, ey = rx*math.cos(t), ry*math.sin(t)
        pts.append((cx + ex*ca - ey*sa, cy + ex*sa + ey*ca))
    poly(pts, c)

def rrect(x0, y0, x1, y1, r, c):
    rect(x0+r, y0, x1-r, y1, c); rect(x0, y0+r, x1, y1-r, c)
    for cx, cy in ((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):
        circle(cx, cy, r, c)

def line(x1, y1, x2, y2, w, c):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy/L*w/2, dx/L*w/2
    poly([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)], c)
    circle(x1, y1, w/2, c); circle(x2, y2, w/2, c)

def path(pts, w, c):
    for i in range(len(pts)-1):
        line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], w, c)

def bez(p0, p1, p2, p3, w, c, n=28):
    pts = []
    for i in range(n+1):
        t = i/n; u = 1-t
        pts.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    path(pts, w, c)

def arc(cx, cy, rx, ry, a0, a1, w, c, n=32):
    pts = [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),
            cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    path(pts, w, c)

def ell_o(cx, cy, rx, ry, c, oc, o=7):
    ellipse(cx, cy, rx+o, ry+o, oc); ellipse(cx, cy, rx, ry, c)

def poly_o(pts, c, oc, o=7):
    cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
    big = []
    for x, y in pts:
        dx, dy = x-cx, y-cy; L = math.hypot(dx, dy) or 1
        big.append((x+dx/L*o, y+dy/L*o))
    poly(big, oc); poly(pts, c)

def rrect_o(x0, y0, x1, y1, r, c, oc, o=7):
    rrect(x0-o, y0-o, x1+o, y1+o, r+o, oc); rrect(x0, y0, x1, y1, r, c)

def heart(cx, cy, s, c):
    pts = []
    for i in range(48):
        t = 2*math.pi*i/48
        x = 16*math.sin(t)**3
        y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx + x*s/16, cy - y*s/16))
    poly(pts, c)

def shadow(cx, cy, rx, ry):
    ellipse(cx, cy, rx, ry, (60, 40, 30, 70))

def save(path):
    raw = bytearray()
    for y in range(W):
        raw.append(0)
        r0 = (2*y)*S*3; r1 = (2*y+1)*S*3
        for x in range(W):
            i0 = r0 + 6*x; i1 = r1 + 6*x
            raw.append((buf[i0]+buf[i0+3]+buf[i1]+buf[i1+3])//4)
            raw.append((buf[i0+1]+buf[i0+4]+buf[i1+1]+buf[i1+4])//4)
            raw.append((buf[i0+2]+buf[i0+5]+buf[i1+2]+buf[i1+5])//4)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f: f.write(png)

def main():
    draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    save(os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
