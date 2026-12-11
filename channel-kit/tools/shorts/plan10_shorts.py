"""Shorts plan Dec 2026: 10 Shorts (PPT style, voice 9). Scripts = channel-kit/docs/Shorts_Plan_Dec2026.md (fact-checked).
Usage: python plan10_shorts.py 1..10 [preview]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pptstyle as P
from pptstyle import *
import snlib as S
from PIL import Image, ImageDraw

P.KEEP = P.KEEP + ("setWorkflow", "autoSysFields", "GlideAggregate", "setLimit", "GlideRecord", "COUNT", "IN,", "sys_id",
                   "onLoad", "previous", "changes", "changesTo", "changesFrom", "REST")
HERE = os.path.dirname(os.path.abspath(__file__))
ILL = "Illustrative UI: labels and names may differ on your instance"

def foot(img, y, s=ILL):
    ImageDraw.Draw(img).text((90, y), s, font=font(28, "i"), fill=GREYT)

def mark(d, x, y, ok, size=56):
    s = "✓" if ok else "✗"
    d.text((x, y), s, font=tfont(s, size), fill=GREEN if ok else RED)

# ---------------- generic scene builders ----------------
def hook(big, chip_text, chip_color=AMBER, items=(), big_color=NAVY, sub=None):
    def f(img, t, p):
        d = ImageDraw.Draw(img)
        text_c(d, 230, big, 96, big_color)
        w_ = d.textlength(chip_text, font=font(44)) + 40
        chip(d, (W - w_) / 2, 360, chip_text, chip_color, size=44, fg=NAVY if chip_color == AMBER else WHITE)
        for i, (txt, c) in enumerate(items):
            e = ease((p - 0.1 - i * 0.1) * 5)
            if e <= 0:
                continue
            y = 520 + i * 135
            card(img, (140, y, 940, y + 105), border=c)
            d = ImageDraw.Draw(img)
            d.rectangle([140, y, 152, y + 105], fill=c)
            d.text((190, y + 26), txt, font=tfont(txt, 46), fill=NAVY)
        if sub and p > 0.4:
            text_c(d, 560 + max(1, len(items)) * 135, sub, 44, GREYT, "i")
    return f

def steps(kicker, title, items, kcol=NAVY, footer=None, ring_i=None, footer_color=NAVY, h=150, gap=190):
    def f(img, t, p):
        header(img, kicker, title, p, kicker_color=kcol)
        for i, (num, a, b, c) in enumerate(items):
            e = ease((p - i * 0.12) * 4)
            if e <= 0:
                continue
            x = 70 + int(40 * (1 - e)); y = 460 + i * gap
            card(img, (x, y, x + 940, y + h), border=c)
            d = ImageDraw.Draw(img)
            d.rectangle([x, y, x + 12, y + h], fill=c)
            tx = x + 40
            if num:
                d.ellipse([x + 34, y + 30, x + 94, y + 90], fill=c)
                nw = d.textlength(num, font=font(36)); d.text((x + 64 - nw / 2, y + 38), num, font=font(36), fill=WHITE)
                tx = x + 120
            d.text((tx, y + 26), a, font=tfont(a, 42), fill=NAVY)
            if b:
                d.text((tx, y + 84), b, font=tfont(b, 32, "r"), fill=GREYT)
        if ring_i is not None and p > 0.5:
            y = 460 + ring_i * gap
            ring(img, (70, y, 1010, y + h), t)
        if footer and p > 0.55:
            text_c(ImageDraw.Draw(img), 470 + len(items) * gap, footer, 44, footer_color)
    return f

def compare(kicker, title, left, right, kcol=NAVY, hl=None, footer=None):
    """left/right = (title, color, [(text, ok_or_None)])"""
    def f(img, t, p):
        header(img, kicker, title, p, kicker_color=kcol)
        for i, (ttl, color, rows) in enumerate((left, right)):
            x0 = 60 + i * 490
            e = ease((p - i * 0.2) * 4)
            if e <= 0:
                continue
            on = hl is None or hl == i
            card(img, (x0, 460, x0 + 470, 1120), border=color if on else LIGHT)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([x0, 460, x0 + 470, 560], 22, fill=color if on else LIGHT)
            d.rectangle([x0, 520, x0 + 470, 560], fill=color if on else LIGHT)
            fz = 46 if d.textlength(ttl, font=font(46)) < 430 else 38
            w_ = d.textlength(ttl, font=font(fz)); d.text((x0 + (470 - w_) / 2, 482), ttl, font=font(fz), fill=WHITE if on else GREYT)
            for j, (txt, ok) in enumerate(rows):
                y = 600 + j * 110
                tx = x0 + 34
                if ok is not None:
                    mark(d, x0 + 30, y - 4, ok, 46); tx = x0 + 90
                fs = 38 if d.textlength(txt, font=font(38)) < 470 - (tx - x0) - 20 else 32
                d.text((tx, y), txt, font=font(fs, "b" if on else "r"), fill=INK if on else GREYT)
            if hl == i and p > 0.4:
                ring(img, (x0, 460, x0 + 470, 1120), t)
        if footer and p > 0.55:
            text_c(ImageDraw.Draw(img), 1170, footer, 44, NAVY)
    return f

def take(kicker, title, l1, l2, color=GREEN, kcol=GREEN, footer=None, chip_txt=None, chip_col=GREEN):
    def f(img, t, p):
        header(img, kicker, title, p, kicker_color=kcol)
        card(img, (70, 480, 1010, 900), border=color)
        d = ImageDraw.Draw(img)
        d.rectangle([70, 480, 86, 900], fill=color)
        a = ease(p * 4)
        text_c(d, 580 - 20 * (1 - a), l1, 60, NAVY)
        if p > 0.25:
            text_c(d, 690, l2, 60, color)
        if footer and p > 0.5:
            text_c(d, 970, footer, 42, NAVY)
        if chip_txt and p > 0.55:
            w_ = d.textlength(chip_txt, font=font(40)) + 40
            chip(d, (W - w_) / 2, 1070, chip_txt, chip_col, size=40, fg=NAVY if chip_col == AMBER else WHITE)
    return f

def codes(kicker, title, lines, hl_sched, kcol=NAVY, ctitle="Background script", size=29, note=None, note_color=NAVY, box_h=None):
    """hl_sched: list of (p_from, set_of_lines)"""
    def f(img, t, p):
        header(img, kicker, title, p, kicker_color=kcol)
        hl = set()
        for pf, s in hl_sched:
            if p >= pf:
                hl = s
        y1 = box_h or (470 + 140 + len(lines) * int(size * 1.55))
        S.code_card(img, (40, 470, 1040, y1), lines, t, hl=hl, size=size, title=ctitle)
        if note and p > 0.4:
            d = ImageDraw.Draw(img)
            for k, ln in enumerate(note if isinstance(note, list) else [note]):
                text_c(d, y1 + 40 + k * 60, ln, 40, note_color)
        foot(img, 1380, "Illustrative example: test on your own instance")
    return f

def form(kicker, title, bar_txt, fields, kcol=NAVY, ring_i=None, ring_col=AMBER, footer=None):
    """fields = [(label, value, color, mandatory)]"""
    def f(img, t, p):
        header(img, kicker, title, p, kicker_color=kcol)
        hgt = 150 + len(fields) * 170
        card(img, (90, 470, 990, 470 + hgt))
        bar(img, (90, 470, 990, 470 + hgt), bar_txt)
        d = ImageDraw.Draw(img)
        for i, (lab, val, col, mand) in enumerate(fields):
            y = 590 + i * 170
            field(d, 140, y, 800, ("* " if mand else "") + lab, val, value_color=col or INK, border=col if col else LIGHT)
            if mand:
                d.text((140, y), "*", font=font(32), fill=RED)
        if ring_i is not None and p > 0.35:
            y = 590 + ring_i * 170
            ring(img, (140, y + 44, 940, y + 128), t, color=ring_col)
        if footer and p > 0.5:
            text_c(d, 470 + hgt + 40, footer, 42, NAVY)
        foot(img, 1380)
    return f

def end(sub1, sub2):
    def f(img, t, p):
        end_card(img, t, p, "WATCH THE", "RELATED VIDEO", sub1, sub2)
    return f

def spec(base, lines, scenes):
    return dict(base=base, lines=lines, scenes=scenes)

SHORTS = {}

# ============ 1. Client Script vs UI Policy ============
SHORTS["1"] = spec("sns_client_script_vs_ui_policy", [
    ("h", "Client script, or U I policy. Who wins? This interview question catches a lot of people.",
          "Client Script or UI Policy: who wins? This interview question catches a lot of people."),
    ("set", "Same field. A client script makes it mandatory. A U I policy makes it optional. Which one wins?",
            "Same field. A client script makes it mandatory. A UI policy makes it optional. Which one wins?"),
    ("ord", "On load, client scripts run first, and U I policies run after.",
            "On load, client scripts run first, and UI policies run after."),
    ("res", "So when both touch the same field, the U I policy usually has the last word. Don't take my word for it. Load the form and look.",
            "So when both touch the same field, the UI policy usually has the last word. Don't take my word for it: load the form and look."),
    ("rule", "My rule on projects. Use a U I policy for show, hide, mandatory and read only. Use a client script only for logic a U I policy can't do, like calling the server.",
             "My rule: UI policy for show, hide, mandatory, read-only. Client script only for logic a UI policy can't do, like calling the server."),
    ("never", "And never set the same field from both.", "And never set the same field from both."),
    ("end", "I build real client scripts in my Leave Request series. Tap the related video.",
            "I build real client scripts in my Leave Request series. Tap the related video."),
], dict(
    h=hook("WHO WINS?", "CLIENT SCRIPT vs UI POLICY", NAVY,
           items=[("Client Script: mandatory", NAVY), ("UI Policy: not mandatory", GREEN)], sub="Interview question"),
    set=compare("SAME FIELD", "Two rules, one field", ("Client Script", NAVY, [("onLoad", None), ("setMandatory(true)", None)]),
                ("UI Policy", GREEN, [("On load: true", None), ("Mandatory: false", None)])),
    ord=steps("ON LOAD", "Execution order", [("1", "Form loads", "", LIGHT), ("2", "onLoad client scripts", "run first", NAVY),
                                            ("3", "UI policies", "run after", GREEN)], ring_i=2),
    res=form("RESULT", "UI policy has the last word", "Form · on load", [("Short description", "", None, False),
             ("Justification", "not mandatory", GREEN, False)], kcol=GREEN, ring_i=1, ring_col=GREEN,
             footer="Check it on your own form"),
    rule=compare("MY RULE", "Pick the right tool", ("UI Policy", GREEN, [("Show / hide", True), ("Mandatory", True), ("Read-only", True)]),
                 ("Client Script", NAVY, [("Server calls", True), ("Complex logic", True)]), kcol=GREEN),
    never=take("GOLDEN RULE", "No double owners", "One field,", "one owner.", color=AMBER, kcol=AMBER,
               footer="Never set the same field from both"),
    end=end("Leave Request series · Ep 1.2", "Client scripts · Script Include"),
))

# ============ 2. After vs Async BR ============
SHORTS["2"] = spec("sns_after_vs_async_business_rule", [
    ("h", "Your user is waiting, because of this rule.", "Your user is waiting, because of this rule."),
    ("both", "After and async business rules both run after the record saves. The difference is who waits.",
             "After and async business rules both run after the record saves. The difference is who waits."),
    ("aft", "An after rule runs in the same transaction, so the user's form waits until it finishes.",
            "An after rule runs in the same transaction, so the user's form waits until it finishes."),
    ("asy", "An async rule is queued, and runs in the background, so the user gets control back straight away.",
            "An async rule is queued and runs in the background, so the user gets control back straight away."),
    ("when", "Use after when the user needs the result right now, like a related record they'll open next. Use async for slow work. Outbound REST calls, heavy calculations.",
             "Use after when the user needs the result now, like a related record they'll open next. Async for slow work: outbound REST, heavy calculations."),
    ("catch", "One catch. In async, there's no previous. So changes, changes to, and changes from won't work either.",
              "One catch: in async there's no previous. So changes(), changesTo() and changesFrom() won't work either."),
    ("end", "More rules like this in my thirty best practices video. Tap the related video.",
            "More rules like this in my 30 best practices video. Tap the related video."),
], dict(
    h=hook("USER WAITING…", "AFTER vs ASYNC BUSINESS RULE", NAVY, items=[("Saving record…", AMBER)], sub="Interview question"),
    both=compare("BOTH RUN AFTER SAVE", "The difference: who waits", ("After", NAVY, [("Same transaction", None), ("User waits", False)]),
                 ("Async", GREEN, [("Queued job", None), ("User doesn't wait", True)])),
    aft=steps("AFTER", "Same transaction", [("1", "User clicks Save", "", NAVY), ("2", "After rule runs", "user is waiting", AMBER),
                                            ("3", "Form returns", "only now", NAVY)], ring_i=1),
    asy=steps("ASYNC", "Queued, in the background", [("1", "User clicks Save", "", NAVY), ("2", "Form returns", "straight away", GREEN),
                                                     ("3", "Async rule runs", "later, as a scheduled job", GREEN)], kcol=GREEN, ring_i=1),
    when=compare("WHEN TO USE WHICH", "Rule of thumb", ("After", NAVY, [("Result needed now", None), ("Related record", None), ("  opened next", None)]),
                 ("Async", GREEN, [("Outbound REST", None), ("Heavy calculations", None), ("Slow work", None)])),
    catch=codes("ONE CATCH", "No previous in async", [
        "// When: async",
        "if (current.state.changes()) {",
        "  // never true here: no previous",
        "}",
        "// same for changesTo() / changesFrom()",
    ], [(0, set()), (0.3, {1, 2}), (0.65, {4})], kcol=AMBER, ctitle="Business rule"),
    end=end("30 ServiceNow Best Practices", "Business rules · scripting"),
))

# ============ 3. g_scratchpad vs GlideAjax ============
SHORTS["3"] = spec("sns_gscratchpad_vs_glideajax", [
    ("h", "Server data on a form. Two ways. One costs nothing.", "Server data on a form. Two ways. One costs nothing."),
    ("load", "Need it when the form loads? Use a display business rule. It runs on the server before the form is sent, and puts values into G scratchpad.",
             "Need it when the form loads? Use a display business rule. It runs on the server before the form is sent, and fills g_scratchpad."),
    ("read", "Your on load client script just reads it. No extra call.", "Your onLoad client script just reads it. No extra call."),
    ("chg", "Need data after the user changes a field? That's GlideAjax. The client script calls a client callable script include, and gets the answer back.",
            "Need data after the user changes a field? That's GlideAjax: the client script calls a client-callable Script Include, and gets the answer back."),
    ("wrong", "Interviewers like this one, because the wrong answer is GlideRecord in a client script.",
              "Interviewers like this one, because the wrong answer is GlideRecord in a client script."),
    ("end", "I use GlideAjax in my Leave Request build. Tap the related video.", "I use GlideAjax in my Leave Request build. Tap the related video."),
], dict(
    h=hook("SERVER DATA?", "ON A FORM: TWO WAYS", AMBER, items=[("g_scratchpad", GREEN), ("GlideAjax", NAVY)], sub="Interview question"),
    load=codes("ON LOAD", "Display business rule", [
        "// When: display",
        "(function executeRule(current, previous) {",
        "  g_scratchpad.managerName =",
        "    current.caller_id.manager.getDisplayValue();",
        "})(current, previous);",
    ], [(0, {0}), (0.4, {2, 3})], kcol=GREEN, ctitle="Business rule", note="Runs before the form is sent"),
    read=codes("CLIENT SIDE", "Just read it", [
        "function onLoad() {",
        "  g_form.addInfoMessage(",
        "    'Manager: ' + g_scratchpad.managerName);",
        "}",
    ], [(0, {1, 2})], kcol=GREEN, ctitle="Client script · onLoad", note="No extra server call", note_color=GREEN),
    chg=steps("AFTER A CHANGE", "GlideAjax round trip", [("1", "onChange client script", "sends the request", NAVY),
                                                        ("2", "Script Include", "Client callable", GREEN),
                                                        ("3", "Answer comes back", "set the field", AMBER)]),
    wrong=compare("THE ANSWER", "Interviewers want this", ("Right", GREEN, [("On load:", None), ("g_scratchpad", True), ("After change:", None), ("GlideAjax", True)]),
                  ("Wrong", RED, [("GlideRecord in a", None), ("client script", False)]), kcol=GREEN),
    end=end("Leave Request series · Ep 1.2", "GlideAjax · Script Include"),
))

# ============ 4. Coalesce ============
SHORTS["4"] = spec("sns_coalesce_transform_map", [
    ("h", "Import the same file twice. Do you get duplicates?", "Import the same file twice. Do you get duplicates?"),
    ("dec", "Coalesce decides. Mark a field as coalesce in the transform map. Say, employee number.",
            "Coalesce decides. Mark a field as coalesce in the transform map. Say, employee number."),
    ("match", "ServiceNow looks for a target record with the same value. Match found: it updates that record. No match: it inserts a new one.",
              "ServiceNow looks for a target record with the same value. Match found: it updates that record. No match: it inserts a new one."),
    ("none", "No coalesce at all: every row is inserted. So the second run duplicates everything.",
             "No coalesce at all: every row is inserted. So the second run duplicates everything."),
    ("two", "Coalesce on two fields, and both must match.", "Coalesce on two fields, and both must match."),
    ("pick", "Pick a field that is unique, and always filled. Like an employee number. Never a name.",
             "Pick a field that is unique and always filled, like an employee number. Never a name."),
    ("end", "More rules like this in my thirty best practices video. Tap the related video.",
            "More rules like this in my 30 best practices video. Tap the related video."),
], dict(
    h=hook("SAME FILE TWICE", "DUPLICATES?", AMBER, items=[("Run 1: 100 rows", NAVY), ("Run 2: 100 rows", NAVY), ("Total: 100 or 200?", RED)],
           sub="Illustrative numbers"),
    dec=form("TRANSFORM MAP", "Field maps", "Field map", [("Source field", "emp_no", None, False),
             ("Target field", "Employee number", None, False), ("Coalesce", "true", GREEN, False)], ring_i=2, ring_col=GREEN),
    match=steps("WITH COALESCE", "Match decides", [("1", "Look up target by value", "Employee number = E1001", NAVY),
                                                   ("2", "Match found", "update that record", GREEN), ("3", "No match", "insert a new one", AMBER)]),
    none=steps("NO COALESCE", "Everything inserts", [("", "E1001 · Run 1", "inserted", NAVY), ("", "E1001 · Run 2", "inserted again", RED),
                                                     ("", "Duplicate records", "on every run", RED)], kcol=RED),
    two=take("TWO COALESCE FIELDS", "AND, not OR", "Coalesce on 2 fields", "= both must match", color=NAVY, kcol=NAVY),
    pick=compare("PICK THE FIELD", "Unique + always filled", ("Good", GREEN, [("Employee number", True), ("Unique", True), ("Always filled", True)]),
                 ("Bad", RED, [("Name", False), ("Not unique", False), ("Can change", False)]), kcol=GREEN),
    end=end("30 ServiceNow Best Practices", "Imports · transform maps"),
))

# ============ 5. GlideRecord in a loop ============
SHORTS["5"] = spec("sns_gliderecord_in_loop", [
    ("h", "This loop runs a thousand queries.", "This loop runs a thousand queries."),
    ("bad", "Code like this shows up on real projects all the time. Loop through a thousand incidents, and inside the loop, query the user table for each one.",
            "Code like this shows up on real projects all the time. Loop through a thousand incidents, and inside, query the user table for each one."),
    ("cost", "That's a thousand extra database calls.", "That's a thousand extra database calls."),
    ("f1", "Fix one. If you only need a count, don't loop. GlideAggregate with count does it in one query.",
           "Fix one: if you only need a count, don't loop. GlideAggregate with COUNT does it in one query."),
    ("f2", "Fix two. If you need the records, collect the sys I Ds first, then run one query with IN.",
           "Fix two: if you need the records, collect the sys_ids first, then run one query with IN."),
    ("f3", "Fix three. When you only need one row, add set limit one.", "Fix three: when you only need one row, add setLimit(1)."),
    ("end", "Same result, a fraction of the load. More in my thirty best practices video. Tap the related video.",
            "Same result, a fraction of the load. More in my 30 best practices video. Tap the related video."),
], dict(
    h=hook("1,000 QUERIES", "ONE LOOP", RED, items=[("while (inc.next())", NAVY), ("  new GlideRecord(...)", RED)], sub="Performance mistake"),
    bad=codes("THE MISTAKE", "Query inside the loop", [
        "var inc = new GlideRecord('incident');",
        "inc.query();",
        "while (inc.next()) {",
        "  var u = new GlideRecord('sys_user');",
        "  u.get(inc.getValue('caller_id'));",
        "  // ...use u",
        "}",
    ], [(0, {2}), (0.35, {3, 4})], kcol=RED),
    cost=take("THE COST", "One query per row", "1,000 incidents", "= 1,000 extra queries", color=RED, kcol=RED),
    f1=codes("FIX 1", "Only need a count?", [
        "var ga = new GlideAggregate('incident');",
        "ga.addAggregate('COUNT');",
        "ga.query();",
        "if (ga.next())",
        "  gs.info(ga.getAggregate('COUNT'));",
    ], [(0, {0, 1})], kcol=GREEN, note="One query, no loop", note_color=GREEN),
    f2=codes("FIX 2", "Need the records?", [
        "var ids = [];",
        "while (inc.next())",
        "  ids.push(inc.getValue('caller_id'));",
        "var u = new GlideRecord('sys_user');",
        "u.addQuery('sys_id', 'IN', ids.join(','));",
        "u.query();   // one query",
    ], [(0, {0, 1, 2}), (0.5, {3, 4, 5})], kcol=GREEN),
    f3=codes("FIX 3", "Only need one row?", [
        "var gr = new GlideRecord('sys_user');",
        "gr.addQuery('active', true);",
        "gr.setLimit(1);",
        "gr.query();",
    ], [(0, {2})], kcol=GREEN, note="Stop after the first match", note_color=GREEN),
    end=end("30 ServiceNow Best Practices", "Scripting · performance"),
))

# ============ 6. setWorkflow(false) ============
SHORTS["6"] = spec("sns_setworkflow_false_data_fix", [
    ("h", "Fix five thousand records, without firing five thousand rules.", "Fix 5,000 records, without firing 5,000 rules."),
    ("prob", "Bulk data fix in a background script. If you just call update, every business rule runs, notifications can fire, and updated by says your name, on five thousand records.",
             "Bulk data fix. If you just call update, every business rule runs, notifications can fire, and Updated by says your name, on 5,000 records."),
    ("two", "Two lines change that.", "Two lines change that."),
    ("wf", "Set workflow false skips business rules and engines for that update. And the change isn't audited, so it won't show in the history.",
           "setWorkflow(false) skips business rules and engines for that update. And it isn't audited, so it won't show in the history."),
    ("asf", "Auto sys fields false keeps updated, and updated by, as they were. Global scope only.",
            "autoSysFields(false) keeps Updated and Updated by as they were. Global scope only."),
    ("warn", "Use them for one-off data fixes only. Test in sub prod first. And never put them in normal business logic, because you're skipping rules other people depend on.",
             "One-off data fixes only. Test in sub-prod first. Never in normal business logic: you're skipping rules other people depend on."),
    ("end", "More in my thirty best practices video. Tap the related video.", "More in my 30 best practices video. Tap the related video."),
], dict(
    h=hook("5,000 RECORDS", "WITHOUT FIRING 5,000 RULES", NAVY, items=[("Background script", NAVY), ("Bulk data fix", AMBER)]),
    prob=steps("PLAIN update()", "Everything fires", [("", "Every business rule runs", "", RED), ("", "Notifications can fire", "", RED),
                                                     ("", "Updated by = you", "on every record", RED)], kcol=RED),
    two=codes("TWO LINES", "The data-fix pattern", [
        "var gr = new GlideRecord('incident');",
        "gr.addEncodedQuery(fixQuery);",
        "gr.query();",
        "while (gr.next()) {",
        "  gr.setWorkflow(false);",
        "  gr.autoSysFields(false);",
        "  gr.setValue('category', 'network');",
        "  gr.update();",
        "}",
    ], [(0, {4, 5})], kcol=GREEN),
    wf=take("setWorkflow(false)", "Skips rules + engines", "No business rules,", "and no audit history", color=AMBER, kcol=AMBER,
            footer="The change won't show in the record's history"),
    asf=take("autoSysFields(false)", "System fields untouched", "Updated / Updated by", "stay as they were", color=GREEN, kcol=GREEN,
             chip_txt="Global scope only", chip_col=AMBER),
    warn=steps("USE WITH CARE", "One-off fixes only", [("1", "One-off data fixes only", "", AMBER), ("2", "Test in sub-prod first", "", AMBER),
                                                      ("3", "Never in normal logic", "you skip rules others rely on", RED)], kcol=AMBER),
    end=end("30 ServiceNow Best Practices", "Background scripts · data fixes"),
))

# ============ 7. Lifecycle Event ============
SHORTS["7"] = spec("sns_hrsd_lifecycle_event", [
    ("h", "New joiner, Monday. Laptop, access, payroll, a welcome call, documents to sign.",
          "New joiner, Monday. Laptop, access, payroll, a welcome call, documents to sign."),
    ("le", "In H R S D, that's a lifecycle event. One parent H R case, split into activity sets.",
           "In HRSD, that's a Lifecycle Event. One parent HR case, split into activity sets."),
    ("sets", "Before day one. First day. First week.", "Before day one. First day. First week."),
    ("acts", "Each set holds activities. Like H R tasks, employee tasks, approvals, or I T requests.",
             "Each set holds activities: HR tasks, employee tasks, approvals, or IT requests."),
    ("trig", "A set can start straight away, on a date, or when another set finishes. So each person gets the right task, at the right time.",
             "A set can start straight away, on a date, or when another set finishes. So each person gets the right task at the right time."),
    ("off", "Same pattern for offboarding.", "Same pattern for offboarding."),
    ("end", "I automate these with Flow Designer in my H R S D video. Tap the related video.",
            "I automate these with Flow Designer in my HRSD video. Tap the related video."),
], dict(
    h=hook("NEW JOINER MONDAY", "WHO DOES WHAT, WHEN?", AMBER,
           items=[("Laptop + access", NAVY), ("Payroll", NAVY), ("Welcome call", GREEN), ("Documents to sign", GREEN)]),
    le=steps("HRSD", "Lifecycle Event", [("", "Onboarding LE case", "one parent HR case", NAVY), ("", "Activity sets", "groups of work", GREEN),
                                         ("", "Activities", "the actual tasks", AMBER)]),
    sets=steps("ACTIVITY SETS", "Split by time", [("1", "Before day one", "", NAVY), ("2", "First day", "", GREEN), ("3", "First week", "", AMBER)]),
    acts=steps("ACTIVITIES", "What a set holds", [("", "HR tasks", "", NAVY), ("", "Employee tasks", "", GREEN),
                                                  ("", "Approvals", "", AMBER), ("", "IT requests", "", NAVY)], h=130, gap=160),
    trig=steps("WHEN A SET STARTS", "Trigger types", [("", "Immediately", "when the case is created", GREEN), ("", "On a date", "before / on / after", NAVY),
                                                     ("", "After another set", "finishes", AMBER)], kcol=GREEN,
               footer="Right task, right time"),
    off=take("SAME PATTERN", "Offboarding too", "Onboarding,", "offboarding, any move", color=GREEN, kcol=GREEN),
    end=end("Flow Designer in HRSD", "Lifecycle Event activities"),
))

# ============ 8. HR Service vs Record Producer ============
SHORTS["8"] = spec("sns_hr_service_vs_record_producer", [
    ("h", "H R S D has two things that look the same. They aren't.", "HRSD has two things that look the same. They aren't."),
    ("rp", "The record producer is the form the employee fills in, on Employee Center.",
           "The record producer is the form the employee fills in, on Employee Center."),
    ("svc", "The H R service is the process behind it. Which C O E and case table. Which template fills the case. And what fulfillment runs.",
            "The HR service is the process behind it: which COE and case table, which template fills the case, what fulfillment runs."),
    ("link", "The two are linked. So when the employee submits, the case is created, already set up the right way.",
             "The two are linked. So when the employee submits, the case is created already set up the right way."),
    ("short", "Short version. Record producer is the front door. H R service is the process behind it.",
              "Short version: record producer is the front door. HR service is the process behind it."),
    ("end", "I build both, step by step, in Leave Request episode one point one. Tap the related video.",
            "I build both, step by step, in Leave Request Episode 1.1. Tap the related video."),
], dict(
    h=hook("LOOK THE SAME?", "HR SERVICE vs RECORD PRODUCER", NAVY, items=[("Record Producer", GREEN), ("HR Service", NAVY)], sub="They aren't"),
    rp=form("RECORD PRODUCER", "The form", "Employee Center · Leave Request", [("Leave type", "Annual", None, True),
            ("Start date", "", None, True), ("End date", "", None, True)], kcol=GREEN),
    svc=steps("HR SERVICE", "The process behind it", [("", "COE + case table", "where the case lives", NAVY), ("", "Template", "fills the case", NAVY),
                                                     ("", "Fulfillment", "what runs next", NAVY)]),
    link=steps("LINKED", "Submit → ready case", [("1", "Record producer", "employee submits", GREEN), ("2", "HR service", "applies the setup", NAVY),
                                                ("3", "HR case", "created, set up right", AMBER)], kcol=GREEN),
    short=compare("SHORT VERSION", "Door vs process", ("Record Producer", GREEN, [("The front door", None), ("What employees see", None)]),
                  ("HR Service", NAVY, [("The process", None), ("What HR configures", None)])),
    end=end("Leave Request series · Ep 1.1", "Build the form"),
))

# ============ 9. HRSD interview ============
SHORTS["9"] = spec("sns_hrsd_interview_questions", [
    ("h", "H R S D interview tomorrow? Learn these three.", "HRSD interview tomorrow? Learn these three."),
    ("q1", "One. What is a C O E? A center of excellence, like payroll or benefits. Each has its own case table, extending the core H R case, so you can secure and report per area.",
           "One: what is a COE? A Center of Excellence, like Payroll or Benefits. Each has its own case table extending the core HR case, to secure and report per area."),
    ("q2", "Two. What is an H R profile? It holds employee H R data, separate from the user record, so only H R roles see it.",
           "Two: what is an HR profile? It holds employee HR data separate from the user record, so only HR roles see it."),
    ("q3", "Three. Why can't a system admin open H R cases? H R data is locked behind H R roles, and admin alone doesn't grant them.",
           "Three: why can't a system admin open HR cases? HR data is locked behind HR roles, and admin alone doesn't grant them."),
    ("q3b", "An admin can give themselves the role, but that's a deliberate, visible step. On purpose. I T shouldn't read H R cases by default.",
            "An admin can give themselves the role, but that's a deliberate, visible step. On purpose: IT shouldn't read HR cases by default."),
    ("end", "Full H R S D builds on my channel. Tap the related video.", "Full HRSD builds on my channel. Tap the related video."),
], dict(
    h=hook("HRSD INTERVIEW?", "3 QUESTIONS", AMBER, items=[("1  What is a COE?", NAVY), ("2  What is an HR profile?", NAVY),
                                                       ("3  Why can't admin see HR cases?", RED)]),
    q1=steps("Q1 · COE", "Center of Excellence", [("", "Core HR case", "the parent table", NAVY), ("", "Payroll case", "extends it", GREEN),
                                                  ("", "Benefits case", "extends it", GREEN)], footer="Secure + report per area"),
    q2=compare("Q2 · HR PROFILE", "Separate on purpose", ("User record", LIGHT, [("Name, email", None), ("Manager", None), ("Everyone uses it", None)]),
               ("HR profile", GREEN, [("Employee HR data", None), ("HR roles only", True)]), hl=1),
    q3=form("Q3 · ADMIN BLOCKED", "Admin ≠ HR access", "HR Case", [("Logged in as", "System Administrator", None, False), ("Result", "No access: HR role needed", RED, False)], kcol=RED,
            ring_i=1, ring_col=RED, footer="HR roles, not admin, open HR cases"),
    q3b=take("BY DESIGN", "Deliberate, visible step", "Admin can add the role,", "but it's a visible step", color=NAVY, kcol=NAVY,
             footer="IT shouldn't read HR cases by default"),
    end=end("HRSD tutorials", "Leave Request series"),
))

# ============ 10. CSA or CAD ============
SHORTS["10"] = spec("sns_csa_or_cad_first", [
    ("h", "Admin cert, or developer cert first?", "Admin cert, or developer cert first?"),
    ("csa", "My take, as a consultant. C S A first. It teaches you how the platform fits together. Tables, roles, forms, access controls, update sets.",
            "My take, as a consultant: CSA first. It teaches how the platform fits together: tables, roles, forms, ACLs, update sets."),
    ("why", "Developers who skip that write code for problems configuration already solves.",
            "Developers who skip that write code for problems configuration already solves."),
    ("cad", "Then C A D, once you've built something real, in a free developer instance.",
            "Then CAD, once you've built something real in a free developer instance."),
    ("hired", "And whichever you pick, what gets you hired is showing what you built. Not the badge.",
              "And whichever you pick, what gets you hired is showing what you built. Not the badge."),
    ("end", "Here's how to get your free instance. Tap the related video.", "Here's how to get your free instance. Tap the related video."),
], dict(
    h=hook("CSA or CAD?", "WHICH CERT FIRST?", AMBER, items=[("CSA · System Administrator", NAVY), ("CAD · Application Developer", GREEN)],
           sub="My take, as a consultant"),
    csa=steps("CSA FIRST", "How the platform fits", [("", "Tables + forms", "", NAVY), ("", "Roles + ACLs", "", NAVY),
                                                     ("", "Update sets", "", NAVY)], footer="Exam rules change: check ServiceNow University",
              footer_color=GREYT),
    why=take("WHY", "Config before code", "Skip the admin basics", "→ code for solved problems", color=AMBER, kcol=AMBER),
    cad=steps("THE ORDER", "My path", [("1", "CSA", "how it fits together", NAVY), ("2", "Build something real", "free developer instance", GREEN),
                                       ("3", "CAD", "then the developer cert", AMBER)], kcol=GREEN),
    hired=take("WHAT GETS YOU HIRED", "Not the badge", "Show what you built.", "Not the badge.", color=GREEN, kcol=GREEN),
    end=end("Free ServiceNow access (PDI)", "Career · certification"),
))

if __name__ == "__main__":
    k = sys.argv[1]
    sp = SHORTS[k]
    here = os.path.join(HERE, "s" + k.zfill(2))
    os.makedirs(here, exist_ok=True)
    print(render(sp["lines"], sp["scenes"], here, sp["base"]))
