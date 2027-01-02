# 실행: python3 art/make.py  → 카드 위쪽 그림(SVG). 폭 1350(x=-135~1215), 아래로 갈수록 검정으로 이어진다
import os
D = os.path.dirname(os.path.abspath(__file__))
K = '#4fe3e0'
def R(x, y, w, h, f, e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def C(x, y, r, f, e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d, f, e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def T(x, y, s, t, f, e=''): return f'<text x="{x}" y="{y}" font-family="Pretendard,sans-serif" font-size="{s}" font-weight="800" fill="{f}" text-anchor="middle" {e}>{t}</text>'
def save(n, h, sky, b):
    fade = f'<defs><linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
    open(os.path.join(D, n), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1350" height="1350" viewBox="-135 0 1350 1350">{fade}{R(-135,0,1350,1350,"#000")}{R(-135,0,1350,h,"url(#s)")}{"".join(b)}{R(-135,h-230,1350,231,"url(#k)")}{R(-135,h,1350,1350-h,"#000")}</svg>')

def flag(x, y, h):
    b = [R(x-7, y-30, 14, h+60, '#c9a24a'), C(x, y-38, 15, '#e0bb62')]
    w = 150
    for i in range(7): # 늘어진 깃발의 세로 줄무늬
        b.append(P(f'M{x+7+i*w/7:.0f} {y+i*9}L{x+7+(i+1)*w/7:.0f} {y+(i+1)*9}V{y+h-60+i*8}H{x+7+i*w/7:.0f}Z', '#c9353f' if i % 2 == 0 else '#f1ece2'))
    b.append(P(f'M{x+7} {y}L{x+w+7} {y+63}V{y+230}L{x+7} {y+190}Z', '#22397a'))
    for r in range(4):
        for c in range(4): b.append(C(x+28+c*34, y+40+c*13+r*38, 6, '#fff'))
    return ''.join(b)
def folder(x, y, rot, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + P('M0 0h150l26 30h254v290H0z', '#b98a45') + R(22, 14, 380, 270, '#f3efe4') + ''.join(R(50, 46+i*30, 320 if i % 3 else 240, 11, '#b9b6ab' if i % 4 != 2 else '#22242a') for i in range(4)) + P('M0 74h430v246H0z', '#dcae62') + f'<g transform="rotate(-6 215 200)">{R(95, 158, 240, 84, "none", "stroke=\'#b3262f\' stroke-width=\'8\' rx=\'6\'")}{T(215, 219, 54, "기밀", "#b3262f", "letter-spacing=\'10\'")}</g></g>'
def chip(x, y, s, label=''):
    b = [R(x, y, s, s, '#1b2026', f'rx="{s*.07:.0f}" stroke="{K}" stroke-width="6"'), R(x+s*.2, y+s*.2, s*.6, s*.6, '#0c3f45', 'rx="8"')]
    for i in range(6):
        o = s*.11+i*s*.145
        for q in [(x+o, y-26, s*.06, 24), (x+o, y+s+2, s*.06, 24), (x-26, y+o, 24, s*.06), (x+s+2, y+o, 24, s*.06)]: b.append(R(*[round(v, 1) for v in q], '#8fa3a8'))
    b.append(T(x+s/2, y+s/2+s*.1, s*.28, 'AI', K))
    return ''.join(b)

# 표지: 밤의 집무실, 책상 위 기밀문서, 얼굴 없는 사진
b = []
for x in (250, 445, 640):
    b += [R(x, 60, 170, 480, '#e9dfc6'), R(x+14, 74, 142, 452, '#16305e')]
    b += [R(x+80, 74, 9, 452, '#e9dfc6')] + [R(x+14, 74+i*113, 142, 8, '#e9dfc6') for i in (1, 2, 3)]
b += [P('M170 30H300Q296 330 205 560H170Z', '#a9853f'), P('M890 30H760Q764 330 855 560H890Z', '#a9853f'), R(140, 20, 780, 34, '#c9a24a')]
b += [flag(20, 120, 520), R(-135, 600, 1350, 260, '#5a2f1c'), R(-135, 600, 1350, 20, '#7d4527')]
b += [folder(120, 470, -7, 1.0)]
b += [C(815, 330, 232, '#fff'), C(815, 330, 220, '#123c46'), '<clipPath id="c"><circle cx="815" cy="330" r="220"/></clipPath>',
      '<g clip-path="url(#c)">', C(815, 290, 82, '#0a2229'), P('M655 560Q655 400 815 400T975 560Z', '#0a2229'), '</g>', T(815, 335, 130, '?', K)]
save('cover.svg', 830, ('#8a7448', '#5b4a2c'), b)

# 2 보고
save('brief.svg', 430, ('#16474f', '#0b2529'), [folder(330, 60, -4, 1.0), C(165, 210, 74, 'none', f'stroke="{K}" stroke-width="18"'), f'<path d="M218 264l66 66" stroke="{K}" stroke-width="24" stroke-linecap="round"/>', R(880, 90, 150, 190, '#f3efe4', 'transform="rotate(8 955 185)"'), R(895, 105, 120, 135, '#123c46', 'transform="rotate(8 955 185)"'), T(958, 205, 90, '?', K, 'transform="rotate(8 955 185)"')])
# 3 타임라인
b = [f'<path d="M-135 {y}H{x}l40 40H1215" stroke="#1f6a72" stroke-width="5" fill="none"/>' for y, x in [(70, 200), (130, 130), (200, 250), (270, 100)]]
save('chip.svg', 430, ('#10363d', '#081b1f'), b + [chip(420, 70, 240)])
# 4 입장
b = [P('M90 60h400a24 24 0 0 1 24 24v170a24 24 0 0 1 -24 24H230l-60 62v-62H90a24 24 0 0 1 -24 -24V84a24 24 0 0 1 24 -24z', K), P('M600 110h390a24 24 0 0 1 24 24v150a24 24 0 0 1 -24 24h-70v58l-58 -58H600a24 24 0 0 1 -24 -24V134a24 24 0 0 1 24 -24z', '#f1ece2')]
b += [R(110, 110+i*44, w, 16, '#0f5c62', 'rx="8"') for i, w in enumerate((350, 300, 220))] + [R(620, 158+i*42, w, 16, '#8a8d90', 'rx="8"') for i, w in enumerate((340, 280, 180))]
save('talk.svg', 430, ('#143f47', '#0a2226'), b)
# 5 의회
b = [R(537, 30, 6, 40, '#f1ece2'), P('M510 92a30 30 0 0 1 60 0z', '#f1ece2'), R(505, 92, 70, 36, '#d8d2c4'), P('M420 230a120 104 0 0 1 240 0z', '#f1ece2'), R(405, 228, 270, 52, '#d8d2c4')]
b += [R(418+i*31, 232, 12, 46, '#8fa3a8') for i in range(9)]
b += [R(60, 300, 960, 150, '#e4dfd2'), P('M390 306L540 262L690 306Z', '#f1ece2')] + [R(84+i*46, 318, 20, 130, '#9aa9ac') for i in range(20)]
save('capitol.svg', 430, ('#1d5660', '#0c2a30'), b)
