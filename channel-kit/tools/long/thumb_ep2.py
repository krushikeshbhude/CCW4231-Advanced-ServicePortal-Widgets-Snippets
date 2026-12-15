"""Ep 2 thumbnails, 1280x720, PPT style. Two options: A (flow screenshot) and B (two systems)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

NAVY, GREEN, AMBER, GREY, INK = (30, 39, 97), (78, 158, 95), (245, 197, 24), (229, 231, 235), (26, 26, 26)
FB = '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'
DJ = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
LOGO = '/home/user/CCW4231-Advanced-ServicePortal-Widgets-Snippets/channel-kit/brand/logo.png'
f = lambda s, p=FB: ImageFont.truetype(p, s)

def base():
    im = Image.new('RGBA', (1280, 720), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([1188, 26, 1214, 52], fill=AMBER); d.rectangle([1224, 26, 1250, 52], fill=GREEN)
    lg = Image.open(LOGO).convert('RGBA'); lg = lg.resize((230, int(lg.height * 230 / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, (40, 30))
    return im, d

def card(im, src, box, dest, w, border=NAVY):
    c = Image.open(src).convert('RGBA').crop(box)
    c = c.resize((w, int(c.height * w / c.width)), Image.LANCZOS)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([dest[0] + 10, dest[1] + 14, dest[0] + c.width + 10, dest[1] + c.height + 14], 18, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 16, fill=255)
    im.paste(c, dest, m)
    ImageDraw.Draw(im).rounded_rectangle([dest[0], dest[1], dest[0] + c.width, dest[1] + c.height], 16, outline=border, width=6)
    return c.size

def title(d, y, lines):
    for txt, size, col in lines:
        d.text((44, y), txt, font=f(size), fill=col); y += int(size * 1.02)
    return y

# ---------- A: flow screenshot ----------
im, d = base()
d.rounded_rectangle([44, 128, 300, 176], 10, fill=GREEN)
d.text((172, 152), 'HRSD SERIES', font=f(30), fill='white', anchor='mm')
def fit(txt, maxw, start):
    s = start
    while d.textlength(txt, font=f(s)) > maxw: s -= 2
    return s
s1 = fit('LEAVE REQUEST', 510, 110)
d.text((44, 196), 'LEAVE REQUEST', font=f(s1), fill=NAVY)
d.text((44, 196 + int(s1 * 1.0)), 'EPISODE 2', font=f(s1), fill=GREEN)
y = 196 + int(s1 * 2.08)
s2 = fit('Manager Approval · Flow Designer', 500, 44)
d.rectangle([44, y, 44 + d.textlength('Manager Approval · Flow Designer', font=f(s2)) + 28, y + int(s2 * 1.6)], fill=AMBER)
d.text((58, y + int(s2 * 0.8)), 'Manager Approval · Flow Designer', font=f(s2), fill=INK, anchor='lm')
d.text((46, y + int(s2 * 1.6) + 22), 'Approve · Reject · No-manager guard', font=f(32), fill=(75, 85, 99))
# flow card (4K source coords)
card(im, 'f1250.png', (230, 440, 1560, 1540), (590, 120), 640)
# approve button sticker
card(im, 'f1783.png', (2640, 1220, 3140, 1370), (900, 560), 300, border=GREEN)
d = ImageDraw.Draw(im)
d.ellipse([1150, 520, 1236, 606], fill=GREEN); d.text((1193, 563), '✓', font=f(56, DJ), fill='white', anchor='mm')
im.convert('RGB').save('thumbnail_ep2_A.jpg', quality=92)

# ---------- B: two systems ----------
im, d = base()
d.rounded_rectangle([44, 128, 300, 176], 10, fill=GREEN)
d.text((172, 152), 'HRSD · EPISODE 2', font=f(30), fill='white', anchor='mm')
title(d, 200, [('LEAVE APPROVAL', 92, NAVY), ('+ HR HANDOFF', 92, NAVY)])
bx = [(60, 470, 420, 640, NAVY, 'HRSD', 'Request + approval'),
      (860, 470, 1220, 640, GREEN, 'HRIS', 'Workday / SAP')]
for x0, y0, x1, y1, col, a, b in bx:
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=col)
    d.text(((x0 + x1) / 2, y0 + 62), a, font=f(76), fill='white', anchor='mm')
    d.text(((x0 + x1) / 2, y0 + 128), b, font=f(34), fill='white', anchor='mm')
d.line([440, 555, 820, 555], fill=AMBER, width=14)
d.polygon([(842, 555), (806, 531), (806, 579)], fill=AMBER)
d.rounded_rectangle([482, 496, 780, 542], 10, fill='white', outline=AMBER, width=4)
d.text((631, 519), 'MANAGER APPROVES', font=f(28), fill=INK, anchor='mm')
d.text((631, 600), 'by hand today · REST in Ep 3', font=f(28), fill=(75, 85, 99), anchor='mm')
card(im, 'f1783.png', (2640, 1220, 3140, 1370), (880, 200), 330, border=GREEN)
im.convert('RGB').save('thumbnail_ep2_B.jpg', quality=92)
print('ok')
