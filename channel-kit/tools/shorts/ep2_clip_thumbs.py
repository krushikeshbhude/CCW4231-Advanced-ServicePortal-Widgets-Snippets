"""Cover thumbnails (1080x1920, PPT style) for the Ep 1 and Ep 2 clip Shorts (renders those whose MP4 is in <shorts_out_dir>).

Usage: python ep2_clip_thumbs.py <kit> <shorts_out_dir>
Grabs a screen frame from each rendered Short (screen area y=400..1480), zooms the key region,
and lays it under a big hook. Key text stays in the centre 1080x1350 so the feed crop keeps it.
"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KIT, OUT = sys.argv[1], sys.argv[2]
NAVY, GREEN, AMBER, GREY, LIGHT = (30, 39, 97), (78, 158, 95), (245, 197, 24), (90, 96, 110), (229, 231, 235)
FONT = '/usr/share/fonts/truetype/crosextra/Carlito-'
def f(size, w='Bold'): return ImageFont.truetype(FONT + w + '.ttf', size)

THUMBS = {
    'short1_awaiting_acceptance': dict(
        t=31, box=(470, 450, 1080, 630),          # case options dropdown (in 1080x1080 screen area)
        lines=[('Approved...', NAVY, None), ("but the case", NAVY, None), ("WON'T CLOSE?", NAVY, AMBER)],
        pill='1 case option fixes it'),
    'short2_flow_executions': dict(
        t=26, box=(0, 110, 1080, 280),            # executions list with Source record column
        lines=[('Which flow run', NAVY, None), ('belongs to', NAVY, None), ('THIS case?', NAVY, AMBER)],
        pill='Executions + Source record'),
    'short3_record_producer_mapping': dict(
        t=26, box=(0, 40, 720, 140),              # record producer script line
        lines=[('Variable', NAVY, None), ('NOT reaching', NAVY, AMBER), ('the HR case?', NAVY, None)],
        pill='2 fixes, 1 line of script',
        code='current.opened_for =\n  producer.subject_person;'),
    'short4_trigger_condition': dict(
        t=36.5, box=(0, 180, 1080, 470),          # trigger: table + "HR service is leave" condition
        lines=[('Flow firing for', NAVY, None), ('EVERY', NAVY, AMBER), ('HR case?', NAVY, None)],
        pill='Add 1 trigger condition'),
    'short5_impersonate_approver': dict(
        t=13, box=(140, 250, 950, 720),           # impersonate user dialog
        lines=[('Test it as the', NAVY, None), ('REAL', NAVY, AMBER), ('approver', NAVY, None)],
        pill='Impersonate, then approve'),
    # Ep 2 voice-9 Shorts A-C (ep2_shorts.py)
    'hrsd_ep2_shortA_no_manager_guard': dict(
        t=3.5, box=(60, 100, 1020, 740),          # approval card: approver (empty), still waiting
        lines=[('Approval', NAVY, None), ('STUCK', NAVY, AMBER), ('forever?', NAVY, None)],
        pill='Add a no-manager guard'),
    'hrsd_ep2_shortB_manager_approval_rejection_rule': dict(
        t=10, box=(40, 40, 1060, 470),            # Ask for Approval: Requested for > Manager pill
        lines=[("Don't", NAVY, None), ('HARD-CODE', NAVY, AMBER), ('the approver', NAVY, None)],
        pill='Use the Manager pill'),
    'hrsd_ep2_shortC_hrsd_requests_hris_records': dict(
        t=4, box=(40, 40, 1040, 720),             # HRSD vs HRIS cards
        lines=[('HRSD is NOT', NAVY, None), ('your leave system', NAVY, None), ('of record', NAVY, AMBER)],
        pill='HRSD requests, HRIS records'),
    # Ep 1.1 / 1.2 clip Shorts (ep1_clip_shorts.py)
    'ep11_hr_case_model': dict(
        t=40, box=(150, 40, 930, 1000),           # full model diagram
        lines=[('HR service', NAVY, None), ('vs RECORD', NAVY, AMBER), ('producer?', NAVY, None)],
        pill='The HRSD model in 40 s', w=540),
    'ep11_autopopulate_demo': dict(
        t=27, box=(0, 180, 1080, 560),            # form: Manager + Location filled, Employee type empty
        lines=[('Auto-populate', NAVY, None), ('NO script', NAVY, AMBER), ('needed', NAVY, None)],
        pill='Manager + Location in 2 clicks'),
    'ep12_console_typo': dict(
        t=20, box=(0, 150, 1080, 450),            # console: ReferenceError pareseInt is not defined
        lines=[('Client script', NAVY, None), ('BROKEN?', NAVY, AMBER), ('Check this', NAVY, None)],
        pill='The browser console'),
}

def grab(name, t):
    png = os.path.join(OUT, f'_{name}_thumbsrc.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', os.path.join(OUT, name + '.mp4'),
                    '-frames:v', '1', '-vf', 'crop=1080:1080:0:400', png], check=True)
    return Image.open(png).convert('RGB')

def card(img, w):
    h = round(img.height * w / img.width)
    return img.resize((w, h), Image.LANCZOS)

def make(name, c):
    W, H = 1080, 1920
    page = Image.new('RGB', (W, H), 'white'); dp = ImageDraw.Draw(page)
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    dp.rectangle([940, 60, 980, 100], fill=AMBER); dp.rectangle([992, 60, 1032, 100], fill=GREEN)
    dp.text((60, 66), 'HRSD · LEAVE REQUEST SERIES', font=f(34), fill=GREY)
    # body is drawn from y=0, then centred between the label and the logo
    y = 10
    for txt, col, hl in c['lines']:
        fn = f(132)
        tw = d.textlength(txt, font=fn)
        x = (W - tw) / 2
        if hl:
            d.rounded_rectangle([x - 24, y - 6, x + tw + 24, y + 150], radius=18, fill=hl)
        d.text((x, y), txt, font=fn, fill=col)
        y += 160
    d.rectangle([390, y + 20, 540, y + 32], fill=GREEN); d.rectangle([540, y + 20, 690, y + 32], fill=AMBER)
    y += 80
    # screenshot card
    shot = card(grab(name, c['t']).crop(c['box']), c.get('w', 960))
    if c.get('code'):
        cw = Image.new('RGB', (960, 300), (250, 246, 225)); cd = ImageDraw.Draw(cw)
        cd.multiline_text((40, 50), c['code'], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 56),
                          fill=NAVY, spacing=30)
        shot = cw
    x0 = (W - shot.width) // 2
    sh = Image.new('RGBA', (shot.width + 60, shot.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 30, shot.width + 30, shot.height + 30], radius=20, fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(sh, (x0 - 22, y - 18), sh)
    im.paste(shot, (x0, y))
    d.rounded_rectangle([x0 - 6, y - 6, x0 + shot.width + 6, y + shot.height + 6], radius=14, outline=AMBER, width=8)
    y += shot.height + 70
    # answer pill
    fn = f(58); tw = d.textlength(c['pill'], font=fn)
    d.rounded_rectangle([(W - tw) / 2 - 40, y, (W + tw) / 2 + 40, y + 100], radius=50, fill=GREEN)
    d.text((W / 2, y + 50), c['pill'], font=fn, fill='white', anchor='mm')
    body_h = y + 110
    top = 150 + (1580 - 150 - body_h) // 2
    page.paste(im.crop((0, 0, W, body_h)), (0, top))
    im = page
    # logo
    logo = Image.open(os.path.join(KIT, 'brand/logo.png')).convert('RGBA')
    logo = logo.resize((360, round(logo.height * 360 / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - 360) // 2, H - logo.height - 90), logo)
    out = os.path.join(OUT, name + '_thumb.jpg')
    im.save(out, quality=92); print(out, top, body_h)

for n, c in THUMBS.items():
    if os.path.exists(os.path.join(OUT, n + '.mp4')):
        make(n, c)
