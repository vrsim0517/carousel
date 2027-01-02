# 실행: python3 art/make.py  → 배경 그림(SVG)을 만든다. 글자가 놓이는 땅은 y=1200부터.
# 폭은 1350(x=-135~1215)으로 그린다. 4:5 카드는 가운데 1080만, 정사각형 카드는 전체를 쓴다
import math, os, random
random.seed(3)
D = os.path.dirname(os.path.abspath(__file__))
def save(n, b):
    open(os.path.join(D, n), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1350" height="1350" viewBox="-135 0 1350 1350">{"".join(b)}</svg>')
def R(x, y, w, h, f, e=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>'
def C(x, y, r, f, e=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def sky(a, b):
    return f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>' + R(-135, 0, 1350, 1350, 'url(#s)')
def ridge(y, amp, f, k, p):
    pts = ' '.join(f'{x},{y-amp*(abs(math.sin(x/k+p))+.35*math.sin(x/(k*.31)+p*2)):.0f}' for x in range(-144, 1225, 12))
    return f'<polygon points="-144,1350 {pts} 1224,1350" fill="{f}"/>'
def pine(x, y, h, f):
    return ''.join(f'<polygon points="{x-h*w:.0f},{y-h*a:.0f} {x+h*w:.0f},{y-h*a:.0f} {x},{y-h*b:.0f}" fill="{f}"/>' for w, a, b in [(.3, .1, .55), (.24, .35, .78), (.17, .6, 1)]) + R(x-h*.04, y-h*.1, h*.08, h*.1, '#3b2a20')

# 1 해돋이
b = [sky('#fff1dc', '#ffb07a')]
for i in range(24):
    a = i*math.pi/12
    b.append(f'<polygon points="540,587 {540+1400*math.cos(a):.0f},{587+1400*math.sin(a):.0f} {540+1400*math.cos(a+.13):.0f},{587+1400*math.sin(a+.13):.0f}" fill="#fff" opacity=".28"/>')
b += [C(540, 587, 330, '#d91f2b'), ridge(900, 70, '#e0785f', 170, .4), ridge(950, 75, '#6a3f63', 140, 1.9), ridge(1010, 75, '#16264a', 190, 3.1)]
save('sunrise.svg', b)

# 2 가게 거리
b = [sky('#ffe3a1', '#ffc65c'), R(-135, 1200, 1350, 150, '#16264a')]
x = -160
for w, h, wall, awn, kind in [(160, 168, '#2f8f6b', '#16264a', 1), (200, 150, '#fff6e3', '#d91f2b', 0), (170, 178, '#3e6fb5', '#fff', 1), (230, 142, '#f08a4b', '#16264a', 2), (190, 172, '#fff6e3', '#2f8f6b', 1), (290, 152, '#c94b55', '#ffe3a1', 0), (170, 170, '#3e6fb5', '#fff', 1)]:
    y = 1200-h
    b.append(R(x, y, w, h, wall) + R(x+18, y+14, w-36, 24, '#16264a'))
    n = int(w//24)
    for i in range(n):
        b.append(f'<path d="M{x+i*w/n:.1f} {y+48}h{w/n:.1f}v20a{w/n/2:.1f} 11 0 0 1 -{w/n:.1f} 0z" fill="{awn if i%2 else "#f4f6f3"}"/>')
    b.append(R(x+18, y+88, w-88, h-104, '#bfe3f2') + R(x+w-58, y+88, 40, h-88, '#16264a') + C(x+w-27, 1200-28, 3, '#ffd98a'))
    if kind == 1:
        b.append(R(x+18+(w-88)/2-2, y+88, 4, h-104, wall))
    x += w
save('street.svg', b)

# 3 밤하늘(빌딩은 HTML에서 비율대로 그린다)
b = [sky('#0b1738', '#2a4a93')]
for _ in range(70):
    b.append(C(random.uniform(0, 1080), random.uniform(130, 800), random.choice([1.5, 2, 2.6]), '#fff', f'opacity="{random.uniform(.15,.5):.2f}"'))
b += ['<path d="M905 328A92 92 0 1 1 812 446A84 84 0 0 0 905 328Z" fill="#ffe9b0"/>', R(-135, 1122, 1350, 228, '#070f26')]
save('night.svg', b)

# 4 눈 오는 병원
b = [sky('#cfe8f6', '#eaf6fc')]
b += [ridge(1130, 45, '#b3d6ea', 160, 1)]
b += [R(330, 960, 420, 240, '#fff'), R(330, 960, 420, 18, '#16264a'), R(200, 1040, 130, 160, '#dbe7f0'), R(750, 1040, 130, 160, '#dbe7f0'), R(485, 912, 110, 110, '#2f8f6b', 'rx="10"'), R(530, 930, 20, 74, '#fff'), R(503, 957, 74, 20, '#fff')]
for i in range(6):
    for j in range(2):
        if i in (2, 3): continue
        b.append(R(356+i*64, 1040+j*58, 42, 38, '#8fc1de'))
b.append(R(482, 1090, 116, 110, '#16264a') + R(492, 1102, 46, 98, '#bfe3f2') + R(542, 1102, 46, 98, '#bfe3f2'))
for x0 in (200, 750):
    for i in range(2):
        for j in range(2): b.append(R(x0+18+i*56, 1066+j*56, 38, 34, '#8fc1de'))
for x, h in [(60, 190), (140, 140), (940, 150), (1020, 200), (-70, 150), (1140, 160)]: b.append(pine(x, 1200, h, '#2f6f78'))
b.append('<path d="M-135 1206L0 1200Q270 1176 540 1196T1080 1190L1215 1180V1350H-135Z" fill="#fff"/>')
for _ in range(80):
    x, y = random.uniform(0, 1080), random.uniform(915, 1180)
    b.append(C(x, y, random.uniform(3, 7), '#fff'))
for _ in range(36):
    x, y = random.uniform(1026, 1076) if random.random() < .6 else random.uniform(4, 54), random.uniform(130, 890)
    b.append(C(x, y, random.uniform(3, 7), '#fff'))
save('hospital.svg', b)

# 5 산길과 버스
b = [sky('#22402f', '#3d6a47'), ridge(1150, 60, '#2d5439', 150, .8), ridge(1190, 50, '#1c3a28', 120, 2.2)]
for i in range(15):
    x = i*78+random.uniform(-14, 14)
    if not 560 < x < 990: b.append(pine(x, 1200, random.uniform(80, 125), '#142c1e'))
b += [R(-135, 1200, 1350, 150, '#10221a')]
b += [R(620, 1086, 330, 100, '#f2c14e', 'rx="16"'), R(620, 1146, 330, 12, '#d91f2b')]
for i in range(5): b.append(R(640+i*50, 1102, 40, 34, '#dff1f5', 'rx="4"'))
b += [R(896, 1102, 40, 66, '#dff1f5', 'rx="4"')]
for x in (690, 880): b.append(C(x, 1188, 22, '#0b1510') + C(x, 1188, 9, '#a9b5ad'))
for x, h in [(-100, 110), (-45, 85), (1135, 95), (1190, 115)]: b.insert(3, pine(x, 1200, h, '#142c1e'))
save('bus.svg', b)

# 6 불 켜진 집
b = [sky('#2b2556', '#a8527a')]
for _ in range(40): b.append(C(random.uniform(0, 1080), random.uniform(120, 300), 2, '#fff', 'opacity=".5"'))
b.append(ridge(1150, 40, '#5b3468', 170, .5))
x = -180
for w, h, f, roof in [(170, 136, '#2c2148', 1), (170, 110, '#40305f', 1), (210, 140, '#332751', 1), (150, 100, '#4b366b', 1), (240, 130, '#332751', 1), (160, 112, '#40305f', 1), (190, 142, '#2c2148', 1), (170, 108, '#40305f', 1)]:
    y = 1210-h
    b.append(R(x, y, w, h, f) + f'<polygon points="{x-12},{y} {x+w+12},{y} {x+w/2},{y-52}" fill="#1d1638"/>')
    n = 2 if w < 200 else 3
    for i in range(n):
        gx = x+w*(i+.5)/n-20
        b.append(R(gx-8, y+20, 56, 56, '#ffcf6b', 'opacity=".25"') + R(gx, y+28, 40, 40, '#ffcf6b') + R(gx+18, y+28, 4, 40, f) + R(gx, y+46, 40, 4, f))
    x += w
b.append(R(-135, 1200, 1350, 150, '#171130'))
save('homes.svg', b)

# 7 빨간 햇살
b = [R(-135, 0, 1350, 1350, '#d91f2b')]
for i in range(24):
    a = i*math.pi/12
    b.append(f'<polygon points="540,1350 {540+1800*math.cos(a):.0f},{1350+1800*math.sin(a):.0f} {540+1800*math.cos(a+.13):.0f},{1350+1800*math.sin(a+.13):.0f}" fill="#c21722"/>')
save('rays.svg', b)
