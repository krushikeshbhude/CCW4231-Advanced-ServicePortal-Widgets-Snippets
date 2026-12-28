"""Explainer E1 Shorts (PPT style, Kokoro am_puck), from the E1 script (official Brazil AI docs, Dec 26, 2026).
Related video = E1 'ServiceNow AI Explained'. Usage: SNS_KOKORO=/path/to/model_dir python e1_shorts.py A..D [preview]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import iq1_shorts  # noqa: F401  (switches the Shorts pipeline to Kokoro am_puck)
from plan10_shorts import hook, steps, compare, take, end, spec, GREEN, NAVY, AMBER, RED, LIGHT
from pptstyle import render
import pptstyle as P
P.KEEP = P.KEEP + ("LLM",)

END = lambda: end("Explainer · ServiceNow AI", "Otto · AI agents · licence")
DOCS = "From ServiceNow Brazil docs (Dec 2026)"
SH = {}

SH["A"] = spec("sns_e1_now_assist_is_otto", [
    ("h", "Can't find Now Assist on your new instance? It has a new name.", "Can't find Now Assist on your new instance? It has a new name."),
    ("r", "In the Brazil release, ServiceNow gave Now Assist a new name. ServiceNow Otto.", "In the Brazil release, ServiceNow gave Now Assist a new name: ServiceNow Otto."),
    ("w", "Plugins now read ServiceNow Otto for IT Service Management. And the side panel is the Otto panel.",
          "Plugins now read ServiceNow Otto for IT Service Management, and the side panel is the Otto panel."),
    ("s", "But admin role names and older pages still say Now Assist. Same thing, two names.",
          "But admin role names and older pages still say Now Assist. Same thing, two names."),
    ("t", "In an interview, say: Otto, formerly Now Assist.", "In an interview, say: \"Otto, formerly Now Assist.\""),
    ("end", "The full AI map is in my explainer. Tap the related video.", "The full AI map is in my explainer. Tap the related video."),
], dict(
    h=hook("RENAMED?", "WHERE IS NOW ASSIST?", AMBER, items=[("Now Assist", LIGHT), ("ServiceNow Otto", GREEN)], sub=DOCS),
    r=take("BRAZIL RELEASE", "A new name", "Now Assist", "is now ServiceNow Otto", footer="GA November 2026"),
    w=steps("ON YOUR INSTANCE", "New names", [("", "ServiceNow Otto for ITSM", "plugin names", GREEN), ("", "Otto panel", "in workspaces", GREEN)]),
    s=steps("STILL AROUND", "Old name too", [("", "Now Assist admin role", "sn_nowassist_admin", AMBER), ("", "Older docs and pages", "say Now Assist", AMBER)],
            footer="Same thing, two names"),
    t=take("INTERVIEW TIP", "Say both", "\"Otto, formerly", "Now Assist.\"", color=NAVY, kcol=NAVY),
    end=END(),
))

SH["B"] = spec("sns_e1_skill_vs_agent_vs_workflow", [
    ("h", "Skill, agent, agentic workflow. Three words, three different things.", "Skill, agent, agentic workflow. Three words, three different things."),
    ("sk", "A skill does one task, like summarizing a case, and hands control back to you.",
           "A skill does one task, like summarizing a case, and hands control back to you."),
    ("ag", "An AI agent works toward a goal. It's L L M instructions plus tools, like record operations and flows.",
           "An AI agent works toward a goal: LLM instructions plus tools, like record operations and flows."),
    ("wf", "An agentic workflow puts one or more agents together, and the Orchestrator coordinates them.",
           "An agentic workflow puts one or more agents together, and the Orchestrator coordinates them."),
    ("rule", "One predictable task? Skill. Several steps that change with conditions? Agentic workflow.",
             "One predictable task? Skill. Several steps that change with conditions? Agentic workflow."),
    ("end", "The full map is in my ServiceNow AI explainer. Tap the related video.", "The full map is in my ServiceNow AI explainer. Tap the related video."),
], dict(
    h=hook("SAME THING?", "SERVICENOW AI TERMS", AMBER, items=[("Skill", GREEN), ("AI agent", NAVY), ("Agentic workflow", NAVY)], sub=DOCS),
    sk=take("SKILL", "One task", "Summarize, draft,", "then you decide", footer="Control comes back to you"),
    ag=steps("AI AGENT", "A goal, with tools", [("", "LLM instructions", "", NAVY), ("", "+ tools", "web search · records · flows", GREEN)]),
    wf=steps("AGENTIC WORKFLOW", "Agents, coordinated", [("", "Orchestrator", "coordinates", NAVY), ("1", "AI agent", "", LIGHT),
                                                        ("2", "AI agent", "", LIGHT), ("3", "AI agent", "", LIGHT)], h=130, gap=160),
    rule=compare("THE RULE", "Which one?", ("Skill", GREEN, [("One task", True), ("Person reviews", True)]),
                 ("Workflow", NAVY, [("Many steps", True), ("Conditions vary", True)])),
    end=END(),
))

SH["C"] = spec("sns_e1_ai_off_by_default", [
    ("h", "You upgraded, and the AI stopped showing up. Check this first.", "You upgraded, and the AI stopped showing up. Check this first."),
    ("w", "From the December 2026 release, many AI assets are off by default. Skills, agents, agentic workflows and AI specialists.",
          "From the December 2026 release, many AI assets are OFF by default: skills, agents, agentic workflows, AI specialists."),
    ("k", "If you were already using them, they stay on.", "If you were already using them, they stay on."),
    ("f", "Otherwise, turn skills on in the AI Admin Hub. And agents, workflows and specialists in AI Agent Studio.",
          "Otherwise: skills in AI Admin Hub. Agents, workflows and specialists in AI Agent Studio."),
    ("end", "More in my ServiceNow AI explainer. Tap the related video.", "More in my ServiceNow AI explainer. Tap the related video."),
], dict(
    h=hook("AI GONE?", "AFTER THE UPGRADE", AMBER, items=[("Upgrade done", NAVY), ("No AI showing", RED)], sub=DOCS),
    w=steps("DEC 2026 RELEASE", "OFF by default", [("", "Generative AI skills", "", RED), ("", "AI agents", "", RED),
                                                  ("", "Agentic workflows", "", RED), ("", "AI specialists", "", RED)], h=130, gap=160),
    k=take("GOOD NEWS", "Already in use?", "Assets you use", "stay ON", footer="after the upgrade"),
    f=compare("TURN THEM ON", "Where", ("AI Admin Hub", GREEN, [("Skills", True)]),
              ("AI Agent Studio", NAVY, [("Agents", True), ("Workflows", True), ("Specialists", True)])),
    end=END(),
))

SH["D"] = spec("sns_e1_ai_licence_tiers", [
    ("h", "Which ServiceNow licence gets you AI agents? Here's the short version.", "Which ServiceNow licence gets you AI agents? Here's the short version."),
    ("t", "Three tiers. Foundation gives you AI skills and routine AI agents. Advanced adds agentic workflows. Prime adds AI specialists.",
          "Three tiers. Foundation: AI skills and routine AI agents. Advanced adds agentic workflows. Prime adds AI specialists."),
    ("d", "At Foundation and Advanced, you configure the ready-made agents. Building brand-new agents from natural language is Prime.",
          "Foundation and Advanced: configure the ready-made agents. Building new agents from natural language: Prime."),
    ("c", "Entitlements vary by contract. Confirm with your account team before you promise anything.",
          "Entitlements vary by contract. Confirm with your account team before you promise anything."),
    ("end", "The full breakdown is in my ServiceNow AI explainer. Tap the related video.", "The full breakdown is in my ServiceNow AI explainer. Tap the related video."),
], dict(
    h=hook("WHICH TIER?", "AI AGENTS & LICENCES", AMBER, items=[("Foundation", NAVY), ("Advanced", GREEN), ("Prime", AMBER)], sub=DOCS),
    t=steps("PRODUCT TIERS", "What each adds", [("1", "Foundation", "AI skills · routine AI agents", NAVY), ("2", "Advanced", "+ agentic workflows", GREEN),
                                               ("3", "Prime", "+ AI specialists", AMBER)]),
    d=compare("AI AGENTS", "Configure or build?", ("Found. / Adv.", NAVY, [("Ready-made", True), ("agents", None)]),
              ("Prime", AMBER, [("Build new", True), ("agents", None)])),
    c=take("CHECK FIRST", "Before you promise", "Entitlements", "vary by contract", color=AMBER, kcol=AMBER, footer="Ask the account team"),
    end=END(),
))

if __name__ == "__main__":
    k = sys.argv[1]; sp = SH[k]
    here = os.path.join(HERE, "e1_" + k); os.makedirs(here, exist_ok=True)
    print(render(sp["lines"], sp["scenes"], here, sp["base"]))
