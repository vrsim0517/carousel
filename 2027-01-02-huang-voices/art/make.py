# 실행: python3 art/make.py → 카드 위쪽 그림(SVG). 폭 1350(x=-135~1215)
import os
D = os.path.dirname(os.path.abspath(__file__))
K = '#4fe3e0'
def R(x, y, w, h, f, e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def C(x, y, r, f, e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d, f, e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def L(d, c, w, e=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def save(n, sky, b):
    defs = f'''<defs><radialGradient id="s" cx=".5" cy=".28" r=".62"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></radialGradient>
<linearGradient id="j" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3d4247"/><stop offset=".45" stop-color="#1a1c1f"/><stop offset="1" stop-color="#0a0b0c"/></linearGradient>
<linearGradient id="sp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="b"><feGaussianBlur stdDeviation="5"/></filter></defs>'''
    open(os.path.join(D, n), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1350" height="1350" viewBox="-135 0 1350 1350">{defs}{R(-135,0,1350,1350,"url(#s)")}{"".join(b)}</svg>')

# 2 책상 위 CEO 명패와 사직서
b = [R(-135, 330, 1350, 300, '#3c2417'), R(-135, 330, 1350, 12, '#6b452d')]
b += ['<g transform="rotate(-9 380 250)">', P('M190 200H570L600 320H160Z', '#c9a24a'), P('M206 212H554L578 308H182Z', '#1b2428'), f'<text x="380" y="286" font-family="Arial,sans-serif" font-size="74" font-weight="800" fill="#f1e3b8" text-anchor="middle" letter-spacing="10">CEO</text></g>']
b += ['<g transform="rotate(8 790 210)">', R(660, 90, 260, 250, '#f1ece2'), *[R(690, 124+i*32, 200 if i % 3 else 130, 11, '#a9aaa4') for i in range(5)], L('M700 306q24 -30 40 0t40 -6t46 2', '#20536b', 6), '</g>']
save('desk.svg', ('#2f5a68', '#0c1a20'), b)
# 3 게임 컨트롤러
b = [P('M350 110Q540 70 730 110Q820 130 856 260Q880 360 810 372Q760 376 706 306Q690 290 660 290H420Q390 290 374 306Q320 376 270 372Q200 360 224 260Q260 130 350 110Z', '#e9eef0'), P('M224 260Q200 360 270 372Q320 376 374 306Q390 290 420 290L400 250Q300 300 224 260Z', '#c3cdd1'), P('M856 260Q880 360 810 372Q760 376 706 306Q690 290 660 290L680 250Q780 300 856 260Z', '#c3cdd1')]
b += [R(336, 150, 32, 100, '#1b2428', 'rx="6"'), R(302, 184, 100, 32, '#1b2428', 'rx="6"'), C(728, 158, 19, K), C(770, 200, 19, '#ffd24a'), C(686, 200, 19, '#ff6b6b'), C(728, 242, 19, '#8ea2ff'), C(466, 236, 34, '#1b2428'), C(614, 236, 34, '#1b2428'), C(466, 232, 22, '#49565c'), C(614, 232, 22, '#49565c'), R(508, 140, 64, 26, '#1b2428', 'rx="13"')]
save('pad.svg', ('#2c6470', '#0b1d22'), b)
# 4 서명 중인 청원서
b = ['<g transform="rotate(-5 500 240)">', R(290, 50, 420, 420, '#f1ece2'), R(330, 84, 220, 22, '#1b2428'), *[R(330, 124+i*24, 340 if i % 3 != 2 else 220, 9, '#b1b2ab') for i in range(4)]]
b += [L(f'M330 {258+i*48}H520', '#8a8d90', 3) + L(f'M340 {250+i*48}q16 -26 30 0t28 -4t34 2t30 -6', '#20536b', 5) for i in range(3)] + ['</g>']
b += ['<g transform="rotate(38 640 250)">', R(618, -40, 44, 230, K, 'rx="10"'), R(618, 150, 44, 22, '#0f5c62'), P('M618 190H662L640 262Z', '#e8d3a4'), P('M633 238H647L640 262Z', '#1b2428'), '</g>']
save('sign.svg', ('#2b5763', '#0b1a1f'), b)
# 5 저울
b = [R(532, 70, 16, 330, '#d9b65c'), C(540, 64, 20, '#ecd08a'), L('M270 130L810 130', '#d9b65c', 14)]
for x, y, c in [(270, 130, K), (810, 130, '#f1ece2')]:
    b += [L(f'M{x} {y}L{x-90} {y+150}M{x} {y}L{x+90} {y+150}', '#d9b65c', 4), P(f'M{x-110} {y+150}H{x+110}Q{x+90} {y+206} {x} {y+206}T{x-110} {y+150}Z', '#b88f38')]
    b += [C(x-34, y+118, 30, c), C(x+34, y+118, 30, c), C(x, y+84, 30, c)]
save('scale.svg', ('#2f5a66', '#0c1b20'), b)
# 6 회전문처럼 다시 열린 문
b = [R(400, 40, 280, 420, '#0c1b20'), R(420, 60, 240, 400, '#ffe7b0'), P('M420 60L300 20V500L420 460Z', '#7a4a2e'), P('M402 86L320 62V220L402 226ZM402 256L320 254V440L402 420Z', '#93603d'), C(322, 250, 10, '#ecd08a'), P('M420 460H660L860 620H300Z', '#ffe7b0', 'opacity=".35"')]
b += [L('M890 250H740M790 196L736 250L790 304', K, 24)]
save('door.svg', ('#2c5a66', '#0b191e'), b)
