# 실행: python3 art/make.py  → 배경 그림(SVG). 폭 1350(x=-135~1215)으로 그리고, 땅은 y=1165부터
import math, os, random
random.seed(11)
D = os.path.dirname(os.path.abspath(__file__))
def save(n, b):
    open(os.path.join(D, n), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1350" height="1350" viewBox="-135 0 1350 1350">{"".join(b)}</svg>')
def R(x, y, w, h, f, e=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>'
def C(x, y, r, f, e=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def P(d, f, e=''):
    return f'<path d="{d}" fill="{f}" {e}/>'
def base(a, b, ground):
    return [f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>', R(-135, 0, 1350, 1350, 'url(#s)'), R(-135, 1165, 1350, 185, ground)]
def paper(x, y, rot, s=1):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + R(0, 0, 400, 500, '#f4f6ea') + R(30, 34, 340, 50, '#0d3b2e') + R(30, 104, 340, 5, '#0d3b2e') + R(30, 130, 200, 150, '#9be37f')
    g += P('M30 280L95 200L140 245L175 215L230 280Z', '#2f8f5b') + C(190, 168, 18, '#ffd24a')
    for i in range(6): g += R(250, 132+i*26, 120 if i % 3 else 96, 10, '#9fb5a4')
    for i in range(6):
        g += R(30, 306+i*28, 160, 10, '#9fb5a4') + R(210, 306+i*28, 160 if i != 5 else 90, 10, '#9fb5a4')
    return g + '</g>'
def mug(x, y):
    return f'<path d="M{x+120} {y+30}h28a34 34 0 0 1 0 74h-28" fill="none" stroke="#9be37f" stroke-width="16"/>' + P(f'M{x} {y}h126v104a36 36 0 0 1 -36 36h-54a36 36 0 0 1 -36 -36z', '#9be37f') + ''.join(f'<path d="M{x+30+i*32} {y-18}q-14 -20 0 -40t0 -40" stroke="#eaf7e4" stroke-width="6" fill="none" opacity=".6" stroke-linecap="round"/>' for i in range(3))

save('cover.svg', [R(-135, 0, 1350, 1350, '#0d3b2e'), C(790, 400, 330, '#14513f'), paper(640, 130, 9), mug(520, 560)])
save('table.svg', [R(-135, 0, 1350, 1350, '#0d3b2e'), R(-135, 1165, 1350, 185, '#082a20'), mug(800, 1025)])

# 1 한파
b = base('#bfe0f3', '#e6f4fb', '#ffffff')
for i in range(34):
    x = -135+i*41; h = random.randint(18, 62)
    b.append(P(f'M{x} 0h41l-20 {h}z', '#fff'))
b.append(P('M-135 1120Q100 1060 340 1110T820 1095T1215 1115V1200H-135Z', '#a9d2e9') + P('M-135 1170Q200 1140 540 1162T1215 1150V1350H-135Z', '#fff'))
for x, s, c in [(170, 1, '#d9363e'), (520, 1.25, '#1f7a5a'), (860, .9, '#f2a22c')]:
    g = f'<g transform="translate({x} 1172) scale({s})">' + C(0, -60, 64, '#fff', 'stroke="#c5dfee" stroke-width="4"') + C(0, -154, 44, '#fff', 'stroke="#c5dfee" stroke-width="4"')
    g += R(-46, -126, 92, 20, c, 'rx="10"') + R(14, -118, 22, 56, c, 'rx="6"') + C(-15, -162, 5, '#16323d') + C(15, -162, 5, '#16323d') + P('M0 -154l34 8l-34 6z', '#f08a2b') + C(0, -74, 5, '#16323d') + C(0, -46, 5, '#16323d')
    g += P('M-40 -180a40 40 0 0 1 80 0z', c) + C(0, -224, 11, '#fff') + '<path d="M-60 -84l-46 -34M60 -84l46 -34" stroke="#6b4a33" stroke-width="7" stroke-linecap="round"/></g>'
    b.append(g)
for _ in range(60): b.append(C(random.uniform(-130, 1210), random.uniform(860, 1150), random.uniform(3, 7), '#fff'))
save('cold.svg', b)

# 2 주유소
b = base('#ffd36b', '#ffb443', '#3a2a18')
b += [R(120, 880, 840, 62, '#d9363e'), R(120, 930, 840, 12, '#fff'), R(200, 942, 26, 223, '#fff4dc'), R(850, 942, 26, 223, '#fff4dc')]
for x in (300, 690):
    b += [R(x-16, 1147, 142, 18, '#6b4f2f'), R(x, 992, 110, 155, '#d9363e', 'rx="10"'), R(x+16, 1010, 78, 46, '#16323d', 'rx="4"'), R(x+16, 1072, 78, 10, '#fff'), R(x+16, 1092, 50, 10, '#fff'), f'<path d="M{x+110} 1024h16v82a14 14 0 0 0 28 0v-78l-18 -20" stroke="#3a2a18" stroke-width="8" fill="none"/>']
b += [P('M452 1128v-38q0 -14 16 -16l26 -4l30 -36q8 -8 20 -8h62q12 0 20 10l24 34q22 4 22 22v36z', '#1f7a5a'), P('M512 1070l24 -28q4 -4 10 -4h22v32zM580 1038h24q6 0 10 6l18 26h-52z', '#dff1f5'), C(502, 1136, 28, '#1c130a'), C(626, 1136, 28, '#1c130a'), C(502, 1136, 11, '#cfc5b6'), C(626, 1136, 11, '#cfc5b6')]
b += [R(1010, 900, 16, 265, '#fff4dc'), R(970, 850, 96, 110, '#1f7a5a', 'rx="8"'), P('M1018 872q28 38 28 52a28 28 0 0 1 -56 0q0 -14 28 -52z', '#ffd36b')]
save('gas.svg', b)

# 3 신년사: 주거, 일자리, 서민금융
b = base('#ddd4f7', '#c5b5f0', '#2c1f5e')
for i, c in enumerate(['#6a4fd0', '#4a34a8', '#6a4fd0']):
    b.append(R(80+i*315, 880, 290, 240, c, 'rx="20"'))
W = '#fff'
b += [P('M225 918l84 72h-22v84h-124v-84h-22z', W), R(206, 1020, 38, 54, '#6a4fd0')]
b += [R(450, 960, 180, 116, W, 'rx="12"'), '<path d="M505 960v-18q0 -12 12 -12h46q12 0 12 12v18" stroke="#fff" stroke-width="12" fill="none"/>', R(450, 1010, 180, 8, '#4a34a8'), R(526, 1000, 28, 28, '#4a34a8', 'rx="4"')]
b += [C(855, 1000, 78, W), '<path d="M812 968l22 66l21 -62l21 62l22 -66M804 996h102" stroke="#6a4fd0" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round"/>']
save('address.svg', b)

# 4 뉴욕의 밤
b = base('#111a3c', '#33437f', '#080e24')
for _ in range(50): b.append(C(random.uniform(-130, 1210), random.uniform(20, 880), random.choice([1.5, 2.2]), '#fff', 'opacity=".4"'))
x = -140
while x < 1215:
    w = random.randint(56, 100); h = random.randint(90, 215)
    c = random.choice(['#1b2654', '#222f66', '#18214a'])
    b.append(R(x, 1165-h, w, h, c))
    for i in range(int(w//22)):
        for j in range(int(h//26)-1):
            if random.random() < .5: b.append(R(x+10+i*21, 1165-h+14+j*26, 9, 13, '#ffd77a', f'opacity="{random.choice([.5,.9])}"'))
    x += w+4
b += [R(250, 985, 110, 180, '#2c3b7c'), R(268, 940, 74, 50, '#2c3b7c'), R(286, 908, 38, 36, '#2c3b7c'), R(302, 850, 6, 60, '#2c3b7c')]
for i in range(4):
    for j in range(7): b.append(R(264+i*23, 1000+j*23, 10, 13, '#ffd77a'))
b.append(P('M800 860h90v130h62l-107 120l-107 -120h62z', '#ff5a5f'))
save('newyork.svg', b)

# 5 해맞이
b = base('#ffcf8a', '#ff8a6b', '#3b1830')
b += [C(540, 1020, 300, '#ffdf9e', 'opacity=".5"'), C(540, 1020, 170, '#f2413a'), R(-135, 1030, 1350, 135, '#b8456a'), R(-135, 1165, 1350, 185, '#3b1830')]
for i in range(6): b.append(R(540-150+i*16, 1042+i*18, 300-i*32, 7, '#ffb08a', 'rx="3"'))
for i in range(26):
    x = -120+i*52+random.uniform(-8, 8); s = random.uniform(.8, 1.15)
    b.append(f'<g transform="translate({x:.0f} 1180) scale({s:.2f})">' + C(0, -84, 17, '#3b1830') + R(-22, -66, 44, 70, '#3b1830', 'rx="16"') + ('<path d="M-16 -54l-22 -48M16 -54l22 -48" stroke="#3b1830" stroke-width="10" stroke-linecap="round"/>' if i % 4 == 1 else '') + '</g>')
save('sunrise.svg', b)
