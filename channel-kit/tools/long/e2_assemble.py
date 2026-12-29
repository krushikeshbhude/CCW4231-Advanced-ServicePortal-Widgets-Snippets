"""Assemble Explainer E2 from e2_slides.py scenes + per-block VO (sNN.wav + sNN.words.json), reusing iq1_assemble.
Usage: python e2_assemble.py SCENES_DIR AUDIO_DIR OUT.mp4 s01 ... s17"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iq1_assemble as A
import e1_assemble as E1  # noqa: F401  (brings the Otto caption fixes)

A.CUES = {
    "s01b": "security first", "s03b": "and brazil has kept moving", "s04b": "if an integration really needs",
    "s05b": "it runs in two modes", "s06b": "one detail that matters", "s07b": "starting with brazil its true",
    "s10b": "its separately entitled", "s11b": "from patch 2", "s15b": "and one script function",
    "s17b": "and next week in the hrsd series",
}
A.CHAP = {"s01": "Intro", "s03": "How to read the Brazil release notes", "s04": "Basic authentication is on its way out",
          "s05": "The Basic Auth Restriction page", "s06": "Decide per account · new vs upgraded instances",
          "s07": "Cross-scope getRefRecord", "s08": "Search, audit and signing", "s09": "API access policies",
          "s10": "ServiceNow IDE and Build Agent", "s11": "Developer Sandboxes", "s12": "Workspace Builder vs UI Builder",
          "s13": "Next Experience is the default", "s14": "Date format, AI Search, Upgrade Console",
          "s15": "Deprecations to plan for", "s16": "My take: your Brazil checklist", "s17": "Recap and next"}
A.CAPFIX = A.CAPFIX + [(r"\b[XZ]ing(Tek's)?\b", "Zing"), (r"\b[Gg]et ?[Rr]ef ?[Rr]ecord\b", "getRefRecord"),
                       (r"\b[Gg]et final JSON\b", "getFinalJSON"), (r"OAuth 2 ?\.0", "OAuth 2.0"),
                       (r"\b[Gg]lide ?\.script ?\.enforce scope checks on getRefRecord", "glide.script.enforce_scope_checks_on_get_ref_record"),
                       (r"\b[Gg]lide ?\.dev sandbox ?\.enabled", "glide.dev_sandbox.enabled"), (r"\bopt -in\b", "opt in"),
                       (r" -([a-z])", r"-\1"), (r"\bHRSD\b", "HRSD")]
if __name__ == "__main__": A.main()
