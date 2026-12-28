# Explainer E1 · Voice-over script (graphics version)
## ServiceNow AI Explained: Otto (Now Assist), AI Agents & AI Agent Studio (2027)

**Publish:** Sat Jan 23, 2027 · 1920×1080 · PPT style · **Not demoed: from ServiceNow docs** label on every content slide.
**Voice:** Kokoro TTS `am_puck` (channel default since Dec 28, 2026), generated with `channel-kit/tools/kokoro_tts.py`.
If you'd rather record it yourself (the calendar's monetisation guard suggests your own voice on explainers), read the same blocks: one file per block, `s01.wav` … `s16.wav`.
**Length:** about 1,300 spoken words, 9:56 of audio in am_puck (video ≈ 10:30). That's over the 8:00 mid-roll threshold.
Pronunciation is written into the text ("L L M", "M C P"). Graphics notes are in *[brackets]* and are not read out.

**Why the title changed:** in the Brazil release (GA Nov 2026) ServiceNow gave the Now Assist experience a new name: **ServiceNow Otto**.
The official docs still use both names (plugins say "ServiceNow Otto for ITSM", roles and some pages still say "Now Assist"), so the video teaches both.

---

### s01 · Cold open
*[Hook: five name cards flying in: "Now Assist", "ServiceNow Otto", "AI agent", "Agentic workflow", "AI Agent Studio". A big "?" over them.]*

Now Assist. ServiceNow Otto. AI agents. Agentic workflows. AI Agent Studio. If those names blur together for you, you're not alone. Half the confusion is that ServiceNow renamed things in the Brazil release. In the next ten minutes, I'll give you one simple map: what each piece is, how they fit, what licence you need, and where you'd actually start on a project.

### s02 · Intro and the label
*[Logo. Chip: "Not demoed: from ServiceNow docs (Brazil, Dec 2026)". Chapter list.]*

Welcome to ServiceNow Simplified. One thing first. This is an explainer, not a demo. Everything you'll see comes from ServiceNow's own Brazil documentation, updated in December 2026, and the links are in the description. Where I give my own opinion as a consultant, I'll say so.

### s03 · The rename: Now Assist is now ServiceNow Otto
*[Card: "Now Assist" → arrow → "ServiceNow Otto". Below: "ServiceNow Otto for ITSM", "ServiceNow Otto for HRSD", "ServiceNow Otto panel". Amber note: "You'll still see 'Now Assist' in roles and older pages".]*

Let's clear up the names first. Now Assist is what introduced generative AI on the platform. In the Brazil release, ServiceNow gave that experience a new name: ServiceNow Otto. The docs describe Otto as the conversational AI platform built into ServiceNow workflows, with agentic capabilities, across web, mobile and messaging.

So plugin names now read "ServiceNow Otto for IT Service Management", and the side panel is the Otto panel. But you'll still see "Now Assist" in plenty of places, including admin role names and older pages. Same thing, two names. Don't let it throw you in an interview.

### s04 · The map: five layers
*[Layer diagram, bottom to top: AI policy & governance → Data → Search → Generative AI skills + Agentic AI → Conversational layer (Otto panel, Virtual Agent). Highlight each as it's named.]*

Here's the map, taken straight from how the docs describe it. At the bottom is your AI policy: the rules for how AI is allowed to work. On top of that, your data. Poor data means poor answers. Then search, which feeds both kinds of AI. Then the two kinds of AI: generative AI skills, and agentic AI. And on top, the conversational layer, where users actually meet it: the Otto panel and Virtual Agent.

Keep this picture in mind. Everything else in this video sits on one of these layers.

### s05 · Generative AI skills
*[Card "Generative AI skill = one task". Examples with icons: Summarize a case · Draft resolution notes · Recommend next step. Small flow: User clicks → prompt + record data → L L M → result back in the record. Tag: "Managed in AI Admin Hub".]*

Start with the simplest piece: a generative AI skill. A skill does one well-defined task, in the moment you need it. Summarize this case. Draft the resolution notes. Suggest the next step. It sends a prompt and your record data to a large language model, and puts the result back into the record or the conversation you're working in.

The key point: a skill does its one job and hands control back to you. You decide what to do with the result. Admins turn skills on and configure them in the AI Admin Hub.

### s06 · AI agents
*[Card "AI agent = L L M instructions + tools". Tool icons: Web search · Record operations · Flows. A goal arrow: "works toward a goal, adjusts as it goes".]*

An AI agent is different. It works toward a goal, not a single action. In ServiceNow terms, an agent is a set of L L M instructions plus tools. Tools are what let it act: things like web search, record operations, and flows. Given an objective, the agent reasons about the steps, uses its tools to gather information and take action, and adjusts when the situation changes.

### s07 · Agentic workflows and the Orchestrator
*[Docs example as 4 agent tiles in a row: 1 Interpret request → 2 Verify account → 3 Security check → 4 Reset & notify. Above them, a navy bar: "Orchestrator". Label: "Agentic workflow".]*

An agentic workflow brings one or more agents together to carry a whole process from start to finish. And something has to coordinate them. That's the Orchestrator: the central piece that makes the agents work together.

The docs use a nice example: a password reset. One agent interprets the request. Another verifies your account. A third runs a security check. A fourth resets the password and tells you. Four agents, one workflow, coordinated by the Orchestrator.

### s08 · Skill or agent? The decision
*[Two columns. Skill (green): one predictable task · a person starts it and reviews it · quick, measurable win. Agentic workflow (navy): several steps · decisions change with conditions · across systems. Bottom: service request example, skill = "draft a reply", workflow = "interpret, gather, act, report".]*

So when do you use which? The docs give a clean rule. Use a skill when the work is one predictable task that a person starts and reviews, like summarizing or drafting. Use an agentic workflow when the outcome needs several coordinated steps, when the decisions depend on conditions you can't fully predict, or when the work crosses systems.

Take a service request. A skill can draft a reply when you ask. An agentic workflow can take the request on its own: interpret it, gather what it needs, do the actions, and report back. They're not competitors. Skills are the building blocks, and agents coordinate them.

### s09 · AI Agent Studio
*[Mock-up (illustrative) of the 5 steps: 1 Create workflow → 2 Create agents → 3 Test → 4 Evaluate → 5 Deploy. Side list: guided setup = prompts · tools · access controls · triggers · where it appears.]*

Now, where do you build agents? In AI Agent Studio. That's the workspace where you create, test and manage AI agents and agentic workflows. The guided setup walks you through the instructions, the tools, access controls, triggers, and where the agent shows up for users.

The docs describe five steps. Create the agentic workflow, which defines the problem. Create the agents that do the tasks. Test them. Evaluate them across many runs, not just one. Then deploy.

### s10 · Automation opportunities: read the small print
*[Card: "Automation opportunities · estimated cost & time saving". Amber callout with the docs' own caveat: "annualized projection, not a measured result". Consultant note chip.]*

The AI Agent Studio home page also lists automation opportunities found in your instance data, each with an estimated cost and time saving. This comes from AI Agent Advisor.

Here's where I'd be careful, and the docs say it too. Those numbers are an annualized projection, not a measured result. A big headline number usually means a lot of records, not a big saving per record. My advice as a consultant: use the list to pick candidates, then build the business case yourself.

### s11 · AI Skill Kit vs AI Agent Studio
*[Two cards side by side. AI Skill Kit: build or customize a skill · prompt editor · visual builder · evaluation. AI Agent Studio: build agents and agentic workflows · tools · triggers · orchestration.]*

People mix up two builder tools. AI Skill Kit is for skills: when the ready-made skills don't fit, you build or customize your own, with a prompt editor, a visual builder and evaluation tools. AI Agent Studio is for agents and agentic workflows. One task, Skill Kit. A goal across steps, Agent Studio.

### s12 · AI specialists and the Autonomous Workforce
*[Card: "AI specialist = role, not task". Bullets: owns end-to-end work · runs as a user record · least-privilege access · aligned to a job role. Example chip: "L1 IT Service Desk AI Specialist". Note: "Prime tier · contact your account manager".]*

The newest layer is the Autonomous Workforce, made of AI specialists. Where an agent handles a task, an AI specialist covers a whole role, like an L1 IT service desk. Each one runs as a user record with least-privilege access, so its actions are auditable, and you manage it next to your human team.

The docs list examples like the L1 IT Service Desk AI Specialist. Access is through your account manager, so don't expect it on every instance.

### s13 · Licensing: Foundation, Advanced, Prime
*[Three tier columns: Foundation = AI skills, routine AI agents · Advanced = agentic workflows · Prime = autonomous AI workforce. Footnote: "Ready-made agents at Foundation & Advanced; build new agents from natural language at Prime". Amber: "Check entitlements with your account team".]*

This is the question every client asks: what licence do I need? ServiceNow now uses three tiers: Foundation, Advanced and Prime. Foundation gives you AI skills and routine AI agents. Advanced adds agentic workflows. Prime adds the autonomous AI workforce, the AI specialists.

One detail that matters on projects: at Foundation and Advanced, you configure the ready-made agents. Building brand-new agents from natural-language instructions is a Prime capability. Entitlements vary by contract, so always confirm with the ServiceNow account team before you promise anything.

### s14 · Where users meet it, and how it's governed
*[Left: Otto panel (workspaces) · Otto for Virtual Agent (portal, mobile, Teams, Slack) · built in Assistant Designer. Right: AI Guardian (offensive content, prompt injection) · Control Tower (every tier) · M C P client and server.]*

Users meet all this in two places. The Otto panel inside workspaces, for help on the record you're on. And Otto for Virtual Agent, in the portal, mobile, Teams and Slack, set up as assistants in Assistant Designer.

And it's governed. AI Guardian checks for offensive content and prompt injection. Control Tower, which the docs say is in every tier, discovers and governs your AI assets. And the M C P client and server let agents work with tools and agents outside ServiceNow.

### s15 · The upgrade watch-out
*[Red/amber card: "From the December 2026 release: many AI assets OFF by default". Two arrows: Skills → AI Admin Hub · Agents, workflows, specialists → AI Agent Studio. Green note: "Already in use? Stays on."]*

One practical warning before you upgrade. Starting with the December 2026 release, many AI assets are off by default: skills, agents, agentic workflows and AI specialists. If you're already using them, they stay on. If not, you turn skills on in the AI Admin Hub, and agents, workflows and specialists in AI Agent Studio. So if someone says "the AI isn't working after the upgrade", check that first.

### s16 · My take, recap and what's next
*[Consultant chip "My take". Steps: 1 Fix knowledge & catalog data → 2 Start with one skill → 3 Then one agentic workflow → 4 Human review always. Then the full map from s04 with every term placed. End card: Interview #1 + HRSD series.]*

My take, as a consultant. Don't start with agents. Start with your data: current knowledge articles and clean catalog items, because the AI is only as good as what it reads. Then switch on one skill, like case summaries, and measure it. Then try one agentic workflow on a high-volume, low-risk process. And keep a human reviewing the output. The docs themselves say not to rely on AI output alone.

So, the map. Otto, formerly Now Assist, is the AI experience. Skills do one task. Agents chase a goal with tools. Agentic workflows put agents together, coordinated by the Orchestrator. You build skills in AI Skill Kit and agents in AI Agent Studio. And AI specialists take on whole roles. Tell me in the comments which piece you want a deeper video on. Thanks for watching ServiceNow Simplified.

---

## Sources (ServiceNow official, Brazil)
- **Brazil Enable AI documentation (PDF, last updated Dec 26, 2026):** https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-intelligent-experiences-enus.pdf
  - Otto rename and definition: "Enable AI Experiences" + "Getting started with AI" (pp. 1–2)
  - AI layers (policy, data, search, skills, agentic AI, conversational layer): "AI organization and tools" (pp. 9–13)
  - Product tiers Foundation / Advanced / Prime, Now Assist AI agents tier note, Control Tower in every tier, A2A/MCP: "ServiceNow product tiers" (pp. 17–19)
  - Skills vs agents, when to use each: "Understanding generative AI skills" (p. ~1141) and "About AI agents and agentic workflows" (p. ~2414)
  - Agent = L L M instructions + tools, Orchestrator, password-reset example, 5 steps, automation-opportunity caveat: "Explore AI agents" / "AI Agent Studio overview" (pp. ~2416–2418)
  - AI specialists / Autonomous Workforce: pp. ~2822 and ~2946
  - Dec 2026 "OFF by default" note: repeated in Generative AI skills and AI specialists sections
- **Brazil release notes (PDF):** https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-release-notes-enus.pdf (plugin names "ServiceNow Otto for …", AI Agent Advisor, AI Skill Kit, MCP Client/Server versions dated 2026-11-05)
- Docs web pages: https://www.servicenow.com/docs/r/intelligent-experiences/enable-ai-experiences/ai-agent-studio.html · https://www.servicenow.com/docs/r/intelligent-experiences/enable-ai-experiences/exploring-ai-agents.html

**Not claimed (not verified):** pricing, "assist" consumption counts, whether a Personal Developer Instance includes AI Agent Studio, and any rename beyond what the docs show.
