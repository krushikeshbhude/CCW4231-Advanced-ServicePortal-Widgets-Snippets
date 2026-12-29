"""Explainer E2 graphics: 'ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)'.
16:9 PPT style, reuses the Interview #1 / E1 helpers. One PNG per scene; scene keys sNNx follow the VO blocks.
Facts: channel-kit/explainers/E2_Brazil_Release_VO_Script.md (official Brazil docs PDFs, Dec 26-28, 2026).
Usage: python e2_slides.py OUTDIR [scene_key ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iq1_slides as Q
from iq1_slides import (W, H, NAVY, GREEN, AMBER, DAMBER, LIGHT, GREYT, INK, WHITE, RED, PALE_RED, PALE_GREEN, PALE_AMBER,
                        F, put, tlen, card, chip, rows, center, tile, tip, code, contact)
from e1_slides import namecard, arrow, note

DOCS = "Not demoed: from ServiceNow docs (Brazil, Dec 2026)"
def base(title=None, sub=None, foot=DOCS): return Q.base(title, sub, foot)

SC = {}
def sc(key):
    def deco(fn): SC[key] = fn; return fn
    return deco

def bar(img, d, x, y, w, h, head, sub, col, hs=44, ss=32):
    card(img, [x, y, x + w, y + h], r=12, border=col, w=4)
    d.rectangle([x, y, x + 16, y + h], fill=col)
    put(d, (x + 46, y + (h / 2 - hs * 0.95 if sub else h / 2 - hs * 0.62)), head, hs, col if col != AMBER else DAMBER)
    if sub: d.text((x + 46, y + h / 2 + 8), sub, font=F(ss, "i"), fill=GREYT)

# s01 cold open
@sc("s01a")
def _():
    img, d = base(foot=None)
    center(d, 200, "UPGRADING TO BRAZIL?", 110, NAVY)
    w = tlen(d, "BEFORE YOU UPGRADE", 40) + 36
    chip(d, (W - w) / 2, 350, "BEFORE YOU UPGRADE", AMBER, 40, NAVY)
    for i, (t, c) in enumerate([("Security", RED), ("Developers", NAVY), ("Admins", GREEN)]):
        tile(img, d, [150 + i * 560, 500, 150 + i * 560 + 500, 760], t, [], c, 64)
    return img
@sc("s01b")
def _():
    img, d = base("What can break", "and the order we'll cover it in")
    rows(img, d, 290, [("1", "Security", "integrations and access", RED), ("2", "Development", "IDE, Build Agent, sandboxes", NAVY),
                       ("3", "Admin and user changes", "what people will notice", GREEN), ("4", "Deprecations", "what to plan for", DAMBER)],
         h=110, gap=24, size=44)
    return img

# s02 intro
@sc("s02a")
def _():
    img, d = base(foot=None)
    center(d, 230, "An explainer, not a demo", 84, INK)
    w = tlen(d, "NOT DEMOED: FROM SERVICENOW DOCS", 40) + 36
    chip(d, (W - w) / 2, 380, "NOT DEMOED: FROM SERVICENOW DOCS", AMBER, 40, NAVY)
    center(d, 500, "Source: ServiceNow Brazil documentation (PDF editions), updated Dec 2026", 40, NAVY, "i")
    center(d, 580, "Links in the description · my own opinion is labelled \"My take\"", 36, GREYT, "i")
    tile(img, d, [560, 700, W - 560, 900], "AI side of Brazil?", ["Otto, agents, licensing: separate video"], GREEN, 40, 32)
    return img

# s03 release notes
@sc("s03a")
def _():
    img, d = base("Read the notes for YOUR path", "combined release notes per upgrade path")
    for i, t in enumerate(["Upgrade from Australia", "Upgrade from Zurich", "Upgrade from Yokohama"]):
        namecard(img, d, 120, 290 + i * 160, 760, t, NAVY, 44)
        arrow(d, 900, 350 + i * 160, 1120, GREYT, 6)
    tile(img, d, [1150, 300, W - 86, 740], "Combined release notes", ["Everything from your version up to Brazil", "Skipping releases? Read these, not just the Brazil page"], GREEN, 46, 34)
    return img
@sc("s03b")
def _():
    img, d = base("Brazil keeps moving", "some changes only apply from a specific patch")
    for i, t in enumerate(["Patch 1", "Patch 2", "Patch 3", "Patch 4"]):
        x = 140 + i * 430
        card(img, [x, 400, x + 340, 540], r=14, border=NAVY, w=4)
        w = tlen(d, t, 50); put(d, (x + (340 - w) / 2, 438), t, 50, NAVY)
        if i < 3: arrow(d, x + 350, 470, x + 420, GREYT, 6)
    note(img, d, "In this video, patch-specific changes always name their patch.", 680, AMBER, "NOTE")
    return img

# s04 basic auth
@sc("s04a")
def _():
    img, d = base("Basic authentication", "username + password on every API call")
    card(img, [86, 270, W - 86, 420], r=14, fill=PALE_AMBER, border=AMBER, w=4)
    center(d, 305, "Being prepared for future deprecation", 60, NAVY)
    center(d, 480, "Starting with Brazil, migrate your integrations to:", 42, INK)
    for i, t in enumerate(["OAuth 2.0", "Mutual TLS", "Federated tokens"]):
        tile(img, d, [150 + i * 560, 580, 150 + i * 560 + 500, 760], t, [], GREEN, 60)
    return img
@sc("s04b")
def _():
    img, d = base("Need a shared secret?", "the docs' recommendation")
    tile(img, d, [86, 300, 900, 640], "API key or HMAC token", ["instead of a username and password"], NAVY, 52, 38)
    put(d, (930, 430), "+", 90, GREEN)
    tile(img, d, [1020, 300, W - 86, 640], "API access policy", ["decides which APIs it may call"], GREEN, 52, 38)
    note(img, d, "Basic auth still works until a future release, with restrictions.", 760, AMBER, "NOTE")
    return img

# s05 restriction page
@sc("s05a")
def _():
    img, d = base("Basic Auth Restriction page", "All > Basic Auth Restriction · security_admin to change it")
    card(img, [86, 270, W - 86, 860], r=14)
    for i, (t, on) in enumerate([("Feature toggle", True), ("Enforcement toggle", False)]):
        x = 140 + i * 560
        put(d, (x, 310), t, 38, NAVY)
        c = GREEN if on else LIGHT
        d.rounded_rectangle([x + 380, 310, x + 470, 356], 23, fill=c)
        d.ellipse([x + (426 if on else 384), 314, x + (466 if on else 424), 352], fill=WHITE)
    cols = [("User", 140), ("Usage count", 620), ("Last seen", 960), ("Decision", 1320)]
    d.rectangle([110, 410, W - 110, 470], fill=LIGHT)
    for t, x in cols: put(d, (x, 422), t, 32, NAVY)
    for r in range(4):
        y = 500 + r * 80
        for _, x in cols: d.rounded_rectangle([x, y, x + 240, y + 26], 13, fill=LIGHT)
    d.text((110, 820), "Illustrative layout, no real data", font=F(28, "i"), fill=GREYT)
    return img
@sc("s05b")
def _():
    img, d = base("Two modes", "what enforcement actually does")
    tile(img, d, [86, 290, 900, 620], "Tracking mode", ["Records which accounts use basic auth", "Blocks nothing"], GREEN, 52, 38)
    tile(img, d, [1020, 290, W - 86, 620], "Enforcing mode", ["Blocks basic auth requests", "unless the account is on the allow-list"], RED, 52, 38)
    rows(img, d, 680, [("", "Allowed: Web Service Access Only · valid MFA one-time password · snc_basic_auth_api_access role", "", NAVY)],
         h=100, size=34)
    return img

# s06 decisions
@sc("s06a")
def _():
    img, d = base("Decide per account", "Identified Users: one decision each")
    rows(img, d, 270, [("", "Maintain current login", "API + UI allowed", GREEN), ("", "Revoke Basic Auth API login", "UI login only", RED),
                       ("", "Convert to web service access only", "API only, no UI", NAVY), ("", "Apply default from system property", "global default", GREYT)],
         h=105, gap=20, size=42)
    return img
@sc("s06b")
def _():
    img, d = base("New vs upgraded instances", "basic auth behaves differently")
    tile(img, d, [86, 290, 900, 640], "Newly provisioned", ["Restricted by default", "Stricter enforcement"], RED, 52, 38)
    tile(img, d, [1020, 290, W - 86, 640], "Upgraded", ["Existing integrations may keep working", "Restrictions applied gradually"], GREEN, 52, 38)
    note(img, d, "Test your integrations on a fresh instance, not just an upgraded one.", 760, AMBER, "TIP")
    return img

# s07 getRefRecord
@sc("s07a")
def _():
    img, d = base("Cross-scope getRefRecord()", "a security property developers should know")
    code(img, d, [86, 270, W - 86, 400], ["glide.script.enforce_scope_checks_on_get_ref_record"], size=40)
    namecard(img, d, 200, 500, 520, "Scope A", NAVY, 48)
    arrow(d, 760, 560, 1140, AMBER)
    put(d, (880, 480), "getRefRecord()", 36, DAMBER)
    namecard(img, d, 1180, 500, 520, "Scope B", NAVY, 48)
    center(d, 720, "Follows cross-scope access rules consistently", 44, INK)
    return img
@sc("s07b")
def _():
    img, d = base("Default value", "starting with Brazil")
    tile(img, d, [86, 290, 900, 620], "New instances", ["true", "check is on"], GREEN, 56, 44)
    tile(img, d, [1020, 290, W - 86, 620], "Upgraded instances", ["false", "you opt in"], DAMBER, 56, 44)
    note(img, d, "Scoped app reads another scope's records? Test with the check on.", 740, AMBER, "TIP")
    return img

# s08 search, audit, signing
@sc("s08a")
def _():
    img, d = base("Three smaller security changes")
    rows(img, d, 260, [("1", "Zing search honours column-level read ACLs", "fewer results can be by design", NAVY),
                       ("2", "Audit written right after the record changes", "cancelled transactions lose less", GREEN),
                       ("3", "JWT signing key: ES256 available", "default stays RS256", NAVY)], h=130, gap=30, size=42)
    note(img, d, "Edge Encryption proxy: Java 21 or later (Java 17 no longer supported).", 820, AMBER, "NOTE")
    return img

# s09 API access policies
@sc("s09a")
def _():
    img, d = base("API access policy", "restricts inbound APIs by authentication type")
    rows(img, d, 270, [("", "REST API", "global policy or per API", NAVY), ("", "SOAP API", "global policy or per API", NAVY),
                       ("", "System / Export processors", "auth profiles", GREEN)], h=115, gap=24, size=46)
    note(img, d, "Give an integration an API key? Also decide which APIs it may call.", 780, GREEN, "HABIT")
    return img

# s10 IDE + Build Agent
@sc("s10a")
def _():
    img, d = base("Developers", "tools on a Brazil instance")
    tile(img, d, [86, 290, 900, 640], "ServiceNow IDE", ["Active by default on Brazil", "Update to the latest version (sn_glider)"], NAVY, 52, 38)
    tile(img, d, [1020, 290, W - 86, 640], "Build Agent", ["Generates an app from a description", "In ServiceNow Studio and the IDE"], GREEN, 52, 38)
    return img
@sc("s10b")
def _():
    img, d = base("Build Agent: check first", "before you promise it on a project")
    rows(img, d, 290, [("1", "Separately entitled", "check your licence", DAMBER),
                       ("2", "Skills off by default after install", "Premium", NAVY),
                       ("3", "Admin turns them on in AI Admin Hub", "Trial: on by default", GREEN)], h=120, gap=28, size=44)
    return img

# s11 sandboxes
@sc("s11a")
def _():
    img, d = base("Developer Sandboxes", "a personal space on a shared dev instance")
    tile(img, d, [86, 290, 900, 660], "4 free sandboxes", ["Production AND non-production on Brazil", "Run licence setup from production"], GREEN, 52, 36)
    tile(img, d, [1020, 290, W - 86, 660], "Up to 34", ["Free + purchased sandboxes on one instance"], NAVY, 52, 36)
    return img
@sc("s11b")
def _():
    img, d = base("Patch changes", "Developer Sandboxes")
    rows(img, d, 270, [("2", "Patch 2: not enabled automatically", "set glide.dev_sandbox.enabled = true", NAVY),
                       ("3", "Patch 3: upgrades keep sandboxes", "no longer retired", GREEN)], h=130, gap=30, size=42)
    card(img, [86, 620, W - 86, 760], r=14, fill=PALE_RED, border=RED, w=4)
    center(d, 660, "Clones still retire sandboxes: save your work first", 48, RED)
    return img

# s12 workspace builder
@sc("s12a")
def _():
    img, d = base("Workspace Builder or UI Builder?")
    tile(img, d, [86, 280, 900, 660], "Workspace Builder", ["Workspaces built starting with Brazil", "Edit home, list pages, record side panel in a preview canvas"], GREEN, 50, 36)
    tile(img, d, [1020, 280, W - 86, 660], "UI Builder", ["Workspaces created before Brazil", "More control and configuration"], NAVY, 50, 36)
    note(img, d, "UI Builder also has a new layout system in Brazil: check which one a page uses.", 780, AMBER, "TIP")
    return img

# s13 next experience
@sc("s13a")
def _():
    img, d = base("Next Experience is the default", "what happens to your instance")
    rows(img, d, 270, [("", "New customer on Brazil", "on by default", GREEN), ("", "Upgrade, no big UI customisation", "turned on at upgrade", GREEN),
                       ("", "Upgrade with UI customisation", "review the impact first", DAMBER)], h=120, gap=26, size=44)
    note(img, d, "Don't switch Next Experience on or off before you know what it changes.", 780, AMBER, "DOCS")
    return img

# s14 date format, search, upgrade console
@sc("s14a")
def _():
    img, d = base("What users and admins will notice")
    for i, (h, b, c) in enumerate([("Date & time format", ["Also in Preferences > Language & Region", "not only the user profile"], NAVY),
                                   ("AI Search for Next Experience", ["Installed and enabled automatically", "skip the old migration steps"], GREEN),
                                   ("Upgrade Console", ["Install it from the ServiceNow Store"], NAVY)]):
        tile(img, d, [86 + i * 590, 290, 86 + i * 590 + 560, 720], h, b, c, 42, 34)
    return img

# s15 deprecations
@sc("s15a")
def _():
    img, d = base("Prepared for future deprecation", "hidden on new instances · still supported · gone in a future release")
    rows(img, d, 280, [("", "Basic authentication", "→ OAuth 2.0 / mTLS / federated", RED),
                       ("", "Virtual Agent for NLU", "hidden on new instances", DAMBER),
                       ("", "User Registration Request plugin", "→ External User Self-Registration", DAMBER)], h=115, gap=24, size=42)
    return img
@sc("s15b")
def _():
    img, d = base("Already deprecated", "localization framework script")
    code(img, d, [86, 290, W - 86, 520], ["// deprecated in Brazil", "getFinalJSON()", "// use instead", "build()"], bad=(1,), good=(3,), size=44)
    note(img, d, "Search your scripts for getFinalJSON before you upgrade.", 640, AMBER, "TIP")
    return img

# s16 my take
@sc("s16a")
def _():
    img, d = base("My take: your Brazil checklist", foot=None)
    chip(d, W - 86 - 220, 90, "MY TAKE", GREEN, 34)
    rows(img, d, 240, [("1", "Run Basic Auth Restriction in tracking mode", "read who shows up", NAVY),
                       ("2", "Move integrations to OAuth 2.0", "before enforcement", GREEN),
                       ("3", "Test scoped apps with getRefRecord check on", "like a new instance", NAVY),
                       ("4", "Save sandbox work before any clone", "", DAMBER),
                       ("5", "Read the combined notes for your path", "not just this video", NAVY)], h=108, gap=18, size=40)
    return img

# s17 recap + next
@sc("s17a")
def _():
    img, d = base("Brazil in one line")
    rows(img, d, 280, [("", "Basic auth is on its way out", "", RED), ("", "New instances are stricter than upgraded ones", "", NAVY),
                       ("", "Some developer tools changed how they're switched on", "", GREEN)], h=120, gap=28, size=46)
    return img
@sc("s17b")
def _():
    img, d = base("What's next", "tell me in the comments", foot=None)
    tile(img, d, [86, 330, 930, 640], "HRSD Ep 3.2", ["Basic auth → OAuth 2.0, step by step"], GREEN, 50, 38)
    tile(img, d, [990, 330, W - 86, 640], "ServiceNow AI Explained", ["Otto, agents and licensing"], NAVY, 50, 38)
    center(d, 760, "Which Brazil change hits your project first?", 46, NAVY)
    return img

ORDER = sorted(SC, key=lambda k: (int(k[1:3]), k[3:]))

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    keys = sys.argv[2:] or ORDER
    for k in keys:
        SC[k]().convert("RGB").save(os.path.join(out, k + ".png"))
    contact(out, keys)
    print(len(keys), "scenes ->", out)
