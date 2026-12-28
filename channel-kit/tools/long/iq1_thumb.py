"""Interview #1 thumbnails, 1280x720, PPT style, no face. A = big "15" + mock form; B = "CLIENT SCRIPT vs UI POLICY".
Usage: python iq1_thumb.py SCENES_DIR OUT_DIR   (SCENES_DIR = iq1_slides.py output, uses s03c.png)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

NAVY, GREEN, AMBER, INK, RED, WHITE = (30, 39, 97), (78, 158, 95), (245, 197, 24), (17, 24, 39), (200, 45, 60), (255, 255, 255)
FB = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "logo.png")
f = lambda s, p=FB: ImageFont.truetype(p, s)

def base():
    im = Image.new("RGBA", (1280, 720), WHITE + (255,))
    d = ImageDraw.Draw(im)
    d.rectangle([1188, 26, 1214, 52], fill=AMBER); d.rectangle([1224, 26, 1250, 52], fill=GREEN)
    lg = Image.open(LOGO).convert("RGBA"); lg = lg.resize((220, int(lg.height * 220 / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, (40, 640 - lg.height // 2 + 20))
    return im, d

def shot(im, src, box, dest, w, border=NAVY):
    c = Image.open(src).convert("RGBA").crop(box)
    c = c.resize((w, int(c.height * w / c.width)), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([dest[0] + 10, dest[1] + 14, dest[0] + c.width + 10, dest[1] + c.height + 14], 18, fill=(0, 0, 0, 80))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 16, fill=255)
    im.paste(c, dest, m)
    ImageDraw.Draw(im).rounded_rectangle([dest[0], dest[1], dest[0] + c.width, dest[1] + c.height], 16, outline=border, width=6)
    return c.size

def pill(d, x, y, t, bg, fg=WHITE, size=34):
    w = d.textlength(t, font=f(size)); d.rounded_rectangle([x, y, x + w + 40, y + size + 22], 12, fill=bg)
    d.text((x + 20, y + 9), t, font=f(size), fill=fg); return w + 40

def A(sdir, out):
    im, d = base()
    d.text((40, 40), "15", font=f(250), fill=GREEN)
    d.text((44, 290), "INTERVIEW", font=f(104), fill=NAVY)
    d.text((44, 390), "QUESTIONS", font=f(104), fill=NAVY)
    d.rounded_rectangle([40, 506, 640, 576], 12, fill=AMBER)
    d.text((60, 514), "Client Scripts & UI Policies", font=f(46), fill=NAVY)
    shot(im, os.path.join(sdir, "s03c.png"), (86, 280, 930, 740), (690, 150), 540)
    d.rounded_rectangle([760, 520, 1160, 606], 14, fill=RED)
    d.text((960, 563), "WHO WINS?", font=f(60), fill=WHITE, anchor="mm")
    im.convert("RGB").save(os.path.join(out, "Interview01_thumbnail_A.jpg"), quality=92)

def B(sdir, out):
    im, d = base()
    pill(d, 44, 60, "15 INTERVIEW QUESTIONS", GREEN, size=38)
    d.text((44, 150), "CLIENT SCRIPT", font=f(124), fill=NAVY)
    d.text((44, 282), "vs", font=f(84), fill=INK)
    d.text((44, 370), "UI POLICY", font=f(150), fill=NAVY)
    d.rounded_rectangle([44, 546, 760, 612], 12, fill=AMBER)
    d.text((64, 553), "Which one runs first?", font=f(48), fill=NAVY)
    d.text((1080, 330), "★", font=f(300, DJ), fill=RED, anchor="mm")
    d.text((1080, 520), "mandatory?", font=f(48), fill=RED, anchor="mm")
    im.convert("RGB").save(os.path.join(out, "Interview01_thumbnail_B.jpg"), quality=92)

if __name__ == "__main__":
    sdir, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    A(sdir, out); B(sdir, out); print("ok")
