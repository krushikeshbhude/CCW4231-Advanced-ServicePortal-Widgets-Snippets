"""Explainer E1 thumbnail, 1280x720, PPT style, no face. Usage: python e1_thumb.py OUT_DIR"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iq1_thumb import base, f, NAVY, GREEN, AMBER, INK, RED, WHITE, DJ

def T(out):
    im, d = base()
    d.rounded_rectangle([40, 40, 470, 104], 12, fill=GREEN)
    d.text((255, 72), "SERVICENOW AI 2027", font=f(38), fill=WHITE, anchor="mm")
    d.text((40, 130), "NOW ASSIST", font=f(96), fill=(150, 156, 170))
    w = d.textlength("NOW ASSIST", font=f(96))
    d.line([40, 190, 40 + w, 190], fill=RED, width=10)
    d.text((40, 236), "is now", font=f(64), fill=INK)
    d.text((40, 300), "OTTO", font=f(210), fill=NAVY)
    d.rounded_rectangle([40, 540, 900, 610], 12, fill=AMBER)
    d.text((60, 547), "AI Agents · Agent Studio · Licence", font=f(50), fill=NAVY)
    for i, (t, c) in enumerate([("Skill", GREEN), ("Agent", NAVY), ("Workflow", NAVY), ("Specialist", AMBER)]):
        y = 140 + i * 96
        d.rounded_rectangle([900, y, 1230, y + 76], 14, fill=WHITE, outline=c, width=6)
        d.text((1065, y + 38), t, font=f(44), fill=NAVY, anchor="mm")
    im.convert("RGB").save(os.path.join(out, "E1_thumbnail.jpg"), quality=92)

if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True); T(sys.argv[1]); print("ok")
