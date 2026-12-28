"""Interview video #1 graphics: '15 ServiceNow Client Script & UI Policy Interview Questions'.
16:9, KB's PPT style (white, navy/green/amber, Carlito). Renders one PNG per scene.
Usage: python iq1_slides.py OUTDIR [scene_key ...]   (no keys = all)   -> also writes OUTDIR/contact.jpg
Scenes are grouped per voice-over block (s01..s18); timing to the audio happens at assembly."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import snlib as S

W, H = 1920, 1080
NAVY, GREEN, AMBER = (30, 39, 97), (78, 158, 95), (245, 197, 24)
DAMBER = (214, 160, 20)
LIGHT, GREYT, INK, WHITE, BG = (229, 231, 235), (107, 114, 128), (17, 24, 39), (255, 255, 255), (255, 255, 255)
RED, PALE_RED, PALE_GREEN, PALE_AMBER, CODEBG = (200, 45, 60), (253, 236, 238), (234, 246, 237), (254, 246, 214), (246, 247, 251)
FD = "/usr/share/fonts/truetype/crosextra/"
FONTS = {"b": FD + "Carlito-Bold.ttf", "r": FD + "Carlito-Regular.ttf", "i": FD + "Carlito-Italic.ttf",
         "bi": FD + "Carlito-BoldItalic.ttf", "m": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
         "mb": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", "sym": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"}
def F(size, k="b"): return ImageFont.truetype(FONTS[k], int(size))
SYMS = "✓✗★⚠→▾"
def runs(t):
    out, cur, sym = [], "", None
    for ch in t:
        is_s = ch in SYMS
        if sym is None or is_s == sym: cur += ch
        else: out.append((cur, sym)); cur = ch
        sym = is_s
    if cur: out.append((cur, sym))
    return out
def tlen(d, t, size, k="b"):
    return sum(d.textlength(r, font=F(size * 0.9, "sym") if s_ else F(size, k)) for r, s_ in runs(t))
def put(d, xy, t, size, fill, k="b"):
    x, y = xy
    for r, s_ in runs(t):
        f = F(size * 0.9, "sym") if s_ else F(size, k)
        d.text((x, y + (size * 0.12 if s_ else 0)), r, font=f, fill=fill); x += d.textlength(r, font=f)
def symf(t, size, k="b"): return F(size * 0.9, "sym") if any(c in t for c in "✓✗★⚠→") else F(size, k)

ILL = "Illustrative mock-up, not a live instance"

# ---------- base ----------
def base(title=None, sub=None, foot=None):
    if title and "→" in title: raise ValueError("arrow glyph not in Carlito: " + title)
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle([W - 108, 22, W - 78, 52], fill=AMBER); d.rectangle([W - 64, 22, W - 34, 52], fill=GREEN)
    d.rectangle([28, H - 52, 58, H - 22], fill=NAVY)
    img.alpha_composite(S.logo(190), (86, H - 72))
    if title: d.text((86, 70), title, font=F(84), fill=INK)
    if sub: d.text((88, 178), sub, font=F(38, "i"), fill=GREYT)
    if foot: d.text((W - 86 - d.textlength(foot, font=F(26, "i")), H - 50), foot, font=F(26, "i"), fill=GREYT)
    return img, d

def card(img, box, r=18, fill=WHITE, border=LIGHT, w=3, shadow=True):
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        x0, y0, x1, y1 = box
        ImageDraw.Draw(sh).rounded_rectangle([x0 + 3, y0 + 8, x1 + 3, y1 + 8], r, fill=(30, 39, 97, 28))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).rounded_rectangle(box, r, fill=fill, outline=border, width=w)

def chip(d, x, y, t, col, size=30, fg=WHITE):
    w = tlen(d, t, size)
    d.rounded_rectangle([x, y, x + w + 36, y + size + 20], 10, fill=col)
    put(d, (x + 18, y + 8), t, size, fg)
    return w + 36

def wrap(d, t, f, maxw):
    out, line = [], ""
    for word in t.split():
        test = (line + " " + word).strip()
        if d.textlength(test, font=f) <= maxw: line = test
        else: out.append(line); line = word
    out.append(line); return out

def rows(img, d, y0, items, h=110, gap=26, x0=86, x1=W - 86, size=40):
    """PPT-style rows: coloured left bar, optional number badge, text, right-side italic note."""
    y = y0
    for it in items:
        num, txt, note, col = it
        card(img, [x0, y, x1, y + h], r=8)
        d.rectangle([x0, y, x0 + 22, y + h], fill=col)
        tx = x0 + 60
        if num:
            cx, cy = x0 + 100, y + h // 2
            d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=NAVY)
            fw = d.textlength(num, font=F(44)); d.text((cx - fw / 2, cy - 27), num, font=F(44), fill=WHITE)
            tx = x0 + 170
        put(d, (tx, y + h / 2 - size * 0.62), txt, size, INK)
        if note:
            f = F(32, "bi"); d.text((x1 - 30 - d.textlength(note, font=f), y + h / 2 - 20), note, font=f, fill=col if col != LIGHT else GREYT)
        y += h + gap
    return y

def code(img, d, box, lines, hl=(), title=None, size=34, hl_col=PALE_AMBER, bad=(), good=()):
    x0, y0, x1, y1 = box
    card(img, box, r=14, fill=CODEBG)
    ty = y0 + 26
    if title:
        d.text((x0 + 30, y0 + 18), title, font=F(30, "bi"), fill=GREYT); ty = y0 + 70
    lh = size * 1.45
    for i, ln in enumerate(lines):
        y = ty + i * lh
        if i in hl or i in bad or i in good:
            c = PALE_RED if i in bad else PALE_GREEN if i in good else hl_col
            d.rectangle([x0 + 12, y - 6, x1 - 12, y + lh - 10], fill=c)
            d.rectangle([x0 + 12, y - 6, x0 + 20, y + lh - 10], fill=RED if i in bad else GREEN if i in good else AMBER)
        col = GREYT if ln.strip().startswith("//") else NAVY
        d.text((x0 + 40, y), ln, font=F(size, "m"), fill=col)

def center(d, y, t, size, col=INK, k="b"):
    w = tlen(d, t, size, k); put(d, ((W - w) / 2, y), t, size, col, k)

def tile(img, d, box, head, body, col, head_size=46, body_size=38):
    x0, y0, x1, y1 = box
    card(img, box, r=14)
    d.rectangle([x0, y0, x1, y0 + 12], fill=col)
    put(d, (x0 + 30, y0 + 36), head, head_size, col if col != AMBER else DAMBER)
    yy = y0 + 36 + head_size * 1.5
    for ln in body:
        for w_ in wrap(d, ln, F(body_size, "r"), x1 - x0 - 60):
            d.text((x0 + 30, yy), w_, font=F(body_size, "r"), fill=INK); yy += body_size * 1.35
        yy += 8

def tip(img, d, text, y=880, col=GREEN, label="INTERVIEW TIP"):
    card(img, [86, y, W - 86, y + 110], r=12, fill=PALE_GREEN if col == GREEN else PALE_AMBER, border=col)
    w = chip(d, 116, y + 30, label, col, 28, WHITE if col == GREEN else NAVY)
    lines = wrap(d, text, F(36, "b"), W - 86 - 160 - w)
    for i, ln in enumerate(lines[:2]):
        d.text((116 + w + 30, y + (36 if len(lines) == 1 else 16) + i * 42), ln, font=F(36, "b"), fill=NAVY)

# ---------- mock form (illustrative) ----------
def form(img, d, box, title, fields, msg=None):
    """fields: (label, value, flags) flags: set of 'star','ring','err:<text>','info:<text>','ro','select'"""
    x0, y0, x1, y1 = box
    card(img, box, r=10)
    d.rounded_rectangle([x0, y0, x1, y0 + 70], 10, fill=NAVY); d.rectangle([x0, y0 + 40, x1, y0 + 70], fill=NAVY)
    d.text((x0 + 28, y0 + 16), title, font=F(36), fill=WHITE)
    bx = x1 - 170; d.rounded_rectangle([bx, y0 + 14, bx + 140, y0 + 56], 8, fill=GREEN); d.text((bx + 26, y0 + 20), "Submit", font=F(30), fill=WHITE)
    y = y0 + 96
    if msg:
        kind, t = msg
        c, b = (PALE_RED, RED) if kind == "err" else (PALE_GREEN, GREEN)
        d.rectangle([x0 + 24, y, x1 - 24, y + 56], fill=c, outline=b, width=2); d.text((x0 + 44, y + 12), t, font=F(30, "b"), fill=INK); y += 76
    for lab, val, fl in fields:
        lx, vx = x0 + 40, x0 + 360
        if "star" in fl: d.text((lx - 26, y + 6), "*", font=F(48), fill=RED)
        d.text((lx, y + 12), lab, font=F(32, "r"), fill=GREYT)
        border = AMBER if "ring" in fl else LIGHT
        d.rounded_rectangle([vx, y, x1 - 40, y + 62], 6, fill=(243, 244, 246) if "ro" in fl else WHITE, outline=border, width=5 if "ring" in fl else 2)
        d.text((vx + 18, y + 14), val, font=F(32, "r"), fill=INK)
        if "select" in fl: d.text((x1 - 80, y + 10), "▾", font=F(36, "sym"), fill=GREYT)
        y += 80
        for f_ in fl:
            if f_.startswith("err:") or f_.startswith("info:"):
                k, t = f_.split(":", 1); c = RED if k == "err" else NAVY
                d.rectangle([vx, y - 14, x1 - 40, y + 34], fill=PALE_RED if k == "err" else (232, 236, 250)); d.text((vx + 14, y - 8), t, font=F(28, "b"), fill=c); y += 50
    d.text((x0 + 24, y1 - 40), ILL, font=F(22, "i"), fill=GREYT)

# ---------- scene builders ----------
def qcard(n, q, sub=None):
    img, d = base()
    d.text((86, 300), f"QUESTION {n}", font=F(46), fill=GREEN)
    d.rectangle([86, 368, 86 + 120, 376], fill=GREEN); d.rectangle([214, 368, 214 + 90, 376], fill=AMBER)
    lines = wrap(d, q, F(92), W - 260)
    for i, ln in enumerate(lines): d.text((86, 410 + i * 112), ln, font=F(92), fill=INK)
    if sub: d.text((90, 430 + len(lines) * 112), sub, font=F(40, "i"), fill=GREYT)
    d.text((W - 86 - d.textlength(f"{n} / 15", font=F(40)), 90), f"{n} / 15", font=F(40), fill=GREYT)
    return img

def answer(title, sub, lines, col=NAVY):
    img, d = base(title, sub)
    y = 300
    for ln in lines:
        for w_ in wrap(d, ln, F(52), W - 240):
            d.text((120, y), w_, font=F(52), fill=INK); y += 68
        y += 30
    d.rectangle([86, 300, 96, y - 30], fill=col)
    return img

SC = {}
def sc(key):
    def deco(fn): SC[key] = fn; return fn
    return deco

# s01 cold open
@sc("s01a")
def _():
    img, d = base()
    center(d, 250, "15", 260, GREEN)
    center(d, 540, "INTERVIEW QUESTIONS", 96, INK)
    center(d, 660, "Client Scripts & UI Policies", 60, NAVY, "i")
    w = chip(d, 0, -100, "SHOWN ON THE FORM, NOT JUST DEFINED", AMBER, 34, NAVY)
    chip(d, (W - w) / 2, 790, "SHOWN ON THE FORM, NOT JUST DEFINED", AMBER, 34, NAVY)
    return img
@sc("s01b")
def _():
    img, d = base("What you'll see", "every answer, on the form")
    for i, (h, b, c) in enumerate([("★ Mandatory star", ["Who wins: client script or UI policy?"], NAVY),
                                   ("✗ Blocked submit", ["The onSubmit check that stops a save"], RED),
                                   ("⚠ Console error", ["How to find a broken script in seconds"], DAMBER)]):
        tile(img, d, [86 + i * 590, 320, 86 + i * 590 + 550, 640], h, b, c, 50, 40)
    return img

# s02 intro
@sc("s02a")
def _():
    img, d = base("15 questions", "chapters in the description · jump to any question")
    qs = ["Which runs first?", "4 client script types", "if (isLoading) return", "Stop a submit", "g_form vs g_user",
          "g_scratchpad or GlideAjax", "Sync vs async GlideAjax", "GlideRecord on the client", "Reverse if false / On load",
          "Actions vs Run scripts", "UI policy vs Data policy", "Not running in the portal?", "Isolate script & DOM",
          "Debug a client script", "UI policy, script, or neither?"]
    for i, q in enumerate(qs):
        c, r = i // 5, i % 5
        x, y = 86 + c * 590, 280 + r * 132
        card(img, [x, y, x + 560, y + 108], r=10)
        d.rectangle([x, y, x + 14, y + 108], fill=AMBER if i == 14 else NAVY)
        d.text((x + 36, y + 30), f"{i + 1}", font=F(42), fill=GREEN)
        d.text((x + 100, y + 32), q, font=F(36), fill=INK)
    put(d, (W - 86 - tlen(d, "★ last one: most people get it wrong", 32), 960), "★ last one: most people get it wrong", 32, DAMBER)
    return img

# s03 Q1
@sc("s03a")
def _(): return qcard(1, "Client script or UI policy: which runs first, and who wins?")
@sc("s03b")
def _():
    img, d = base("Same field, two rules", "client script vs UI policy on Description", ILL)
    code(img, d, [86, 280, 920, 560], ["function onLoad() {", "  g_form.setMandatory(", "      'description', true);", "}"], hl=(1, 2), title="Client script · onLoad")
    code(img, d, [1000, 280, W - 86, 560], ["Condition:   (none)", "On load:     ✓", "Action:", "  Description  Mandatory = false"], hl=(3,), title="UI policy")
    rows(img, d, 640, [("1", "Form loads", "", LIGHT), ("2", "onLoad client scripts run", "first", NAVY), ("3", "UI policies run", "after", GREEN)], h=90, gap=18)
    return img
@sc("s03c")
def _():
    img, d = base("Result: the UI policy has the last word", "usually, so test it on your own instance")
    form(img, d, [86, 280, 930, 740], "Incident · after client script", [("Short description", "Printer not working", set()), ("Description", "", {"star", "ring"})])
    form(img, d, [990, 280, W - 86, 740], "Incident · after UI policy", [("Short description", "Printer not working", set()), ("Description", "", {"ring"})])
    put(d, (420, 760), "★ mandatory", 34, RED); d.text((1330, 760), "no star: optional", font=F(34), fill=GREEN)
    tip(img, d, "Never set the same field from both. UI policy for show, hide, mandatory, read-only.", y=850)
    return img

# s04 Q2
@sc("s04a")
def _(): return qcard(2, "What are the four client script types?")
@sc("s04b")
def _():
    img, d = base("The 4 client script types")
    for i, (h, b, c) in enumerate([("onLoad", ["When the form opens.", "Defaults, messages."], NAVY), ("onChange", ["When one field changes.", "React to the user."], NAVY),
                                   ("onSubmit", ["On save or submit.", "Last check before the server."], NAVY), ("onCellEdit", ["When a LIST cell is edited.", "Not the form: easy to forget."], DAMBER)]):
        tile(img, d, [86 + i * 445, 290, 86 + i * 445 + 415, 680], h, b, c, 48, 34)
    tip(img, d, "List edits skip the form, so form scripts and UI policies don't run there.", y=760)
    return img
@sc("s04c")
def _():
    img, d = base("onCellEdit", "a list edit, not a form", ILL)
    card(img, [86, 290, 900, 640], r=10)
    hd = ["Number", "State", "Priority"]
    for j, h in enumerate(hd): d.text((120 + j * 260, 310), h, font=F(32), fill=GREYT)
    for r_, rowv in enumerate([["INC0010001", "New", "3"], ["INC0010002", "In Progress", "2"], ["INC0010003", "New", "4"]]):
        y = 370 + r_ * 86
        d.line([(100, y - 12), (886, y - 12)], fill=LIGHT, width=2)
        for j, v in enumerate(rowv):
            if r_ == 1 and j == 1:
                d.rounded_rectangle([110 + j * 260, y - 4, 110 + j * 260 + 240, y + 56], 6, outline=AMBER, width=5, fill=WHITE)
            d.text((120 + j * 260, y + 8), v, font=F(32, "r"), fill=INK)
    code(img, d, [960, 290, W - 86, 640], ["function onCellEdit(sysIDs, table,", "    oldValues, newValue, callback) {", "  callback(true);  // false = cancel", "}"], hl=(2,), size=32)
    return img

# s05 Q3
@sc("s05a")
def _(): return qcard(3, "Why does onChange start with if (isLoading) return;?")
@sc("s05b")
def _():
    img, d = base("onChange also fires while the form loads")
    rows(img, d, 290, [("1", "Form opens", "", LIGHT), ("2", "Field gets its saved value", "", NAVY), ("3", "onChange fires, nobody touched anything", "isLoading = true", AMBER)], h=100, gap=22)
    code(img, d, [86, 690, W - 86, 1000], ["if (isLoading || newValue === '') {", "    return;   // skip load, skip cleared field", "}"], hl=(0,), size=38)
    return img
@sc("s05c")
def _():
    img, d = base("With and without the guard", foot=ILL)
    form(img, d, [86, 250, 930, 700], "Without the guard: on open", [("Category", "Network", {"select"})], msg=("info", "Category changed to network"))
    form(img, d, [990, 250, W - 86, 700], "With the guard: on open", [("Category", "Network", {"select"})])
    d.text((300, 720), "message on every open", font=F(34), fill=RED); d.text((1290, 720), "quiet until the user changes it", font=F(34), fill=GREEN)
    tip(img, d, "Say both parts: isLoading stops it on load, newValue === '' stops it when the field is cleared.", y=830)
    return img

# s06 Q4
@sc("s06a")
def _(): return qcard(4, "How do you stop a form from submitting?")
@sc("s06b")
def _():
    img, d = base("onSubmit: return false", foot=ILL)
    code(img, d, [86, 250, 1000, 700], ["function onSubmit() {", "  if (g_form.getValue('short_description')", "      == 'TEST') {", "    g_form.showFieldMsg('short_description',",
                                        "      'Write a real short description.',", "      'error');", "    return false;", "  }", "}"], hl=(6,), size=29)
    form(img, d, [1060, 250, W - 86, 700], "Incident", [("Short description", "TEST", {"ring", "err:Write a real short description."})])
    tip(img, d, "Usability check, not security: imports and APIs skip it. Must always hold? Add a server-side check.", y=800, col=AMBER, label="ALSO SAY")
    return img

# s07 Q5
@sc("s07a")
def _(): return qcard(5, "g_form vs g_user: what does each give you?")
@sc("s07b")
def _():
    img, d = base("g_form vs g_user")
    tile(img, d, [86, 280, 930, 640], "g_form = the form", ["getValue / setValue", "setMandatory · setReadOnly · setDisplay", "addInfoMessage · showFieldMsg"], NAVY)
    tile(img, d, [990, 280, W - 86, 640], "g_user = the person", ["firstName · userName · userID", "hasRole('itil')", "hasRoleExactly('itil')"], GREEN)
    code(img, d, [86, 690, W - 86, 860], ["g_user.hasRole('itil');         // admin: true for almost any role", "g_user.hasRoleExactly('itil');  // only if the user really has it"], hl=(1,), size=32)
    tip(img, d, "g_user is convenience, not security. Hiding a field doesn't protect data: ACLs do.", y=890, col=AMBER, label="ALSO SAY")
    return img

# s08 Q6
@sc("s08a")
def _(): return qcard(6, "Server data on a form: g_scratchpad or GlideAjax?")
@sc("s08b")
def _():
    img, d = base("Depends on WHEN you need it")
    tile(img, d, [86, 280, 930, 620], "At form load → g_scratchpad", ["Display business rule fills it on the server", "before the form is sent.", "onLoad just reads it. No extra call."], GREEN)
    tile(img, d, [990, 280, W - 86, 620], "After a change → GlideAjax", ["Client script calls a client-callable", "Script Include.", "Answer comes back in a callback."], NAVY)
    code(img, d, [86, 660, W - 86, 1000], ["// Display business rule (server)", "g_scratchpad.callerIsVip = current.caller_id.vip.toString();", "// onLoad client script",
                                          "if (g_scratchpad.callerIsVip == 'true') g_form.addInfoMessage('VIP caller');"], hl=(1, 3), size=31)
    return img
@sc("s08c")
def _():
    img, d = base("GlideAjax: from the Leave Request build", "HRSD series, Episode 1.2")
    code(img, d, [86, 280, W - 86, 640], ["// onChange on Requested For", "var ga = new GlideAjax('LeaveRequestHelper');", "ga.addParam('sysparm_name', 'getEmployeeType');",
                                          "ga.addParam('sysparm_user_id', newValue);", "ga.getXMLAnswer(function (answer) {", "    g_form.setValue('employee_type', answer);", "});"], hl=(4,), size=34)
    tip(img, d, "The wrong answer they listen for: GlideRecord in a client script (question 8).", y=720, col=AMBER, label="WATCH OUT")
    return img

# s09 Q7
@sc("s09a")
def _(): return qcard(7, "Synchronous vs asynchronous GlideAjax: why is sync a problem?")
@sc("s09b")
def _():
    img, d = base("getXMLAnswer vs getXMLWait")
    tile(img, d, [86, 280, 930, 640], "✓ Async: getXMLAnswer / getXML", ["Sends the request, user keeps working.", "Callback runs when the answer arrives."], GREEN)
    tile(img, d, [990, 280, W - 86, 640], "✗ Sync: getXMLWait", ["Browser frozen until the server answers.", "Slow server = frozen form."], RED)
    y = 690
    for t in ["✗ Not available in scoped applications", "✗ Not available in Service Portal"]:
        card(img, [990, y, W - 86, y + 80], r=10, fill=PALE_RED, border=RED); put(d, (1020, y + 20), t, 36, RED); y += 100
    d.text((86, 700), "Breaks the day you move the code", font=F(40), fill=INK); d.text((86, 752), "to a scoped app or the portal.", font=F(40), fill=INK)
    return img
@sc("s09c")
def _():
    img, d = base("And the onSubmit problem from Q4?", "you can't wait for the server there")
    rows(img, d, 300, [("1", "Check earlier, in onChange, and keep the result", "client", NAVY), ("2", "Or check on the server, in a business rule", "server: waiting is fine", GREEN)], h=120, gap=30)
    tip(img, d, "One sentence that shows experience: \"getXMLWait isn't available in scoped apps or Service Portal.\"", y=640)
    return img

# s10 Q8
@sc("s10a")
def _(): return qcard(8, "Why not use GlideRecord in a client script?")
@sc("s10b")
def _():
    img, d = base("GlideRecord on the client")
    tile(img, d, [86, 280, 930, 760], "✗ Avoid", ["Pulls whole records to the browser for one value", "Extra database calls from every user's browser", "Not supported in Service Portal or scoped apps"], RED, 46, 36)
    tile(img, d, [990, 280, W - 86, 760], "✓ Use instead", ["GlideAjax + a client-callable Script Include", "g_form.getReference(field, callback) for one simple reference field"], GREEN, 46, 36)
    tip(img, d, "Name the alternative straight away. That's the answer they want.", y=830)
    return img

# s11 Q9
@sc("s11a")
def _(): return qcard(9, "UI policy: what do \"Reverse if false\" and \"On load\" do?")
@sc("s11b")
def _():
    img, d = base("Reverse if false", "condition: Category is Network → Assignment group mandatory", ILL)
    form(img, d, [86, 250, 930, 620], "Category = Network", [("Category", "Network", {"select"}), ("Assignment group", "", {"star", "ring"})])
    form(img, d, [990, 250, W - 86, 620], "Changed to Software", [("Category", "Software", {"select"}), ("Assignment group", "", set())])
    put(d, (1000, 640), "Reverse if false ✓: star goes away", 34, GREEN)
    d.text((1000, 690), "Unticked: field stays mandatory", font=F(34), fill=RED)
    rows(img, d, 780, [(None, "On load ✓: also apply when the form opens, not only on change", "", NAVY)], h=96)
    return img

# s12 Q10
@sc("s12a")
def _(): return qcard(10, "UI policy actions or \"Run scripts\"?")
@sc("s12b")
def _():
    img, d = base("Actions first, Run scripts for a little extra")
    tile(img, d, [86, 280, 700, 640], "Actions (no code)", ["Mandatory", "Visible", "Read only"], GREEN)
    code(img, d, [760, 280, W - 86, 640], ["// Run scripts ✓ → Execute if true", "function onCondition() {", "  g_form.showFieldMsg('assignment_group',", "    'Network incidents go to the network team.',", "    'info');", "}"], hl=(2, 3), size=30)
    tip(img, d, "Same condition, same Reverse if false. If the logic grows, it belongs in a client script.", y=720)
    return img

# s13 Q11
@sc("s13a")
def _(): return qcard(11, "UI policy vs Data policy?")
@sc("s13b")
def _():
    img, d = base("Browser vs server")
    tile(img, d, [86, 280, 930, 700], "UI policy: browser", ["Runs on forms only", "Imports, web services and APIs skip it"], NAVY, 48, 38)
    tile(img, d, [990, 280, W - 86, 700], "Data policy: server", ["Enforced on every write: forms, imports, web services", "Can also act on the form: \"Use as UI policy on client\""], GREEN, 48, 38)
    tip(img, d, "If a rule must always hold, it's a data policy. A UI policy on its own can be bypassed.", y=790)
    return img

# s14 Q12
@sc("s14a")
def _(): return qcard(12, "Catalog client script works in classic UI, not in the portal. Why?")
@sc("s14b")
def _():
    img, d = base("Two checks", foot=ILL)
    card(img, [86, 280, 900, 760], r=12)
    d.text((120, 300), "1 · UI Type", font=F(44), fill=NAVY)
    for i, (t, ok) in enumerate([("Desktop", "classic UI only"), ("Mobile / Service Portal", "portal ✓"), ("All", "everywhere ✓")]):
        y = 390 + i * 110
        d.rounded_rectangle([120, y, 866, y + 86], 8, outline=AMBER if i else LIGHT, width=4 if i else 2)
        d.text((150, y + 22), t, font=F(36), fill=INK); put(d, (840 - tlen(d, ok, 32, "bi"), y + 26), ok, 32, GREEN if i else RED, "bi")
    card(img, [960, 280, W - 86, 760], r=12)
    d.text((994, 300), "2 · Supported APIs only", font=F(44), fill=NAVY)
    for i, t in enumerate(["✗ getXMLWait", "✗ GlideRecord on the client", "✗ DOM / window / jQuery"]):
        put(d, (994, 400 + i * 100), t, 40, RED)
    tip(img, d, "Two-part answer: UI Type, then supported APIs. Most people only know the first.", y=820)
    return img

# s15 Q13
@sc("s15a")
def _(): return qcard(13, "What does \"Isolate script\" do, and why avoid the DOM?")
@sc("s15b")
def _():
    img, d = base("Isolate script", "on by default for new client scripts (strict mode)")
    card(img, [86, 280, 800, 700], r=12)
    d.rounded_rectangle([130, 330, 190, 390], 8, fill=GREEN); d.text((140, 330), "✓", font=F(50, "sym"), fill=WHITE)
    d.text((220, 334), "Isolate script", font=F(44), fill=INK)
    for i, t in enumerate(["✗ direct DOM access", "✗ window object", "✗ jQuery / Prototype"]):
        put(d, (130, 440 + i * 76), t, 38, RED)
    tile(img, d, [860, 280, W - 86, 700], "Why it matters", ["DOM code depends on how the page is drawn: it breaks on upgrades", "Doesn't work in workspaces or the portal",
                                                          "Scripts from before London: not isolated, so old code still has it"], NAVY, 44, 34)
    tip(img, d, "If there's a g_form method for it, use that. If there isn't, ask if you really need it.", y=780)
    return img

# s16 Q14
@sc("s16a")
def _(): return qcard(14, "How do you debug a client script?")
@sc("s16b")
def _():
    img, d = base("The form does nothing… open the console (F12)", foot=ILL)
    form(img, d, [86, 260, 860, 560], "Incident", [("Category", "Network", {"select", "ring"})])
    card(img, [920, 260, W - 86, 560], r=10, fill=(32, 33, 36), border=(60, 60, 60))
    d.text((950, 280), "Console", font=F(30), fill=(200, 200, 200))
    d.rectangle([936, 340, W - 102, 450], fill=(64, 30, 32))
    put(d, (956, 352), "✗ TypeError: g_form.addInfoMesage", 30, (255, 128, 128), "m")
    d.text((990, 398), "is not a function", font=F(30, "m"), fill=(255, 128, 128))
    put(d, (956, 480), "→ fix the typo: addInfoMessage", 30, (140, 220, 150), "m")
    for i, (h, b, c) in enumerate([("1 · Browser console", ["Errors and the exact line"], NAVY), ("2 · console.log / jslog", ["Values at each step"], NAVY), ("3 · Field watcher", ["What changes a field, and when (classic UI)"], NAVY)]):
        tile(img, d, [86 + i * 590, 610, 86 + i * 590 + 550, 860], h, b, c, 38, 32)
    tip(img, d, "Say: \"The first thing I do is open the console.\"", y=890)
    return img

# s17 Q15
@sc("s17a")
def _(): return qcard(15, "UI policy, client script, or neither?", "the one most people get wrong")
@sc("s17b")
def _():
    img, d = base("Climb only as high as you need", "start with configuration")
    rows(img, d, 270, [("1", "Configuration: dictionary mandatory, default value, reference qualifier", "no script", GREEN),
                       ("2", "Show · hide · mandatory · read-only on a condition", "UI policy", NAVY),
                       ("3", "Logic, calculations, server data", "client script (+ GlideAjax)", NAVY),
                       ("4", "Must always be true, even outside the form", "data policy / business rule", DAMBER)], h=118, gap=22, size=38)
    tip(img, d, "Start with: \"First, I check whether configuration can do it.\"", y=860)
    return img

# s18 recap + end
@sc("s18a")
def _():
    img, d = base("If you remember only three")
    rows(img, d, 290, [("1", "UI policies for show, hide and mandatory", "", GREEN), ("2", "Never GlideRecord on the client", "", RED), ("3", "Console first when something breaks", "", NAVY)], h=130, gap=34, size=46)
    return img
@sc("s18b")
def _():
    img, d = base()
    center(d, 200, "Which question would you add?", 76, INK)
    center(d, 300, "Tell me in the comments 👇".replace(" 👇", ""), 44, GREYT, "i")
    for i, (h, b, c) in enumerate([("HR Leave Request series", ["Client scripts built for real: Episode 1.2"], GREEN), ("30 Best Practices", ["More rules like question 15"], NAVY)]):
        tile(img, d, [260 + i * 720, 420, 260 + i * 720 + 680, 760], h, b, c, 46, 36)
    return img

ORDER = sorted(SC, key=lambda k: (int(k[1:3]), k[3:]))

def contact(out, keys):
    th = [Image.open(os.path.join(out, k + ".png")).convert("RGB").resize((480, 270)) for k in keys]
    cols = 5; rows_ = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 490 + 10, rows_ * 310 + 10), (210, 212, 218))
    d = ImageDraw.Draw(sheet)
    for i, (k, t) in enumerate(zip(keys, th)):
        x, y = 10 + (i % cols) * 490, 10 + (i // cols) * 310
        sheet.paste(t, (x, y)); d.text((x, y + 274), k, font=F(26), fill=INK)
    sheet.save(os.path.join(out, "contact.jpg"), quality=88)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    keys = sys.argv[2:] or ORDER
    for k in keys:
        SC[k]().convert("RGB").save(os.path.join(out, k + ".png"))
    contact(out, keys)
    print(len(keys), "scenes ->", out)
