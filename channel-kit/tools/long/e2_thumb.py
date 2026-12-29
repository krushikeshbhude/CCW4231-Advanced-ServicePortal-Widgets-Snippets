"""Explainer E2 thumbnail, 1280x720, PPT style, no face. Usage: python e2_thumb.py OUT_DIR"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iq1_thumb import base, f, NAVY, GREEN, AMBER, INK, RED, WHITE

def T(out):
    im, d = base()
    d.rounded_rectangle([40, 40, 560, 104], 12, fill=GREEN)
    d.text((300, 72), "SERVICENOW BRAZIL 2027", font=f(38), fill=WHITE, anchor="mm")
    d.text((40, 130), "BASIC AUTH", font=f(120), fill=NAVY)
    d.rounded_rectangle([40, 280, 520, 350], 12, fill=RED)
    d.text((280, 315), "ON ITS WAY OUT", font=f(46), fill=WHITE, anchor="mm")
    d.text((40, 380), "→ OAuth 2.0", font=f(92), fill=GREEN)
    d.rounded_rectangle([40, 540, 860, 610], 12, fill=AMBER)
    d.text((60, 547), "What changes for devs & admins", font=f(50), fill=NAVY)
    for i, (t, c) in enumerate([("Security", RED), ("IDE", NAVY), ("Sandboxes", NAVY), ("Next Exp.", GREEN)]):
        y = 140 + i * 96
        d.rounded_rectangle([900, y, 1230, y + 76], 14, fill=WHITE, outline=c, width=6)
        d.text((1065, y + 38), t, font=f(44), fill=NAVY, anchor="mm")
    im.convert("RGB").save(os.path.join(out, "E2_thumbnail.jpg"), quality=92)

if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True); T(sys.argv[1]); print("ok")
