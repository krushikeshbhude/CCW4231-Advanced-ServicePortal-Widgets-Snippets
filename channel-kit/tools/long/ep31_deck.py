"""Build the HRSD Episode 3.1 deck (REST + Basic Auth) in KB's PPT style.

Usage: python ep31_deck.py <repo>/channel-kit
Writes hrsd-episode3/HRSD_Episode3_1.pptx. Layout copies the Ep 2 v4 deck (13.33 x 7.5 in, Calibri,
navy/green/amber, squares top-right, logo bottom-left).
"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

KIT = sys.argv[1] if len(sys.argv) > 1 else '.'
LOGO = f'{KIT}/brand/logo.png'
NAVY, GREEN, AMBER, AMBER_TXT = '1E2761', '4E9E5F', 'F5C518', 'D4A017'
INK, GREY, LINE, WHITE, RED = '1A1A1A', '6B7280', 'E5E7EB', 'FFFFFF', 'B91C1C'

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def rgb(h):
    return RGBColor.from_string(h)


def box(s, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(1.25)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def text(s, x, y, w, h, t, size=16, bold=False, color=INK, italic=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, font='Calibri'):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        segs = ln if isinstance(ln, list) else [(ln, {})]
        for seg, fmt in segs:
            r = p.add_run(); r.text = seg
            f = r.font; f.name = fmt.get('font', font); f.size = Pt(fmt.get('size', size))
            f.bold = fmt.get('bold', bold); f.italic = fmt.get('italic', italic)
            f.color.rgb = rgb(fmt.get('color', color))
    return tb


def arrow(s, x1, y1, x2, y2, color=GREY, width=2.25):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(width)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn('a:tailEnd'), {'type': 'triangle', 'w': 'med', 'len': 'med'})
    ln.append(tail)
    return c


def frame(title=None, sub=None, footer_logo=True):
    s = prs.slides.add_slide(BLANK)
    box(s, 12.6, 0.15, 0.2, 0.2, AMBER); box(s, 12.9, 0.15, 0.2, 0.2, GREEN); box(s, 0.2, 7.15, 0.2, 0.2, NAVY)
    if title:
        text(s, 0.6, 0.5, 12.0, 0.7, title, 36, True)
    if sub:
        text(s, 0.6, 1.2, 12.0, 0.4, sub, 16, color=GREY, italic=True)
    if footer_logo:
        s.shapes.add_picture(LOGO, Inches(0.6), Inches(7.02), Inches(1.31), Inches(0.37))
    return s


def num(s, x, y, n, d=0.5, fill=NAVY):
    box(s, x, y, d, d, fill, shape=MSO_SHAPE.OVAL)
    text(s, x, y, d, d, str(n), 22 if d >= 0.5 else 16, True, WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def card(s, x, y, w, h, bar=NAVY):
    box(s, x, y, w, h, WHITE, LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)
    box(s, x, y, 0.15, h, bar)


def tag(s, x, y, label, fill, w=0.95):
    box(s, x, y, w, 0.36, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
    text(s, x, y, w, 0.36, label, 11, True, WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ---------- 1. Title ----------
s = frame(footer_logo=False)
s.shapes.add_picture(LOGO, Inches(0.64), Inches(1.08), Inches(1.79), Inches(0.51))
text(s, 0.64, 0.52, 9.0, 0.4, 'SERVICENOW SIMPLIFIED  |  HR LEAVE REQUEST SERIES', 14, True, GREY)
text(s, 0.6, 2.0, 8.6, 0.9, 'Connect HRSD to the HRIS', 44, True)
text(s, 0.6, 2.85, 8.6, 0.9, 'over REST', 44, True)
box(s, 0.6, 4.2, 0.08, 0.6, GREEN); box(s, 0.73, 4.2, 0.08, 0.6, AMBER)
text(s, 0.95, 4.2, 11.0, 0.6, 'EPISODE 3.1 OF 5  |  Scripted REST API + Basic Auth', 20, True, NAVY, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 5.0, 12.0, 0.5, 'The manager approves, and the leave is recorded in the HRIS. Nobody types it.', 18, color=GREY)
box(s, 0.6, 6.55, 0.08, 0.55, GREEN); box(s, 0.73, 6.55, 0.08, 0.55, AMBER)
text(s, 0.95, 6.45, 8.0, 0.4, 'Krushikesh Bhude', 16, True, NAVY)
text(s, 0.95, 6.8, 8.0, 0.35, 'Presenter', 11, color=GREY)
# right-hand mini diagram A -> B
box(s, 9.3, 2.2, 1.6, 1.1, NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
text(s, 9.3, 2.2, 1.6, 1.1, ['Instance A', [('HRSD', {'size': 13, 'bold': False})]], 15, True, WHITE,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s, 11.5, 2.2, 1.6, 1.1, GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
text(s, 11.5, 2.2, 1.6, 1.1, ['Instance B', [('Mock HRIS', {'size': 13, 'bold': False})]], 15, True, WHITE,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
arrow(s, 10.95, 2.55, 11.45, 2.55, NAVY)
arrow(s, 11.45, 2.95, 10.95, 2.95, GREEN)
text(s, 9.3, 3.4, 3.8, 0.4, 'POST /leave  →   ←  201 + HRIS number', 12, True, GREY, align=PP_ALIGN.CENTER)

# ---------- 2. Where we are ----------
s = frame('Where We Are', 'Two episodes done, one manual step left')
rows = [
    (GREEN, 'Episode 1: the form', 'Employee submits a leave request, an HR case is created', 'DONE', GREEN),
    (GREEN, 'Episode 2: the approval', 'Manager approves or rejects, the case closes', 'DONE', GREEN),
    (AMBER_TXT, 'After approval: HR types the leave into the HRIS', 'Manual copy between two systems. If it is forgotten, payroll can be wrong', 'MANUAL', AMBER_TXT),
    (NAVY, 'Today: ServiceNow sends it automatically', 'REST call on approval, HRIS number written back to the case', 'TODAY', NAVY),
]
y = 1.95
for i, (bar, head, sub, tg, tc) in enumerate(rows):
    card(s, 0.6, y, 12.1, 1.0, bar)
    num(s, 0.95, y + 0.25, i + 1)
    text(s, 1.7, y + 0.12, 8.6, 0.45, head, 18, True)
    text(s, 1.7, y + 0.55, 8.6, 0.4, sub, 13, color=GREY)
    tag(s, 11.45, y + 0.32, tg, tc, 1.05)
    if i < 3:
        arrow(s, 1.2, y + 1.0, 1.2, y + 1.2, GREY, 2)
    y += 1.2

# ---------- 3. Today's plan (architecture) ----------
s = frame("Today's Plan", 'One flow on A calls one API on B')
box(s, 0.6, 2.0, 4.4, 3.9, 'F3F4F6', LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.05)
text(s, 0.8, 2.1, 4.0, 0.4, 'INSTANCE A  ·  HRSD', 13, True, NAVY)
for j, (t, c) in enumerate([('Manager approves the HR case', NAVY), ('Flow calls action "Create HRIS Leave"', NAVY),
                            ('Alias holds B\'s address + password', GREY), ('Work note: Recorded in HRIS: HRIS0001001', GREEN)]):
    box(s, 0.85, 2.6 + j * 0.8, 3.9, 0.62, WHITE, LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
    box(s, 0.85, 2.6 + j * 0.8, 0.1, 0.62, c)
    text(s, 1.05, 2.6 + j * 0.8, 3.65, 0.62, t, 13, True, anchor=MSO_ANCHOR.MIDDLE)
box(s, 8.3, 2.0, 4.4, 3.9, 'F3F4F6', LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.05)
text(s, 8.5, 2.1, 4.0, 0.4, 'INSTANCE B  ·  MOCK HRIS', 13, True, GREEN)
for j, (t, c) in enumerate([('Scripted REST API  POST /leave', GREEN), ('Only the integration user may call it', GREY),
                            ('Checks the data, creates the record', GREEN), ('Answers 201 with its HRIS number', GREEN)]):
    box(s, 8.55, 2.6 + j * 0.8, 3.9, 0.62, WHITE, LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
    box(s, 8.55, 2.6 + j * 0.8, 0.1, 0.62, c)
    text(s, 8.75, 2.6 + j * 0.8, 3.65, 0.62, t, 13, True, anchor=MSO_ANCHOR.MIDDLE)
arrow(s, 5.15, 3.2, 8.15, 3.2, NAVY, 3)
text(s, 5.2, 2.7, 2.9, 0.45, 'POST  JSON  (Basic Auth)', 13, True, NAVY, align=PP_ALIGN.CENTER)
arrow(s, 8.15, 4.6, 5.15, 4.6, GREEN, 3)
text(s, 5.2, 4.65, 2.9, 0.45, '201  { number }', 13, True, GREEN, align=PP_ALIGN.CENTER)
text(s, 0.6, 6.2, 12.1, 0.5, [[('Instance B stands in for Workday or SAP. ', {'bold': True, 'color': NAVY}),
                                ('Part 3.2: errors, safe retry, and OAuth 2.0 instead of Basic Auth.', {'color': GREY})]], 15)

# ---------- 4. Contract ----------
s = frame('The Contract', 'Agreed before anyone builds anything')
text(s, 0.6, 1.85, 6.2, 0.4, 'REQUEST  A → B  (JSON)', 13, True, NAVY)
fields = [('employee_id', 'employee email'), ('leave_type', '100 · 200 · 300 · 400'), ('start_date / end_date', 'yyyy-MM-dd'),
          ('days_taken', 'whole number'), ('approval_reference', 'HR case number'), ('approved_by', "manager's email")]
for j, (k, v) in enumerate(fields):
    yy = 2.3 + j * 0.62
    box(s, 0.6, yy, 6.4, 0.54, WHITE if j % 2 else 'F3F4F6', LINE)
    text(s, 0.75, yy, 3.0, 0.54, k, 14, True, NAVY, font='Consolas', anchor=MSO_ANCHOR.MIDDLE)
    text(s, 3.8, yy, 3.1, 0.54, v, 14, color=INK, anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.4, 1.85, 5.3, 0.4, 'RESPONSE  B → A', 13, True, NAVY)
resp = [('201', 'Created, returns HRIS number', GREEN), ('200', 'Already recorded, same number', GREEN),
        ('400', 'Bad data: never retry', AMBER_TXT), ('401', 'Wrong credentials', AMBER_TXT), ('5xx', 'HRIS down: retry once (3.2)', RED)]
for j, (c, t, col) in enumerate(resp):
    yy = 2.3 + j * 0.74
    card(s, 7.4, yy, 5.3, 0.62, col)
    text(s, 7.65, yy, 0.9, 0.62, c, 20, True, col, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 8.55, yy, 4.1, 0.62, t, 14, True, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 6.25, 12.1, 0.5, [[('Email, not name: ', {'bold': True, 'color': NAVY}),
                                ('names aren\'t unique, and an HRIS never shares ServiceNow\'s record IDs.', {'color': GREY})]], 15)

# ---------- 5. Integration user ----------
s = frame('Who Is Allowed to Call It', 'Never an admin. One user, one role, one job.')
cols = [('1', 'Role', 'u_hris_integration', 'No other roles inside it', NAVY),
        ('2', 'Integration user', 'hris.integration', '"Web service access only": can call APIs, can never log in to the UI', NAVY),
        ('3', 'API security', 'Auth + ACL', 'Requires authentication, and an ACL: only the integration role may call POST /leave', GREEN)]
for j, (n, head, code, sub, col) in enumerate(cols):
    x = 0.6 + j * 4.1
    box(s, x, 2.0, 3.85, 3.6, WHITE, LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.05)
    box(s, x, 2.0, 3.85, 0.12, col)
    num(s, x + 0.3, 2.4, n, fill=col)
    text(s, x + 0.3, 3.1, 3.3, 0.5, head, 20, True)
    text(s, x + 0.3, 3.65, 3.3, 0.45, code, 15, True, col, font='Consolas')
    text(s, x + 0.3, 4.2, 3.3, 1.3, sub, 14, color=GREY)
box(s, 0.6, 5.95, 12.1, 0.7, 'FEF9E7', AMBER, MSO_SHAPE.ROUNDED_RECTANGLE, 0.15)
text(s, 0.85, 5.95, 11.7, 0.7, [[('If the password leaks: ', {'bold': True, 'color': AMBER_TXT}),
                                 ("a user that can't log in, with almost no rights.", {'color': INK})]], 16, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 6. Credentials on A ----------
s = frame('Where the Password Lives', 'Connection & Credential alias on Instance A')
steps = [('Flow / action', 'knows only the alias name', NAVY, WHITE),
         ('Alias  "HRIS Leave"', 'Connection and Credential', NAVY, WHITE),
         ('HTTP(s) connection', "Instance B's address", GREEN, WHITE),
         ('Credential', 'Basic Auth today  →  OAuth 2.0 in 3.2', AMBER_TXT, WHITE)]
for j, (h, sub, col, tc) in enumerate(steps):
    x = 0.6 + j * 3.15
    box(s, x, 2.3, 2.75, 1.9, col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    text(s, x + 0.1, 2.45, 2.55, 0.8, h, 18, True, tc, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.1, 3.25, 2.55, 0.85, sub, 13, False, tc, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP)
    if j < 3:
        arrow(s, x + 2.8, 3.25, x + 3.1, 3.25, GREY, 2.5)
for j, t in enumerate(['Not in a script', 'Not in the flow', 'Not in a system property']):
    x = 0.6 + j * 4.1
    box(s, x, 4.75, 3.85, 0.6, 'F3F4F6', LINE, MSO_SHAPE.ROUNDED_RECTANGLE, 0.2)
    text(s, x, 4.75, 3.85, 0.6, '✕  ' + t, 15, True, RED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 5.8, 12.1, 0.6, [[('Change the password, or switch to OAuth: ', {'bold': True, 'color': NAVY}),
                               ('the flow doesn\'t change at all.', {'color': GREY})]], 17)

# ---------- 7. New approved branch ----------
s = frame('The New Approved Branch', 'Only the approved branch changes. Rejected stays as in Episode 2.')
seq = [('Manager approves', NAVY), ('Get Catalog Variables', NAVY), ('Create HRIS Leave', NAVY)]
for j, (t, col) in enumerate(seq):
    x = 0.6 + j * 2.85
    box(s, x, 2.0, 2.5, 0.8, col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
    text(s, x, 2.0, 2.5, 0.8, t, 15, True, WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    arrow(s, x + 2.52, 2.4, x + 2.83, 2.4, GREY, 2.5)
box(s, 9.15, 1.85, 3.55, 1.1, 'F3F4F6', NAVY, MSO_SHAPE.DIAMOND)
text(s, 9.15, 1.85, 3.55, 1.1, 'Status 201 or 200?', 14, True, NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
arrow(s, 10.0, 2.95, 7.2, 3.6, GREEN, 2.5)
arrow(s, 11.8, 2.95, 11.8, 3.6, AMBER_TXT, 2.5)
text(s, 7.75, 3.0, 1.2, 0.4, 'YES', 13, True, GREEN)
text(s, 11.95, 3.1, 0.8, 0.4, 'NO', 13, True, AMBER_TXT)
card(s, 0.6, 3.7, 6.6, 2.1, GREEN)
text(s, 0.95, 3.85, 6.1, 0.45, 'Recorded', 18, True, GREEN)
text(s, 0.95, 4.35, 6.1, 1.4, ['Work note: Recorded in HRIS: HRIS0001001',
                               'Comment: your leave is approved and recorded', 'State: Closed Complete'], 14)
card(s, 7.45, 3.7, 5.25, 2.1, AMBER_TXT)
text(s, 7.8, 3.85, 4.8, 0.45, 'Fallback to HR', 18, True, AMBER_TXT)
text(s, 7.8, 4.35, 4.8, 1.4, ['Work note: HRIS update failed (code): reason',
                              'Group: HR Total Rewards', 'State: Work in Progress'], 14)
text(s, 0.6, 6.15, 12.1, 0.5, [[('The Episode 2 manual step isn\'t deleted. ', {'bold': True, 'color': NAVY}),
                                ('It becomes the fallback.', {'color': GREY})]], 16)

# ---------- 8. Recap + 3.2 ----------
s = frame('Recap', 'What we built in part 1')
recap = ['A contract first: fields, formats, response codes',
         'An API on the HRIS, called only by an integration user with one role',
         'On HRSD, the address and password live in an alias, never in the flow',
         'The flow writes the HRIS number back, or hands the case to HR']
for j, t in enumerate(recap):
    yy = 1.95 + j * 0.78
    num(s, 0.6, yy + 0.06, j + 1, 0.5, GREEN)
    text(s, 1.3, yy, 11.3, 0.62, t, 18, True, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.6, 5.2, 12.1, 1.45, NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
text(s, 0.95, 5.32, 3.0, 0.45, 'NEXT  ·  PART 3.2', 13, True, AMBER)
text(s, 0.95, 5.72, 11.5, 0.85, 'We break it on purpose: wrong password, bad data, HRIS down. Then we swap Basic Auth '
     'for OAuth 2.0, without touching the flow.', 17, True, WHITE)

out = f'{KIT}/hrsd-episode3/HRSD_Episode3_1.pptx'
prs.save(out)
print('saved', out, len(prs.slides), 'slides')
