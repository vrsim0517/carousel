# 양옆으로 135px씩 더 넓게 그린다. 4:5 카드는 가운데만, 정사각형 카드는 전체를 쓴다
# 실행: python3 art/make.py  → 배경 그림(SVG)을 만든다
import math, os, random
random.seed(7)
D = os.path.dirname(os.path.abspath(__file__))
def save(n, w, h, b):
    open(os.path.join(D, n), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w+270}" height="{h}" viewBox="-135 0 {w+270} {h}">{b}</svg>')
def R(x, y, w, h, f, e=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>'

# 1~2번 카드에 걸친 항구 (2160×1350)
o = ['<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070d1f"/><stop offset=".55" stop-color="#10234d"/><stop offset=".8" stop-color="#3a3f66"/><stop offset="1" stop-color="#d98a2b"/></linearGradient>'
     '<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2c52"/><stop offset="1" stop-color="#060b19"/></linearGradient></defs>']
o.append(R(-135, 0, 2430, 1170, 'url(#s)'))
for _ in range(110):
    o.append(f'<circle cx="{random.uniform(0,2160):.0f}" cy="{random.uniform(0,760):.0f}" r="{random.choice([1.2,1.6,2.2])}" fill="#fff" opacity="{random.uniform(.2,.6):.2f}"/>')
def crane(x, s, c):   # 안벽 크레인
    g = f'<g transform="translate({x} 1170) scale({s})" stroke="{c}" fill="none" stroke-width="9">'
    g += '<path d="M0 0V-250M90 0V-250M0 -110H90M0 -110L90 -250M90 -110L0 -250"/><path stroke-width="14" d="M-210 -250H190"/>'
    g += '<path d="M45 -250V-345M45 -345L-190 -250M45 -345L180 -250" stroke-width="6"/><path d="M-120 -250V-170" stroke-width="4"/>'
    return g + f'<rect x="-150" y="-170" width="60" height="26" fill="{c}" stroke="none"/></g>'
for x, s in [(1480, .8), (1730, .9), (2010, 1)]:
    o.append(crane(x, s, '#0a1330'))
for x in range(1330, 2290, 64):   # 부두에 쌓인 컨테이너
    for k in range(random.randint(1, 2)):
        o.append(R(x, 1170-32*(k+1), 61, 30, random.choice(['#14224a', '#1a2c5c', '#223668'])))
o.append(R(-135, 1170, 2430, 180, 'url(#w)'))
cols = ['#ffd60a', '#ffd60a', '#f2f4f8', '#ff7a3d', '#4f7cff', '#9fb4de', '#e0a800']
hs = [2, 4, 4, 5, 5, 4, 5, 5, 4, 5, 4, 4, 3]
for i, n in enumerate(hs):        # 배 위의 컨테이너
    x = 300 + i*82
    for k in range(n):
        y = 1106-34*(k+1)
        o.append(R(x, y, 79, 32, random.choice(cols)))
        for r in range(1, 8):
            o.append(R(x+r*10-1, y+4, 2.5, 24, '#000', 'opacity=".2"'))
x = 300+len(hs)*82+8              # 선교
o.append(R(x, 930, 74, 176, '#f2f4f8') + R(x-22, 930, 118, 24, '#f2f4f8') + R(x+18, 884, 34, 46, '#ff7a3d'))
for r in range(4):
    o.append(R(x+10, 966+r*32, 54, 11, '#ffd60a'))
o.append('<path d="M215 1106H1480L1462 1196H290Z" fill="#c93a24"/><path d="M215 1106H1480L1475 1130H235Z" fill="#101a38"/>')
for _ in range(120):              # 물결에 비친 빛
    px = random.uniform(0, 2160); py = random.uniform(1204, 1335)
    if px % 1080 < 620 and py > 1204: continue   # 글자 자리는 비운다
    o.append(R(px, py, random.uniform(20, 90), 3, random.choice(['#ffb13d', '#6f8fd8', '#6f8fd8']), f'opacity="{random.uniform(.1,.4):.2f}"'))
save('port.svg', 2160, 1350, ''.join(o))

# 3번: 칩. 125칸 중 56칸 = 44.8%
b = [R(-135, 0, 1350, 1350, '#ffd60a')]
cx0, cy0, cw, ch = 110, 300, 860, 250
T = 'stroke="#e3b800" stroke-width="7" fill="none"'
for i in range(22):
    px = cx0+30+i*38.1; e = 34+(i % 3)*13
    for y0, y1 in [(cy0, cy0-e), (cy0+ch, cy0+ch+e)]:
        b.append(f'<path {T} d="M{px:.0f} {y0}V{y1}"/><circle cx="{px:.0f}" cy="{y1}" r="8" fill="#e3b800"/>')
    b.append(R(px-9, cy0-20, 18, ch+40, '#8f8f8f'))
for i in range(5):
    py = cy0+35+i*45
    b.append(f'<path {T} d="M-135 {py}H1215"/>' + R(cx0-20, py-9, cw+40, 18, '#8f8f8f'))
b.append(R(cx0, cy0, cw, ch, '#15171c', 'rx="14"'))
for c in range(25):
    for r in range(5):
        b.append(R(cx0+30+c*32.2, cy0+45+r*32.2, 27, 27, '#ffd60a' if c*5+r < 56 else '#4a4f5a'))
save('chip.svg', 1080, 1350, ''.join(b))

# 5번: 점 지구본
g = ['<defs><radialGradient id="g" cx=".5" cy=".62" r=".7"><stop offset="0" stop-color="#1d3f8f"/><stop offset="1" stop-color="#070d1f"/></radialGradient></defs>', R(-135, 0, 1350, 1350, 'url(#g)')]
CX, CY, RR = 540, 1500, 640
g.append(f'<circle cx="{CX}" cy="{CY}" r="{RR}" fill="#0b1738" stroke="#4f7cff" stroke-width="3"/>')
def P(lat, lon, lon0=127, lat0=-4):
    a, l, a0 = math.radians(lat), math.radians(lon-lon0), math.radians(lat0)
    z = math.sin(a0)*math.sin(a)+math.cos(a0)*math.cos(a)*math.cos(l)
    return CX+RR*math.cos(a)*math.sin(l), CY-RR*(math.cos(a0)*math.sin(a)-math.sin(a0)*math.cos(a)*math.cos(l)), z
for lat in range(-10, 90, 4):
    n = max(6, int(90*math.cos(math.radians(lat))))
    for i in range(n):
        x, y, z = P(lat, i*360/n)
        if z > .04 and y < 1350:
            g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2+3*z:.1f}" fill="#7fa0ff" opacity="{.25+.5*z:.2f}"/>')
kx, ky, _ = P(37, 127)
for lat, lon in [(40, 200), (50, 60), (5, 160), (62, 30), (66, 215)]:
    x, y, z = P(lat, lon)
    mx, my = (kx+x)/2, min(ky, y)-110
    g.append(f'<path d="M{kx:.0f} {ky:.0f}Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}" stroke="#ffd60a" stroke-width="5" fill="none"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffd60a"/>')
g.append(f'<circle cx="{kx:.0f}" cy="{ky:.0f}" r="30" fill="#ffd60a" opacity=".3"/><circle cx="{kx:.0f}" cy="{ky:.0f}" r="15" fill="#ffd60a"/>')
save('globe.svg', 1080, 1350, ''.join(g))
