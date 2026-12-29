"""Explainer E2 Shorts (PPT style, Kokoro am_puck), from the E2 script (official Brazil docs PDFs, Dec 2026).
Related video = E2 'ServiceNow Brazil Release Explained'. Usage: SNS_KOKORO=/path/to/model_dir python e2_shorts.py A..D [preview]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import iq1_shorts  # noqa: F401  (switches the Shorts pipeline to Kokoro am_puck)
from plan10_shorts import hook, steps, compare, take, codes, end, spec, GREEN, NAVY, AMBER, RED, LIGHT
from pptstyle import render

END = lambda: end("Explainer · Brazil release", "devs & admins")
DOCS = "From ServiceNow Brazil docs (Dec 2026)"
SH = {}

SH["A"] = spec("sns_e2_basic_auth_going_away", [
    ("h", "Still using basic auth for your ServiceNow integrations? Brazil changes that.", "Still using basic auth for your ServiceNow integrations? Brazil changes that."),
    ("d", "Basic authentication is being prepared for future deprecation. It still works, but with restrictions.",
          "Basic authentication is being prepared for future deprecation. It still works, but with restrictions."),
    ("m", "The docs say migrate to O Auth 2 point 0, mutual T L S, or federated tokens.",
          "The docs say: migrate to OAuth 2.0, mutual TLS, or federated tokens."),
    ("s", "Need a shared secret? Use an API key or H Mac token, with an API access policy.",
          "Need a shared secret? Use an API key or HMAC token, with an API access policy."),
    ("t", "And new instances restrict basic auth by default. So test on a fresh instance.",
          "And new instances restrict basic auth by default. So test on a fresh instance."),
    ("end", "All the Brazil changes are in my explainer. Tap the related video.", "All the Brazil changes are in my explainer. Tap the related video."),
], dict(
    h=hook("BASIC AUTH?", "SERVICENOW BRAZIL", AMBER, items=[("Username + password", RED), ("on every API call", LIGHT)], sub=DOCS),
    d=take("BRAZIL RELEASE", "On its way out", "Prepared for", "future deprecation", color=AMBER, kcol=AMBER, footer="Still works, with restrictions"),
    m=steps("MIGRATE TO", "The recommended options", [("1", "OAuth 2.0", "", GREEN), ("2", "Mutual TLS", "", GREEN), ("3", "Federated tokens", "", GREEN)]),
    s=steps("SHARED SECRET?", "If you really need one", [("", "API key or HMAC token", "not username + password", NAVY), ("", "+ API access policy", "which APIs it may call", GREEN)]),
    t=take("TEST TIP", "New instances", "Restricted", "by default", color=RED, kcol=RED, footer="Test on a fresh instance"),
    end=END(),
))

SH["B"] = spec("sns_e2_basic_auth_restriction", [
    ("h", "Which accounts still use basic auth on your instance? ServiceNow now shows you.", "Which accounts still use basic auth on your instance? ServiceNow now shows you."),
    ("p", "Brazil has a Basic Auth Restriction page. You need security admin to change it.",
          "Brazil has a Basic Auth Restriction page. You need security_admin to change it."),
    ("m", "In tracking mode, it only records who uses basic auth. In enforcing mode, it blocks them.",
          "In tracking mode, it only records who uses basic auth. In enforcing mode, it blocks them."),
    ("a", "Unless the account is web service access only, has a valid multi-factor one-time password, or has the exception role.",
          "Unless the account is web service access only, has a valid MFA one-time password, or has the exception role."),
    ("t", "My tip. Run it in tracking mode first, and read who shows up.", "My tip: run it in tracking mode first, and read who shows up."),
    ("end", "All the Brazil changes are in my explainer. Tap the related video.", "All the Brazil changes are in my explainer. Tap the related video."),
], dict(
    h=hook("WHO USES IT?", "BASIC AUTH ON YOUR INSTANCE", AMBER, items=[("Integration user 1", LIGHT), ("Integration user 2", LIGHT), ("?", AMBER)], sub=DOCS),
    p=take("NEW IN BRAZIL", "Basic Auth Restriction", "All > Basic Auth", "Restriction", footer="security_admin to change it", color=NAVY, kcol=NAVY),
    m=compare("TWO MODES", "Track or enforce", ("Tracking", GREEN, [("Records usage", True), ("Blocks nothing", True)]),
              ("Enforcing", RED, [("Blocks basic auth", True), ("Except allow-list", None)])),
    a=steps("ALLOW-LIST", "Still allowed when enforcing", [("", "Web service access only", "", NAVY), ("", "Valid MFA one-time password", "", NAVY),
                                                          ("", "snc_basic_auth_api_access", "exception role", GREEN)]),
    t=take("MY TIP", "Start safe", "Tracking mode", "first", footer="then read who shows up"),
    end=END(),
))

SH["C"] = spec("sns_e2_getrefrecord_scope_check", [
    ("h", "Scoped app reads records from another scope? On new instances, this property is on.",
          "Scoped app reads records from another scope? On new instances, this property is on."),
    ("c", "It makes getRefRecord follow cross-scope access rules consistently.", "It makes getRefRecord() follow cross-scope access rules consistently."),
    ("v", "Starting with Brazil, it's true on new instances. On upgraded instances, it's false, so you opt in.",
          "Starting with Brazil, it's true on new instances. On upgraded instances it's false, so you opt in."),
    ("t", "If your app reads another scope's records, test with the check on. That's where every new instance will be.",
          "If your app reads another scope's records, test with the check on. That's where every new instance will be."),
    ("end", "All the Brazil changes are in my explainer. Tap the related video.", "All the Brazil changes are in my explainer. Tap the related video."),
], dict(
    h=hook("NEW INSTANCE?", "CROSS-SCOPE CHECK", AMBER, items=[("Old instance: works", GREEN), ("New instance: check ON", RED)], sub=DOCS),
    c=codes("THE PROPERTY", "Cross-scope check", ["glide.script.", "enforce_scope_checks_", "on_get_ref_record", "", "// applies to", "current.ref.getRefRecord()"],
            [(0.0, {0, 1, 2}), (0.5, {5})], ctitle="System property", size=34),
    v=compare("DEFAULT", "New vs upgraded", ("New", GREEN, [("true", True), ("check on", None)]),
              ("Upgraded", AMBER, [("false", True), ("you opt in", None)])),
    t=take("TEST TIP", "Before you ship", "Test with", "the check ON", footer="like a new instance"),
    end=END(),
))

SH["D"] = spec("sns_e2_developer_sandboxes_patches", [
    ("h", "Using Developer Sandboxes on Brazil? Two patches changed how they behave.", "Using Developer Sandboxes on Brazil? Two patches changed how they behave."),
    ("f", "Brazil gives you four free sandboxes. Production and non-production must both be on Brazil.",
          "Brazil gives you four free sandboxes. Production and non-production must both be on Brazil."),
    ("p2", "From Patch 2, they're not switched on automatically. Set glide dot dev sandbox dot enabled to true first.",
           "From Patch 2, they're not switched on automatically. Set glide.dev_sandbox.enabled to true first."),
    ("p3", "From Patch 3, upgrades keep your sandboxes. But clones still retire them, so save your work first.",
           "From Patch 3, upgrades keep your sandboxes. But clones still retire them, so save your work first."),
    ("end", "All the Brazil changes are in my explainer. Tap the related video.", "All the Brazil changes are in my explainer. Tap the related video."),
], dict(
    h=hook("SANDBOXES?", "BRAZIL PATCH CHANGES", AMBER, items=[("Patch 2", NAVY), ("Patch 3", GREEN)], sub=DOCS),
    f=take("BRAZIL", "Free sandboxes", "4 free", "sandboxes", footer="Prod + non-prod on Brazil"),
    p2=steps("PATCH 2", "Not automatic any more", [("", "glide.dev_sandbox.enabled", "set to true", NAVY), ("", "then license management", "from production", NAVY)]),
    p3=compare("PATCH 3", "Upgrade vs clone", ("Upgrade", GREEN, [("Keeps sandboxes", True)]), ("Clone", RED, [("Retires them", False), ("Save work first", None)])),
    end=END(),
))

if __name__ == "__main__":
    k = sys.argv[1]; sp = SH[k]
    here = os.path.join(HERE, "e2_" + k); os.makedirs(here, exist_ok=True)
    print(render(sp["lines"], sp["scenes"], here, sp["base"]))
