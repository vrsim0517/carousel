# 실행: python3 art/make.py → 붉은 시세판 앞에서 머리를 감싼 투자자(뒷모습). 폭 1350(x=-135~1215)
import os, random
random.seed(41)
D = os.path.dirname(os.path.abspath(__file__))
o = []
a = o.append
a('''<svg xmlns="http://www.w3.org/2000/svg" width="1350" height="1350" viewBox="-135 0 1350 1350"><defs>
<radialGradient id="bg" cx=".5" cy=".36" r=".75"><stop offset="0" stop-color="#8e0d12"/><stop offset=".55" stop-color="#3f0508"/><stop offset="1" stop-color="#120102"/></radialGradient>
<linearGradient id="suit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3034"/><stop offset=".5" stop-color="#1d181c"/><stop offset="1" stop-color="#0b090b"/></linearGradient>
<linearGradient id="slL" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3b40"/><stop offset="1" stop-color="#161215"/></linearGradient>
<linearGradient id="slR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3b40"/><stop offset="1" stop-color="#161215"/></linearGradient>
<radialGradient id="hair" cx=".5" cy=".3" r=".75"><stop offset="0" stop-color="#4a3229"/><stop offset=".6" stop-color="#231613"/><stop offset="1" stop-color="#0f0908"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaa98a"/><stop offset="1" stop-color="#a9604a"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient>
<filter id="g"><feGaussianBlur stdDeviation="14"/></filter><filter id="g2"><feGaussianBlur stdDeviation="5"/></filter><filter id="soft"><feGaussianBlur stdDeviation="1.6"/></filter></defs>
<rect x="-135" width="1350" height="1350" fill="url(#bg)"/>''')
# 시세판: 격자, 캔들, 하락선
for x in range(-135, 1216, 90): a(f'<path d="M{x} 0V1100" stroke="#ff4a4a" stroke-opacity=".12" stroke-width="2"/>')
for y in range(0, 1100, 90): a(f'<path d="M-135 {y}H1215" stroke="#ff4a4a" stroke-opacity=".12" stroke-width="2"/>')
pts, y = [], 60
for i in range(46):
    x = -135+i*30
    ny = min(430, max(50, 60+i*7+55*((i*7)%5-2)/2+random.uniform(-30, 30)))
    hi, lo = min(y, ny)-random.uniform(8, 40), max(y, ny)+random.uniform(8, 40)
    c = '#ff3b3b' if ny > y else '#7d2a2c'
    a(f'<g filter="url(#soft)" opacity=".85"><path d="M{x+10} {hi:.0f}V{lo:.0f}" stroke="{c}" stroke-width="3"/><rect x="{x}" y="{min(y,ny):.0f}" width="20" height="{max(8,abs(ny-y)):.0f}" fill="{c}"/></g>')
    pts.append(f'{x+10},{ny+70:.0f}'); y = ny
L = ' '.join(pts)
a(f'<polyline points="{L}" fill="none" stroke="#ff2a2a" stroke-width="22" opacity=".6" filter="url(#g)"/><polyline points="{L}" fill="none" stroke="#ff8a80" stroke-width="6" stroke-linejoin="round"/>')
# 몸: 등과 어깨
a('<ellipse cx="540" cy="760" rx="500" ry="300" fill="#000" opacity=".45" filter="url(#g)"/>')
a('<path d="M70 1350C80 1010 130 880 290 810C380 772 440 760 470 720H610C640 760 700 772 790 810C950 880 1000 1010 1010 1350Z" fill="url(#suit)"/>')
a('<path d="M540 800C534 950 536 1150 540 1350" stroke="#000" stroke-width="5" opacity=".55" fill="none"/>')
a('<path d="M300 850C330 940 330 1040 300 1180M780 850C750 940 750 1040 780 1180" stroke="#000" stroke-width="16" opacity=".35" fill="none" filter="url(#g2)"/>')
# 목과 셔츠 깃
a('<path d="M462 600H618V750Q540 800 462 750Z" fill="url(#skin)"/><path d="M462 690Q540 740 618 690V640H462Z" fill="#6d3527" opacity=".5" filter="url(#g2)"/>')
a('<path d="M436 742Q540 800 644 742L654 792Q540 856 426 792Z" fill="#f1e9e6"/><path d="M414 778Q540 862 666 778L690 812Q540 900 390 812Z" fill="#2b2327"/>')
# 머리
a('<ellipse cx="398" cy="510" rx="24" ry="48" fill="#b86c53"/><ellipse cx="682" cy="510" rx="24" ry="48" fill="#b86c53"/>')
a('<path d="M402 500C392 330 450 262 540 262S688 330 678 500C676 590 640 664 540 668S404 590 402 500Z" fill="url(#hair)"/>')
a('<clipPath id="h"><path d="M402 500C392 330 450 262 540 262S688 330 678 500C676 590 640 664 540 668S404 590 402 500Z"/></clipPath><g clip-path="url(#h)" filter="url(#soft)">')
for i in range(76):
    x = 400+i*3.7; dx = (x-540)
    a(f'<path d="M{540+dx*.3:.0f} {250+abs(dx)*.1:.0f}Q{540+dx*1.12:.0f} {430+random.uniform(-20,20):.0f} {540+dx*.7:.0f} 690" stroke="{random.choice(["#6a483a","#120a08","#3a251e"])}" stroke-width="2.4" opacity=".5" fill="none"/>')
a('</g>')
# 팔: 어깨에서 팔꿈치, 팔꿈치에서 머리
for s in (1, -1):
    m = '' if s == 1 else ' transform="matrix(-1 0 0 1 1080 0)"'
    a(f'''<g{m}><path d="M120 1010C60 880 20 700 52 600C74 548 138 540 178 574C250 640 320 760 350 850C300 960 200 1040 120 1010Z" fill="url(#slL)"/>
<path d="M44 634C30 560 84 520 140 510C230 492 330 440 400 398L446 478C380 540 280 610 190 660C130 690 60 700 44 634Z" fill="url(#slL)" stroke="#0d0a0c" stroke-width="3"/>
<path d="M60 600C80 545 140 530 200 515C280 495 350 455 402 420" stroke="#ff5a50" stroke-width="7" fill="none" opacity=".5" filter="url(#g2)"/>
<path d="M150 640Q190 600 180 560M210 626Q236 590 232 552M110 660Q120 620 96 590" stroke="#000" stroke-width="7" fill="none" opacity=".4" filter="url(#g2)"/>
<path d="M386 404L410 388L460 470L436 488Z" fill="#f1e9e6"/></g>''')
# 깍지 낀 손
for s in (1, -1):
    m = '' if s == 1 else ' transform="matrix(-1 0 0 1 1080 0)"'
    a(f'<g{m}><path d="M404 396C430 360 462 348 492 356L520 440C500 472 474 486 450 474Z" fill="url(#skin)" stroke="#7d4030" stroke-width="3"/><path d="M444 470C456 494 474 512 488 510C502 504 492 480 484 458Z" fill="#c67c62" stroke="#7d4030" stroke-width="3"/></g>')
for i in range(8):
    left = i % 2 == 0; yy = 352+i*15
    x1, x2 = (482, 592) if left else (598, 488)
    a(f'<path d="M{x1} {yy+(6 if left else 6)}L{x2} {yy+8}" stroke="#7d4030" stroke-width="27" stroke-linecap="round"/><path d="M{x1} {yy+6}L{x2} {yy+8}" stroke="{"#e6a182" if left else "#d58e70"}" stroke-width="22" stroke-linecap="round"/>')
    a(f'<ellipse cx="{x2+(3 if left else -3)}" cy="{yy+7}" rx="8" ry="7" fill="#f3c6b0"/>')
# 붉은 가장자리 빛과 아래쪽 어둠
a('<path d="M402 470C396 330 452 264 540 262S684 330 678 470" stroke="#ff6a5c" stroke-width="7" opacity=".55" fill="none" filter="url(#g2)"/>')
a('<rect x="-135" y="850" width="1350" height="500" fill="url(#k)"/></svg>')
open(os.path.join(D, 'investor.svg'), 'w').write(''.join(o))
