#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 겨울 전기요금 계산기"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

def f(size):
    return ImageFont.truetype(FONT, size)

def bold_text(d, xy, text, font, fill, anchor="la", sw=2):
    d.text(xy, text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)

img = Image.new("RGB", (W, H), "#0d2a4a")
d = ImageDraw.Draw(img)

top, bot = (13, 42, 74), (27, 96, 153)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 오른쪽 위 따뜻한 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(360, 0, -6):
    a = int(26 * (1 - r / 360))
    gd.ellipse([W - 150 - r, -170 - r, W - 150 + r, -170 + r], fill=(255, 176, 32, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(7)
for _ in range(90):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(20, 70)))

# 상단 배지 (번개 아이콘은 직접 그린다)
bx, by, bw, bh = 80, 62, 520, 56
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=28, fill=(255, 255, 255))
ix, iy = bx + 30, by + 13
d.polygon([(ix + 16, iy), (ix + 2, iy + 20), (ix + 11, iy + 20),
           (ix + 7, iy + 32), (ix + 21, iy + 12), (ix + 12, iy + 12)],
          fill="#f4820b")
d.text((bx + 66, by + bh / 2), "2026년 한전 주택용 저압 기준", font=f(25),
       fill="#155e9c", anchor="lm")

# 제목
bold_text(d, (78, 150), "겨울 전기요금 계산기", f(92), "#ffffff", sw=2)
d.text((80, 272), "보조난방 가전, 한 달에 얼마나 더 나올까?", font=f(38), fill="#c8dcf0")

# 하단 결과 카드
cx, cy, cw, ch = 80, 352, 1040, 168
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, fill=(255, 255, 255, 26))
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, outline=(255, 255, 255, 60), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

d.text((cx + 40, cy + 26), "가전 추가 후 늘어나는 전기요금 (예시)", font=f(26), fill="#a9c4dd")
bold_text(d, (cx + 38, cy + 68), "+ 22,930원", f(70), "#ffcf7a", sw=1)
d.text((cx + 400, cy + 84), "미니 PTC 온풍기 500W", font=f(28), fill="#e3eefa")
d.text((cx + 400, cy + 122), "하루 4시간 · 30일 · 2단계에서 3단계로", font=f(26), fill="#b9d2ea")

# 하단 브랜드
d.text((80, 566), "스마트픽 생활연구소  ·  blog.naver.com/smartpickkr", font=f(24), fill="#8fb0cd")

img.save("/workspace/work/electric-calc/og.png", "PNG", optimize=True)
print("saved", img.size)
