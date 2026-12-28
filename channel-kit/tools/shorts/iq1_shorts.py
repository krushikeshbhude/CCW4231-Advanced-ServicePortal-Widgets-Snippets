"""Interview #1 Shorts (PPT style, Kokoro am_puck). Cut from the fact-checked VO script
channel-kit/interview-videos/Interview01_VO_Script.md. Related video = Interview #1.
Skips Q1 + Q6 (already Plan10 Shorts 1 + 3) and Q14 (Ep 1.2 console Shorts).
Usage: SNS_KOKORO=/path/to/model_dir python iq1_shorts.py A..F [preview]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, soundfile as sf, re
import snlib as S
import plan10_shorts as P10
from plan10_shorts import hook, steps, compare, take, codes, form, end, spec, GREEN, NAVY, AMBER, RED, LIGHT
import pptstyle as P
from pptstyle import render
from kokoro_tts import FIXES

P.KEEP = P.KEEP + ("onCellEdit", "isLoading", "newValue", "callback", "getXMLWait")
SPEED = 0.9  # Shorts: a little quicker than the long videos (0.82)
_orig = S.build_audio
def kokoro_audio(lines, out, length_scale=None):
    from kokoro_onnx import Kokoro
    k = None
    for i, (scene, vo, cap) in enumerate(lines):
        path = os.path.join(out, f"vo_{i:02d}.wav")
        if os.path.exists(path):
            continue
        if k is None:
            d = os.environ["SNS_KOKORO"]
            k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
        for a, b in FIXES.items(): vo = re.sub(a, b, vo)
        a, sr = k.create(vo, voice="am_puck", speed=SPEED, lang="en-us")
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        sf.write(path, a, sr, subtype="PCM_16")
    return _orig(lines, out)
S.build_audio = kokoro_audio

END = lambda: end("Interview #1 · 15 questions", "Client Scripts & UI Policies")
SH = {}

SH["A"] = spec("sns_iq_oncelledit", [
    ("h", "Your UI policy works on the form. Then someone edits the list, and it's ignored.",
          "Your UI policy works on the form. Then someone edits the list, and it's ignored."),
    ("why", "List edits skip the form. So your on change scripts and your UI policies don't run there.",
            "List edits skip the form. So your onChange scripts and your UI policies don't run there."),
    ("fix", "That's what on cell edit is for. The fourth client script type. It runs when someone edits a cell in a list.",
            "That's what onCellEdit is for: the fourth client script type. It runs when someone edits a cell in a list."),
    ("code", "It gets the old values, the new value, and a callback. Call back with true to let the edit through, or false to stop it.",
             "It gets the old values, the new value, and a callback. callback(true) lets the edit through, false stops it."),
    ("tip", "In an interview, name all four. On load, on change, on submit, and on cell edit. Most people stop at three.",
            "In an interview, name all four: onLoad, onChange, onSubmit and onCellEdit. Most people stop at three."),
    ("end", "All fifteen client script questions are in my interview video. Tap the related video.",
            "All 15 client script questions are in my interview video. Tap the related video."),
], dict(
    h=hook("IGNORED?", "LIST EDIT vs FORM RULES", AMBER, items=[("Form: UI policy runs", GREEN), ("List edit: nothing runs", RED)], sub="Interview question"),
    why=compare("WHY", "List edits skip the form", ("Form", GREEN, [("onChange", True), ("UI policies", True)]),
                ("List edit", RED, [("onChange", False), ("UI policies", False)]), hl=1),
    fix=steps("THE 4 TYPES", "Client script types", [("1", "onLoad", "form opens", LIGHT), ("2", "onChange", "a field changes", LIGHT),
                                                    ("3", "onSubmit", "save or submit", LIGHT), ("4", "onCellEdit", "a list cell is edited", NAVY)], ring_i=3, h=140, gap=165),
    code=codes("ONCELLEDIT", "Let it through, or stop it", [
        "function onCellEdit(sysIDs, table,",
        "    oldValues, newValue, callback) {",
        "  var saveAndClose = true;",
        "  if (newValue == '') saveAndClose = false;",
        "  callback(saveAndClose);",
        "}",
    ], [(0, {0, 1}), (0.45, {4})], ctitle="Client script · onCellEdit", note="true = save · false = stop"),
    tip=take("INTERVIEW TIP", "Name all four", "onLoad · onChange", "onSubmit · onCellEdit", footer="Most people stop at three"),
    end=END(),
))

SH["B"] = spec("sns_iq_isloading", [
    ("h", "This message pops up every time the form opens. Nobody changed anything.",
          "This message pops up every time the form opens. Nobody changed anything."),
    ("why", "On change also fires while the form loads, when the field gets its saved value.",
            "onChange also fires while the form loads, when the field gets its saved value."),
    ("code", "The default template stops that. Is loading returns during load. And new value empty returns when the user clears the field.",
             "The default template stops that: isLoading returns during load, and newValue === '' returns when the user clears the field."),
    ("mis", "People delete that line, and then wonder why their script runs when nobody touched anything.",
            "People delete that line, then wonder why their script runs when nobody touched anything."),
    ("tip", "So if they ask why every on change script starts with if is loading, return. That's your answer.",
            "So if they ask why every onChange starts with if (isLoading) return: that's your answer."),
    ("end", "Fifteen questions like this in my interview video. Tap the related video.",
            "15 questions like this in my interview video. Tap the related video."),
], dict(
    h=hook("WHY?", "MESSAGE ON EVERY LOAD", AMBER, items=[("Form opens", NAVY), ("Message pops up", RED)], sub="Interview question"),
    why=steps("ON LOAD", "onChange fires too", [("1", "Form opens", "", LIGHT), ("2", "Field gets its saved value", "", NAVY),
                                               ("3", "onChange fires", "nobody touched it", RED)], ring_i=2),
    code=codes("THE TEMPLATE", "Keep these lines", [
        "function onChange(control, oldValue,",
        "    newValue, isLoading, isTemplate) {",
        "  if (isLoading || newValue === '') {",
        "    return;",
        "  }",
        "  // your logic here",
        "}",
    ], [(0, {2, 3}), (0.55, {2})], ctitle="Client script · onChange", note="Load or cleared field: stop"),
    mis=take("THE MISTAKE", "Deleting the guard", "Delete the line,", "it runs on every load", color=RED, kcol=RED),
    tip=take("INTERVIEW ANSWER", "Why isLoading?", "onChange fires", "during load too", footer="The guard stops it"),
    end=END(),
))

SH["C"] = spec("sns_iq_reverse_if_false", [
    ("h", "The field is still mandatory. But the reason is gone.", "The field is still mandatory. But the reason is gone."),
    ("on", "A UI policy makes Assignment group mandatory when Category is Network. The user picks Network, and the star appears.",
           "A UI policy makes Assignment group mandatory when Category is Network. The user picks Network: the star appears."),
    ("off", "They change to Software. With reverse if false ticked, the star goes away. Without it, the field stays mandatory.",
            "They change to Software. With Reverse if false ticked, the star goes away. Without it, it stays mandatory."),
    ("load", "And on load means the policy also applies when the form opens, not only when a field changes.",
             "And On load means the policy also applies when the form opens, not only when a field changes."),
    ("tip", "Untick reverse if false only when the action should stick once it's triggered. It's rare. Say so.",
            "Untick Reverse if false only when the action should stick once triggered. It's rare. Say so."),
    ("end", "Fifteen client script and UI policy questions in my interview video. Tap the related video.",
            "15 client script and UI policy questions in my interview video. Tap the related video."),
], dict(
    h=hook("STILL MANDATORY?", "REVERSE IF FALSE", AMBER, items=[("Category: Software", NAVY), ("* Assignment group", RED)], sub="Interview question"),
    on=form("CONDITION TRUE", "Category is Network", "Incident · UI policy", [("Category", "Network", GREEN, False),
            ("Assignment group", "", None, True)], kcol=GREEN, ring_i=1, footer="Mandatory: the star appears"),
    off=compare("CONDITION FALSE", "Category is Software", ("Ticked", GREEN, [("Star goes away", True), ("Not mandatory", True)]),
                ("Unticked", RED, [("Star stays", False), ("Still mandatory", False)]), hl=0, kcol=NAVY),
    load=take("ON LOAD", "When the form opens", "On load ticked:", "applies on open too", color=NAVY, kcol=NAVY,
              footer="Unticked: only reacts to changes"),
    tip=take("INTERVIEW TIP", "When to untick it", "Only when the action", "should stick", color=AMBER, kcol=AMBER, footer="It's rare. Say so."),
    end=END(),
))

SH["D"] = spec("sns_iq_ui_policy_vs_data_policy", [
    ("h", "Your mandatory field is empty. And your UI policy works fine.", "Your mandatory field is empty. And your UI policy works fine."),
    ("why", "A UI policy runs in the browser, on the form. An import or an integration never opens the form. So the rule is skipped.",
            "A UI policy runs in the browser, on the form. An import or an integration never opens the form, so the rule is skipped."),
    ("dp", "A data policy is enforced on the server. So by default it also applies to imports, web services, and scripts that write the record.",
           "A data policy is enforced on the server, so by default it also covers imports, web services and scripts that write the record."),
    ("both", "And it can still act on the form, with the option to use it as a UI policy on the client.",
             "And it can still act on the form: tick Use as UI policy on client."),
    ("tip", "If a rule must always hold, it's a data policy. That answer shows you think about the data, not just the screen.",
            "If a rule must always hold, it's a data policy. That shows you think about the data, not just the screen."),
    ("end", "Fifteen questions like this in my interview video. Tap the related video.",
            "15 questions like this in my interview video. Tap the related video."),
], dict(
    h=hook("EMPTY?", "UI POLICY vs DATA POLICY", AMBER, items=[("Form: mandatory", GREEN), ("Import: empty", RED)], sub="Interview question"),
    why=compare("UI POLICY", "Browser only", ("Form", GREEN, [("Rule runs", True)]),
                ("Import / API", RED, [("No form", None), ("Rule skipped", False)]), hl=1),
    dp=steps("DATA POLICY", "Enforced on the server", [("", "Forms", "", GREEN), ("", "Import sets", "can opt out", GREEN),
                                                      ("", "Web services", "SOAP can opt out", GREEN), ("", "Scripts", "GlideRecord", GREEN)], h=130, gap=160),
    both=take("BOTH", "Server and form", "Use as UI policy", "on client", color=NAVY, kcol=NAVY, footer="One rule, both places"),
    tip=take("INTERVIEW TIP", "Must always hold?", "Then it's a", "data policy", footer="A UI policy alone can be bypassed"),
    end=END(),
))

SH["E"] = spec("sns_iq_catalog_script_portal", [
    ("h", "Your catalog client script works in the classic view. In the portal, nothing happens.",
          "Your catalog client script works in the classic view. In the portal, nothing happens."),
    ("ui", "First, check UI type. Only All, or Mobile and Service Portal, run in the portal. Desktop runs in the classic interface only.",
           "First, check UI Type. Only All, or Mobile / Service Portal, run in the portal. Desktop is classic only."),
    ("api", "Second, even with the right UI type, the script must use APIs the portal supports. Get X M L wait, client side GlideRecord, or touching the page directly will still fail.",
            "Second, it must use APIs the portal supports. getXMLWait, client-side GlideRecord or touching the page directly still fail."),
    ("tip", "So it's a two part answer. UI type, then supported APIs. Most people only know the first part.",
            "So it's a two-part answer: UI Type, then supported APIs. Most people only know the first part."),
    ("end", "Fifteen questions like this in my interview video. Tap the related video.",
            "15 questions like this in my interview video. Tap the related video."),
], dict(
    h=hook("NOTHING?", "WORKS IN CLASSIC, NOT PORTAL", AMBER, items=[("Classic view: works", GREEN), ("Service Portal: nothing", RED)], sub="Interview question"),
    ui=compare("CHECK 1", "UI Type", ("Runs in portal", GREEN, [("All", True), ("Mobile / SP", True)]),
               ("Classic only", RED, [("Desktop", False)]), hl=1),
    api=compare("CHECK 2", "Supported APIs", ("Works", GREEN, [("g_form", True), ("GlideAjax", True), ("+ callback", None)]),
                ("Fails", RED, [("getXMLWait", False), ("GlideRecord", False), ("DOM access", False)]), hl=1),
    tip=steps("THE ANSWER", "Two parts", [("1", "UI Type", "All or Mobile / Service Portal", NAVY), ("2", "Supported APIs", "no getXMLWait, no DOM", GREEN)],
              footer="Most people only know part 1"),
    end=END(),
))

SH["F"] = spec("sns_iq_ui_policy_client_script_or_neither", [
    ("h", "Interviewers hear I'd write a client script all day. Say this instead.",
          "Interviewers hear \"I'd write a client script\" all day. Say this instead."),
    ("s1", "Step one. Can configuration do it? Dictionary mandatory, a default value, a reference qualifier? Then no script.",
           "Step 1: can configuration do it? Dictionary mandatory, a default value, a reference qualifier? Then no script."),
    ("s2", "Step two. Show, hide, mandatory or read only, based on a condition? That's a UI policy.",
           "Step 2: show, hide, mandatory or read-only on a condition? That's a UI policy."),
    ("s3", "Step three. Logic, calculations, or server data? That's a client script, with Glide Ajax for the server.",
           "Step 3: logic, calculations or server data? A client script, with GlideAjax for the server."),
    ("s4", "Step four. Must it always be true, even outside the form? Then it's a data policy or a business rule.",
           "Step 4: must it always hold, even outside the form? Data policy or business rule."),
    ("tip", "Start your answer with: first, I check whether configuration can do it.",
            "Start your answer with: \"First, I check whether configuration can do it.\""),
    ("end", "All fifteen questions are in my interview video. Tap the related video.",
            "All 15 questions are in my interview video. Tap the related video."),
], dict(
    h=hook("WHICH ONE?", "UI POLICY, CLIENT SCRIPT, OR NEITHER", AMBER, items=[("I'd write a client script", RED), ("First: configuration", GREEN)], sub="Interview question"),
    s1=steps("STEP 1", "Can configuration do it?", [("", "Dictionary mandatory", "", GREEN), ("", "Default value", "", GREEN),
                                                  ("", "Reference qualifier", "", GREEN)], footer="No script at all", footer_color=GREEN),
    s2=steps("STEP 2", "Condition-based UI?", [("1", "Configuration", "", LIGHT), ("2", "UI policy", "show · hide · mandatory · read-only", GREEN)], ring_i=1),
    s3=steps("STEP 3", "Logic or server data?", [("1", "Configuration", "", LIGHT), ("2", "UI policy", "", LIGHT),
                                                ("3", "Client script", "+ GlideAjax for the server", NAVY)], ring_i=2),
    s4=steps("STEP 4", "Must always hold?", [("1", "Configuration", "", LIGHT), ("2", "UI policy", "", LIGHT), ("3", "Client script", "", LIGHT),
                                            ("4", "Data policy / BR", "on the server", AMBER)], ring_i=3, h=130, gap=160),
    tip=take("INTERVIEW TIP", "Open with this", "\"First, I check whether", "configuration can do it.\"", footer="Fewer scripts, easier upgrades"),
    end=END(),
))

if __name__ == "__main__":
    k = sys.argv[1]
    sp = SH[k]
    here = os.path.join(HERE, "iq1_" + k)
    os.makedirs(here, exist_ok=True)
    print(render(sp["lines"], sp["scenes"], here, sp["base"]))
