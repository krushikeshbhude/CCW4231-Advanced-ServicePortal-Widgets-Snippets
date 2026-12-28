"""Explainer E1 graphics: 'ServiceNow AI Explained: Otto (Now Assist), AI Agents & AI Agent Studio (2027)'.
16:9 PPT style, reuses the Interview #1 helpers. One PNG per scene; scene keys sNNx follow the VO blocks.
Facts: channel-kit/explainers/E1_AI_Explained_VO_Script.md (official Brazil AI docs, Dec 26, 2026).
Usage: python e1_slides.py OUTDIR [scene_key ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iq1_slides as Q
from iq1_slides import (W, H, NAVY, GREEN, AMBER, DAMBER, LIGHT, GREYT, INK, WHITE, RED, PALE_RED, PALE_GREEN, PALE_AMBER,
                        F, put, tlen, card, chip, wrap, rows, center, tile, tip, contact)
from PIL import ImageDraw

DOCS = "Not demoed: from ServiceNow docs (Brazil, Dec 2026)"
def base(title=None, sub=None, foot=DOCS): return Q.base(title, sub, foot)

SC = {}
def sc(key):
    def deco(fn): SC[key] = fn; return fn
    return deco

def namecard(img, d, x, y, w, t, col, size=46):
    card(img, [x, y, x + w, y + 120], r=14, border=col, w=4)
    d.rectangle([x, y, x + 16, y + 120], fill=col)
    put(d, (x + 44, y + 34), t, size, NAVY)

def arrow(d, x0, y, x1, col=GREYT, w=8):
    d.line([x0, y, x1 - 26, y], fill=col, width=w)
    d.polygon([(x1, y), (x1 - 34, y - 22), (x1 - 34, y + 22)], fill=col)

def note(img, d, text, y, col=AMBER, label="NOTE"):
    tip(img, d, text, y=y, col=col, label=label)

# s01 cold open
@sc("s01a")
def _():
    img, d = base(foot=None)
    names = [("Now Assist", NAVY), ("ServiceNow Otto", GREEN), ("AI agent", NAVY), ("Agentic workflow", NAVY), ("AI Agent Studio", GREEN)]
    for i, (t, c) in enumerate(names):
        x = 120 + (i % 3) * 580 + (290 if i >= 3 else 0); y = 220 + (i // 3) * 190
        namecard(img, d, x, y, 520, t, c)
    center(d, 640, "?", 220, AMBER)
    center(d, 930, "Same thing? Different things? Renamed?", 48, GREYT, "i")
    return img
@sc("s01b")
def _():
    img, d = base("One simple map", "in about ten minutes")
    for i, (h, b, c) in enumerate([("What each is", ["Skills, agents, workflows, specialists"], NAVY),
                                   ("How they fit", ["The 5 layers of ServiceNow AI"], GREEN),
                                   ("What licence", ["Foundation, Advanced, Prime"], DAMBER),
                                   ("Where to start", ["A consultant's view"], NAVY)]):
        tile(img, d, [86 + i * 445, 330, 86 + i * 445 + 415, 640], h, b, c, 46, 36)
    return img

# s02 intro
@sc("s02a")
def _():
    img, d = base(foot=None)
    center(d, 250, "An explainer, not a demo", 84, INK)
    w = tlen(d, "NOT DEMOED: FROM SERVICENOW DOCS", 40) + 36
    chip(d, (W - w) / 2, 400, "NOT DEMOED: FROM SERVICENOW DOCS", AMBER, 40, NAVY)
    center(d, 520, "Source: ServiceNow Brazil AI documentation, updated Dec 26, 2026", 40, NAVY, "i")
    center(d, 600, "Links in the description · my own opinion is labelled \"My take\"", 36, GREYT, "i")
    return img

# s03 rename
@sc("s03a")
def _():
    img, d = base("The rename", "Brazil release (GA Nov 2026)")
    namecard(img, d, 200, 380, 560, "Now Assist", GREYT, 60)
    arrow(d, 800, 440, 1060, GREEN)
    namecard(img, d, 1100, 380, 620, "ServiceNow Otto", GREEN, 60)
    center(d, 600, "\"Now Assist introduced AI on the platform. ... there's a new name for the experience.\"", 34, NAVY, "i")
    center(d, 660, "ServiceNow Brazil docs", 30, GREYT, "i")
    center(d, 760, "Otto = the conversational AI platform built into ServiceNow workflows", 40, INK)
    return img
@sc("s03b")
def _():
    img, d = base("Same thing, two names", "what you'll see on an instance")
    rows(img, d, 290, [("", "ServiceNow Otto for IT Service Management", "plugin names", GREEN),
                       ("", "ServiceNow Otto panel", "in workspaces", GREEN),
                       ("", "Now Assist admin  [sn_nowassist_admin.nsa_admin]", "role names", AMBER),
                       ("", "\"Now Assist\" in older docs and pages", "still around", AMBER)], h=100, gap=22, size=38)
    note(img, d, "Interview tip: say both names. \"Otto, formerly Now Assist.\"", 820, GREEN, "TIP")
    return img

# s04 map
@sc("s04a")
def _():
    img, d = base("The map: 5 layers", "how the docs describe the ServiceNow AI experience")
    layers = [("Conversational layer", "Otto panel · Otto for Virtual Agent", GREEN),
              ("Generative AI skills  +  Agentic AI", "one task  ·  a goal across steps", NAVY),
              ("Search", "AI Search feeds both kinds of AI", NAVY),
              ("Data", "poor data = poor answers", NAVY),
              ("AI policy & governance", "the rules AI must follow", DAMBER)]
    for i, (a, b, c) in enumerate(layers):
        inset = 40 * i
        x0, x1, y = 300 - inset, W - 300 + inset, 250 + i * 135
        card(img, [x0, y, x1, y + 115], r=12, border=c, w=4)
        d.rectangle([x0, y, x0 + 16, y + 115], fill=c)
        put(d, (x0 + 50, y + 22), a, 44, c if c != AMBER else DAMBER)
        d.text((x0 + 50, y + 74), b, font=F(30, "i"), fill=GREYT)
    return img

# s05 skills
@sc("s05a")
def _():
    img, d = base("Generative AI skill", "one well-defined task, when you need it")
    for i, t in enumerate(["Summarize a case", "Draft resolution notes", "Recommend the next step"]):
        tile(img, d, [86 + i * 590, 290, 86 + i * 590 + 550, 470], t, [], GREEN, 46, 34)
    steps = ["You ask", "Prompt + record data", "LLM", "Result in the record"]
    for i, t in enumerate(steps):
        x = 120 + i * 440
        card(img, [x, 580, x + 360, 700], r=12, border=NAVY, w=3)
        w = tlen(d, t, 38); put(d, (x + (360 - w) / 2, 620), t, 38, NAVY)
        if i < 3: arrow(d, x + 372, 640, x + 432, GREYT, 6)
    return img
@sc("s05b")
def _():
    img, d = base("It hands control back", "you decide what to do with the result")
    tile(img, d, [86, 300, 900, 640], "Skill", ["Does its one job", "Returns the result to you", "You stay in control"], GREEN, 56, 40)
    tile(img, d, [1020, 300, W - 86, 640], "Managed in", ["AI Admin Hub", "turn skills on · configure · monitor usage"], NAVY, 56, 40)
    return img

# s06 agents
@sc("s06a")
def _():
    img, d = base("AI agent", "works toward a goal, not a single action")
    card(img, [86, 290, 860, 560], r=14, border=NAVY, w=4)
    center_x = 86 + (860 - 86) / 2
    for i, t in enumerate(["LLM instructions", "+", "tools"]):
        w = tlen(d, t, 60); put(d, (center_x - w / 2, 320 + i * 72), t, 60, NAVY if t != "+" else GREEN)
    for i, t in enumerate(["Web search", "Record operations", "Flows"]):
        y = 290 + i * 95
        card(img, [980, y, W - 86, y + 80], r=10, border=GREEN, w=3)
        put(d, (1010, y + 20), t, 38, INK)
    rows(img, d, 660, [("1", "Reason about the steps", "", NAVY), ("2", "Use tools to gather and act", "", NAVY),
                       ("3", "Adjust when things change", "", GREEN)], h=86, gap=14, size=36)
    return img

# s07 agentic workflow
@sc("s07a")
def _():
    img, d = base("Agentic workflow", "one or more agents carry a whole process")
    card(img, [300, 290, W - 300, 400], r=14, fill=NAVY, border=NAVY)
    center(d, 318, "Orchestrator", 56, WHITE)
    for i in range(3):
        x = 300 + i * 450
        d.line([x + 200, 400, x + 200, 500], fill=GREYT, width=6)
        card(img, [x, 500, x + 420, 640], r=12, border=GREEN, w=4)
        put(d, (x + 120, 546), f"AI agent {i + 1}", 42, NAVY)
    center(d, 720, "The Orchestrator coordinates the agents so they work together", 40, INK, "i")
    return img
@sc("s07b")
def _():
    img, d = base("Example from the docs", "a password reset, four agents")
    for i, (n, t) in enumerate([("1", "Interpret the request"), ("2", "Verify the account"), ("3", "Security check"), ("4", "Reset & notify")]):
        x = 86 + i * 445
        card(img, [x, 360, x + 405, 600], r=14, border=GREEN if i == 3 else NAVY, w=4)
        d.ellipse([x + 30, 390, x + 110, 470], fill=NAVY)
        fw = d.textlength(n, font=F(48)); d.text((x + 70 - fw / 2, 400), n, font=F(48), fill=WHITE)
        for j, ln in enumerate(wrap(d, t, F(40), 345)):
            d.text((x + 30, 500 + j * 46), ln, font=F(40), fill=INK)
    center(d, 680, "Four agents · one agentic workflow · coordinated by the Orchestrator", 40, NAVY, "i")
    return img

# s08 decision
@sc("s08a")
def _():
    img, d = base("Skill or agentic workflow?", "the rule from the docs")
    tile(img, d, [86, 290, 930, 720], "Generative AI skill", ["One predictable task", "A person starts it and reviews it",
                                                          "Quick, measurable first win"], GREEN, 54, 40)
    tile(img, d, [990, 290, W - 86, 720], "Agentic workflow", ["Several coordinated steps", "Decisions depend on conditions",
                                                            "Work crosses systems"], NAVY, 54, 40)
    return img
@sc("s08b")
def _():
    img, d = base("Example: a service request")
    card(img, [86, 300, W - 86, 440], r=14, border=GREEN, w=4)
    put(d, (126, 336), "Skill:", 48, GREEN); put(d, (300, 340), "drafts a reply when you ask", 44, INK)
    card(img, [86, 480, W - 86, 620], r=14, border=NAVY, w=4)
    put(d, (126, 516), "Workflow:", 48, NAVY); put(d, (380, 520), "interpret → gather → act → report back", 44, INK)
    note(img, d, "Not competitors: skills are the building blocks, agents coordinate them.", 720, GREEN, "KEY POINT")
    return img

# s09 AI Agent Studio
@sc("s09a")
def _():
    img, d = base("AI Agent Studio", "where you build, test and manage agents and agentic workflows")
    put(d, (86, 290), "Guided setup", 48, NAVY)
    for i, t in enumerate(["Instructions", "Tools", "Access controls", "Triggers", "Where it appears"]):
        y = 370 + i * 100
        card(img, [86, y, 900, y + 80], r=10, border=LIGHT)
        d.rectangle([86, y, 100, y + 80], fill=GREEN)
        put(d, (130, y + 20), t, 38, INK)
    tile(img, d, [1000, 370, W - 86, 760], "Install first", ["ServiceNow Otto AI agents plugin", "Role: AI Agent admin", "[sn_aia_admin]"], NAVY, 46, 36)
    return img
@sc("s09b")
def _():
    img, d = base("Five steps", "from the AI Agent Studio docs")
    rows(img, d, 280, [("1", "Create the agentic workflow", "defines the problem", NAVY), ("2", "Create the AI agents", "do the tasks", NAVY),
                       ("3", "Test", "single runs", GREEN), ("4", "Evaluate", "across many runs", GREEN),
                       ("5", "Deploy", "to your organization", DAMBER)], h=96, gap=18, size=40)
    return img

# s10 automation opportunities
@sc("s10a")
def _():
    img, d = base("Automation opportunities", "on the AI Agent Studio home page · from AI Agent Advisor")
    card(img, [86, 300, W - 86, 640], r=14)
    for j, (h, x) in enumerate([("Opportunity", 126), ("Est. time saving", 900), ("Est. cost saving", 1380)]):
        put(d, (x, 330), h, 34, GREYT)
    for i, t in enumerate(["Opportunity A", "Opportunity B", "Opportunity C"]):
        y = 400 + i * 76
        d.line([106, y - 8, W - 106, y - 8], fill=LIGHT, width=2)
        put(d, (126, y + 8), t, 36, INK)
        for x in (900, 1380):
            d.rounded_rectangle([x, y + 10, x + 260, y + 44], 8, fill=LIGHT)
    d.text((96, 660), "Illustrative layout, no real figures", font=F(26, "i"), fill=GREYT)
    return img
@sc("s10b")
def _():
    img, d = base("Read the small print", "the docs say it too")
    card(img, [86, 300, W - 86, 560], r=14, fill=PALE_AMBER, border=AMBER, w=4)
    for i, ln in enumerate(["\"The figure is an annualized projection rather than a measured result.\"",
                            "Big number = lots of records, not a big saving per record."]):
        put(d, (126, 340 + i * 90), ln, 42, NAVY)
    note(img, d, "Use the list to pick candidates. Build the business case yourself.", 700, GREEN, "MY TAKE")
    return img

# s11 Skill Kit vs Agent Studio
@sc("s11a")
def _():
    img, d = base("Two builder tools", "don't mix them up")
    tile(img, d, [86, 290, 930, 740], "AI Skill Kit", ["Build or customize a skill", "Prompt editor · visual builder", "Evaluation tools",
                                                    "For ONE task"], GREEN, 56, 40)
    tile(img, d, [990, 290, W - 86, 740], "AI Agent Studio", ["Build agents & agentic workflows", "Tools · triggers · access", "Testing & evaluation",
                                                           "For a GOAL across steps"], NAVY, 56, 40)
    return img

# s12 AI specialists
@sc("s12a")
def _():
    img, d = base("AI specialists", "the Autonomous Workforce: a role, not a task")
    rows(img, d, 290, [("", "Own end-to-end work", "outcome, not one step", NAVY), ("", "Run as a user record", "actions are auditable", GREEN),
                       ("", "Least-privilege access", "inherited automatically", GREEN), ("", "Aligned to a job role", "managed next to people", NAVY)],
         h=100, gap=22, size=40)
    return img
@sc("s12b")
def _():
    img, d = base("Examples from the docs", "availability varies by product, release and licence")
    for i, t in enumerate(["L1 IT Service Desk AI Specialist", "AIOps specialist", "CRM Case Management AI Specialist"]):
        y = 300 + i * 130
        card(img, [86, y, W - 86, y + 105], r=12, border=NAVY, w=3)
        put(d, (126, y + 30), t, 44, NAVY)
    note(img, d, "Access through your ServiceNow account manager: not on every instance.", 760, AMBER, "NOTE")
    return img

# s13 tiers
@sc("s13a")
def _():
    img, d = base("Licensing: three tiers", "ServiceNow product tiers in the Brazil docs")
    for i, (h, b, c) in enumerate([("Foundation", ["AI skills", "Routine AI agents"], NAVY),
                                   ("Advanced", ["+ Agentic workflows"], GREEN),
                                   ("Prime", ["+ Autonomous AI workforce", "(AI specialists)"], DAMBER)]):
        tile(img, d, [86 + i * 590, 300 + (2 - i) * 40, 86 + i * 590 + 550, 760], h, b, c, 60, 42)
    return img
@sc("s13b")
def _():
    img, d = base("The detail that matters", "Now Assist AI agents, by tier")
    card(img, [86, 300, 930, 600], r=14, border=NAVY, w=4)
    put(d, (126, 330), "Foundation & Advanced", 46, NAVY)
    for j, ln in enumerate(wrap(d, "Configure the ready-made (out-of-the-box) agents", F(40, "r"), 760)):
        d.text((126, 410 + j * 52), ln, font=F(40, "r"), fill=INK)
    card(img, [990, 300, W - 86, 600], r=14, border=AMBER, w=4)
    put(d, (1030, 330), "Prime", 46, DAMBER)
    for j, ln in enumerate(wrap(d, "Build brand-new agents from natural-language instructions", F(40, "r"), 760)):
        d.text((1030, 410 + j * 52), ln, font=F(40, "r"), fill=INK)
    note(img, d, "Entitlements vary by contract: confirm with the account team before you promise anything.", 700, AMBER, "CHECK")
    return img

# s14 users + governance
@sc("s14a")
def _():
    img, d = base("Where users meet it")
    tile(img, d, [86, 260, 930, 700], "Otto panel", ["Inside workspaces", "Help on the record you're on"], GREEN, 56, 40)
    tile(img, d, [990, 260, W - 86, 700], "Otto for Virtual Agent", ["Portal · mobile · Teams · Slack", "Set up as assistants in", "Assistant Designer"], NAVY, 56, 40)
    return img
@sc("s14b")
def _():
    img, d = base("How it's governed")
    for i, (h, b, c) in enumerate([("AI Guardian", ["Offensive content", "Prompt injection"], NAVY),
                                   ("Control Tower", ["Discovers & governs AI assets", "In every tier"], GREEN),
                                   ("MCP client & server", ["Work with tools and agents", "outside ServiceNow"], DAMBER)]):
        tile(img, d, [86 + i * 590, 260, 86 + i * 590 + 550, 680], h, b, c, 50, 38)
    return img

# s15 upgrade watch-out
@sc("s15a")
def _():
    img, d = base("Upgrade watch-out", "from the December 2026 release")
    card(img, [86, 270, W - 86, 420], r=14, fill=PALE_RED, border=RED, w=4)
    center(d, 310, "Many AI assets are OFF by default", 60, RED)
    rows(img, d, 470, [("", "Generative AI skills", "turn on in AI Admin Hub", NAVY),
                       ("", "Agents · agentic workflows · AI specialists", "turn on in AI Agent Studio", NAVY),
                       ("", "Already using them?", "they stay on", GREEN)], h=100, gap=20, size=40)
    return img

# s16 my take + recap + end
@sc("s16a")
def _():
    img, d = base("My take: where to start", foot=None)
    chip(d, W - 86 - 220, 90, "MY TAKE", GREEN, 34)
    rows(img, d, 260, [("1", "Fix your data first", "current knowledge, clean catalog", NAVY), ("2", "Switch on one skill", "e.g. case summaries, measure it", GREEN),
                       ("3", "Then one agentic workflow", "high volume, low risk", NAVY), ("4", "Keep a human reviewing", "the docs say so too", DAMBER)],
         h=110, gap=22, size=42)
    return img
@sc("s16b")
def _():
    img, d = base("The map", "every term in one place")
    items = [("Otto (formerly Now Assist)", "the AI experience", GREEN), ("Skill", "one task", NAVY), ("AI agent", "a goal, with tools", NAVY),
             ("Agentic workflow", "agents + Orchestrator", NAVY), ("AI Skill Kit / AI Agent Studio", "where you build", GREEN),
             ("AI specialist", "a whole role", DAMBER)]
    for i, (a, b, c) in enumerate(items):
        x, y = 86 + (i % 2) * 890, 270 + (i // 2) * 200
        card(img, [x, y, x + 860, y + 170], r=12, border=c, w=4)
        d.rectangle([x, y, x + 16, y + 170], fill=c)
        put(d, (x + 46, y + 32), a, 46, c if c != AMBER else DAMBER)
        d.text((x + 46, y + 100), b, font=F(36, "i"), fill=GREYT)
    return img
@sc("s16c")
def _():
    img, d = base("Which piece next?", "tell me in the comments", foot=None)
    tile(img, d, [86, 330, 930, 640], "Interview #1", ["15 Client Script & UI Policy questions"], GREEN, 50, 38)
    tile(img, d, [990, 330, W - 86, 640], "HRSD Leave Request series", ["Build a real HRSD app, step by step"], NAVY, 50, 38)
    center(d, 760, "Thanks for watching ServiceNow Simplified", 46, NAVY)
    return img

ORDER = sorted(SC, key=lambda k: (int(k[1:3]), k[3:]))

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    keys = sys.argv[2:] or ORDER
    for k in keys:
        SC[k]().convert("RGB").save(os.path.join(out, k + ".png"))
    contact(out, keys)
    print(len(keys), "scenes ->", out)
