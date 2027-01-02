# 실행: python3 art/photo.py <원본.jpg> → art/cover.jpg (1350x1350). 인물은 크기만 줄이고, 양옆 배경만 늘린다
import os, sys
from PIL import Image, ImageFilter, ImageChops
D = os.path.dirname(os.path.abspath(__file__))
im = Image.open(sys.argv[1]).convert('RGB'); k = .68
w, h = round(im.width*k), 1350 
im = im.resize((w, round(im.height*k)), Image.LANCZOS)
out = Image.new('RGB', (1350, 1350)); x = (1350-w)//2 + 10
H = im.height
def side(box, width):  # 가장자리 띠를 세로로만 부드럽게 해 옆으로 늘린다
    s = im.crop(box).resize((1, H), Image.BOX).resize((40, H)).filter(ImageFilter.GaussianBlur(6)).resize((width, H))
    n = Image.effect_noise((width, H), 4).convert('RGB')
    return ImageChops.add(s, n, 1, -128)
out.paste(side((0, 0, 10, H), x+60), (0, 0)); out.paste(side((w-10, 0, w, H), 1350-x-w+60), (x+w-60, 0))
m = Image.new('L', (w, H), 255); g = Image.linear_gradient('L').rotate(90).resize((60, H))
m.paste(g, (0, 0)); m.paste(g.transpose(Image.FLIP_LEFT_RIGHT), (w-60, 0))
out.paste(im, (x, 0), m); out.save(os.path.join(D, 'cover.jpg'), quality=93)
