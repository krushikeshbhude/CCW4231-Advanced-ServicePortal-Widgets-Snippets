# Upload details from Dec 29, 2026 (all items in `Upload_Queue_from_Dec29.md`, in queue order)
Dates in this file follow the queue. Where a section below shows an older date, the queue wins.


---

# Ep 1.1 / 1.2 clip Shorts (#1–3)

# Upload sheet: Ep 1.1 / 1.2 clip Shorts (3), cut from KB's raw recordings

All: 1080×1920 · PPT-style frame · **KB's own voice** (no TTS credit needed) · −14 to −16 LUFS · captions burned in
Built by `channel-kit/tools/shorts/ep1_clip_shorts.py` (audio: highpass + noise reduction, loudnorm per Short);
thumbnails by `channel-kit/tools/shorts/ep2_clip_thumbs.py` (`*_thumb.jpg`, add in the YouTube mobile app at upload).
Playlist: **HR Leave Request Series (HRSD)** · Audience: not for kids · Category: Education · Altered content: No

**Overlap:** each one repeats a topic an earlier faceless (voice 9) Short already covers. Publish only one of each pair, or space them 2+ weeks apart:
| This Short | Same topic as |
|---|---|
| A. HR case model | Plan10 #8 (HR Service vs Record Producer) |
| B. Auto-populate demo | Ep 1.1 Short (auto-populate Manager/Location) |
| C. Console typo | Ep 1.2 Short B (that one shows the typo as `parsInt`; the real typo was `pareseInt`, see below) |

---

## A: The HRSD request model (45 s)
**File:** `ep11_hr_case_model.mp4` (+ `_thumb.jpg`) · **Related video: Ep 1.1**

**Title (pick one):**
1. ✅ `HR Service vs Record Producer vs HR Case in ServiceNow HRSD (45 Seconds)`
2. `How an HR Request Works in ServiceNow HRSD`

**Description:**
```
An employee needs something (leave, a policy question) and it becomes an HR case:
same idea as an incident, different table, different team.
The HR service is what's listed in the catalog. The record producer is the form underneath it.
Submit the form and the HR case is created.

From Episode 1.1 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #hrsd #shorts
```

**Tags:**
```
servicenow, service now, servicenow hrsd, hr service, record producer, hr case, employee center, servicenow tutorial, servicenow for beginners, servicenow tips
```

**Pinned comment:**
```
Which part confused you most when you started with HRSD? 👇
```

---

## B: Auto-populate Manager & Location, no script (36 s)
**File:** `ep11_autopopulate_demo.mp4` (+ `_thumb.jpg`) · **Related video: Ep 1.1**

**Title (pick one):**
1. ✅ `Auto-Populate Catalog Variables Without a Script (ServiceNow)`
2. `Auto-Populate Manager and Location on a ServiceNow Form`

**Description:**
```
No client script needed: open the variable › Auto-populate tab › pick the question it depends on
(Requested for) › pick the field to copy (Manager, Location).
Why didn't Employee type fill? It's on the HR profile, not the user table, so it needs a script (Ep 1.2).

From Episode 1.1 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #hrsd #shorts
```

**Tags:**
```
servicenow, service now, auto populate, catalog variables, record producer, servicenow catalog, servicenow hrsd, no code, servicenow tutorial, servicenow tips
```

**Pinned comment:**
```
What else do you auto-populate on your forms? 👇
```

---

## C: Client script broken? Check the console (40 s)
**File:** `ep12_console_typo.mp4` (+ `_thumb.jpg`) · **Related video: Ep 1.2**

**Title (pick one):**
1. ✅ `ServiceNow Client Script Not Working? Check the Browser Console`
2. `A Real Client Script Bug, Found in Seconds (ServiceNow)`

**Description:**
```
The form shows "There is a JavaScript error in your browser console" and a field stays empty.
Right-click › Inspect › Console. Here: ReferenceError: pareseInt is not defined.
One extra "e". Fix it to parseInt, save, test again: 5 days, balance updated.

From Episode 1.2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #javascript #shorts
```

**Tags:**
```
servicenow, service now, client script, servicenow debugging, browser console, javascript error, catalog client script, servicenow developer, servicenow tutorial, servicenow tips
```

**Pinned comment:**
```
What's the silliest typo that cost you an hour? 👇
```

---

## Before publishing (KB)
- Watch each once on a phone (cuts remove fillers, pauses and slow page loads).
- Brand scan done on captions: only ServiceNow Simplified is shown. The console shows your PDI's instance name, which is fine (not a client).
- Correction for the older voice-9 **Ep 1.2 Short B**: its screen says `parsInt → parseInt`, but the recording shows `pareseInt`. It is already live ("One Typo Broke My ServiceNow Form"), so pin the correction comment from `Shorts_Publishing_Schedule.md`.


---

# Explainer E1 (#4)

# Explainer E1 – YouTube upload sheet

| Item | Value |
|---|---|
| File | `E1_ServiceNow_AI_Explained.mp4` (10:16 incl. 20 s end-screen hold, 1920×1080 30 fps, −14.9 LUFS) |
| Captions | `E1_ServiceNow_AI_Explained.en.srt` (upload as English subtitles; "Otto" spelling fixed) |
| Thumbnail | `E1_thumbnail.jpg` (no face; `channel-kit/tools/long/e1_thumb.py`) |
| Playlist | ServiceNow Explained (new) |
| Publish | Sat Jan 23, 2027, 7:00 PM IST |
| Altered or synthetic content | AI narrator over graphics, no realistic person: read the examples next to the checkbox; tick it if unsure |

## Title (pick one)
1. **ServiceNow AI Explained: Otto, AI Agents & AI Agent Studio (2027)** (recommended, 66 chars)
2. Now Assist Is Now ServiceNow Otto: AI Agents & Agent Studio Explained (2027)

## Description
```
Now Assist, ServiceNow Otto, AI agents, agentic workflows, AI Agent Studio, AI specialists: what each one is, how they fit together, which licence tier you need, and where to start on a real project. In the Brazil release, Now Assist was renamed ServiceNow Otto, so this video covers both names.

Not demoed: this is an explainer built from ServiceNow's own Brazil documentation (updated Dec 26, 2026). Anything labelled "My take" is my opinion as a consultant.

In this video
• The rename: Now Assist is now ServiceNow Otto (and where you'll still see "Now Assist")
• The 5 layers of ServiceNow AI: policy, data, search, skills + agents, conversational layer
• Generative AI skill vs AI agent vs agentic workflow, and the Orchestrator
• AI Agent Studio, AI Skill Kit, AI Agent Advisor's automation opportunities (and their small print)
• AI specialists and the Autonomous Workforce
• Licence tiers: Foundation, Advanced, Prime
• Upgrade watch-out: from the December 2026 release many AI assets are OFF by default

Chapters
0:00 Intro
0:49 Now Assist is now ServiceNow Otto
1:36 The map: 5 layers
2:19 Generative AI skills
3:01 AI agents
3:26 Agentic workflows & the Orchestrator
3:54 Skill or agent?
4:40 AI Agent Studio
5:21 Automation opportunities
6:01 AI Skill Kit vs AI Agent Studio
6:26 AI specialists
7:05 Licensing: Foundation, Advanced, Prime
7:53 Where users meet it & governance
8:35 Upgrade watch-out
9:03 My take & recap

Sources (ServiceNow docs, Brazil)
• Enable AI documentation (PDF): https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-intelligent-experiences-enus.pdf
• Brazil release notes (PDF): https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-release-notes-enus.pdf
• AI Agent Studio: https://www.servicenow.com/docs/r/intelligent-experiences/enable-ai-experiences/ai-agent-studio.html

Licence entitlements vary by contract: confirm with your ServiceNow account team.

Voice: Kokoro TTS (open source, Apache 2.0)

#servicenow #servicenowai #nowassist
```

## Tags (12)
servicenow ai, servicenow otto, now assist, servicenow ai agents, ai agent studio, agentic workflows servicenow, servicenow brazil release, now assist vs ai agents, servicenow ai specialists, servicenow generative ai, servicenow 2027, servicenow tutorial

## Pinned comment
```
Which piece should I go deeper on next: AI Agent Studio, AI Skill Kit, or licensing? 👇 Note: "Otto" and "Now Assist" are the same experience; you'll see both names on instances for a while.
```

## End screen (last 20 s)
- Video: 15 ServiceNow Client Script & UI Policy Interview Questions (publishes Jan 30, so on Jan 23 use "Best for viewer" or the HRSD Ep 2 video)
- Playlist: HRSD Leave Request series
- Subscribe button

## Explainer Shorts (Sundays, from the same research)
1. Now Assist is now ServiceNow Otto (rename in 40 s)
2. Skill vs AI agent vs agentic workflow
3. Many AI assets are OFF by default after the Dec 2026 release
4. Foundation, Advanced, Prime: which tier gets what AI

## Before publishing
- [ ] Watch s03 (rename) and s13 (licensing) in full; skim the rest at 1.5×
- [ ] Listen to "Otto" once: if it sounds like "auto", tell me and I'll respell it
- [ ] Brand scan: only "ServiceNow Simplified" anywhere


---

# E1 Shorts (#5, 7, 12, 16)

# Upload sheet: Explainer E1 Shorts (4 Shorts)

All: 1080×1920 · PPT style · **Kokoro am_puck** · −14 LUFS · 32–38 s · captions burned in + `.srt` · Audience: not for kids · Category: Education · Altered or synthetic content: No (AI narrator over graphics)
Script: `channel-kit/tools/shorts/e1_shorts.py`, from `explainers/E1_AI_Explained_VO_Script.md` (official ServiceNow Brazil AI docs, Dec 26, 2026). Every hook slide says "From ServiceNow Brazil docs (Dec 2026)".
**Related video (all 4):** *ServiceNow AI Explained: Otto, AI Agents & AI Agent Studio (2027)*, published Sat Jan 23.
Every description ends with: `Voice: Kokoro TTS (open source, Apache 2.0)`
Pronunciation check: Kokoro says "Otto" as /ˈɑːɾoʊ/ ("AH-toh"), not "auto". Captions spell it Otto.

## Schedule (Sundays 7:00 PM IST, the calendar's Explainer Short slot)

| Date | # | File | Length | Title |
|---|---|---|---|---|
| Sun Jan 24 | A | `sns_e1_now_assist_is_otto.mp4` | 33 s | Now Assist Is Now ServiceNow Otto: The Brazil Rename in 30 Seconds |
| Sun Jan 31 | B | `sns_e1_skill_vs_agent_vs_workflow.mp4` | 38 s | ServiceNow AI: Skill vs AI Agent vs Agentic Workflow |
| Sun Feb 7 | C | `sns_e1_ai_off_by_default.mp4` | 32 s | ServiceNow AI Not Showing After the Upgrade? It's OFF by Default |
| Sun Feb 14 | D | `sns_e1_ai_licence_tiers.mp4` | 38 s | ServiceNow AI Agents: Foundation vs Advanced vs Prime |

The calendar planned Brazil Shorts for February Sundays. A and C are Brazil changes too, so they fit; move the Brazil-explainer Shorts one week later.

Hashtags (all): `#servicenow #servicenowai #shorts`

---

## Descriptions and tags

**A. Now Assist is now ServiceNow Otto**
```
In the Brazil release (GA Nov 2026), ServiceNow gave Now Assist a new name: ServiceNow Otto. Plugins read "ServiceNow Otto for IT Service Management" and the side panel is the Otto panel, but admin role names and older pages still say Now Assist. Same experience, two names.
Source: ServiceNow Brazil Enable AI documentation (Dec 26, 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowai #shorts
```
Tags: servicenow otto, now assist, now assist renamed, servicenow brazil release, servicenow ai, otto panel, servicenow generative ai, servicenow 2027, servicenow shorts

**B. Skill vs AI agent vs agentic workflow**
```
Generative AI skill: one task (summarize, draft), then control comes back to you.
AI agent: works toward a goal with LLM instructions plus tools (web search, record operations, flows).
Agentic workflow: one or more agents, coordinated by the Orchestrator.
One predictable task = skill. Several steps that depend on conditions = agentic workflow.
Source: ServiceNow Brazil Enable AI documentation (Dec 26, 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowai #shorts
```
Tags: servicenow ai agents, agentic workflow, ai agent studio, now assist skills, servicenow otto, servicenow generative ai, ai agent vs skill, servicenow ai explained, servicenow shorts

**C. AI OFF by default after the upgrade**
```
Starting with the December 2026 release, many ServiceNow AI assets are OFF by default: generative AI skills, AI agents, agentic workflows and AI specialists. Assets you already use stay ON after the upgrade.
Turn skills on in AI Admin Hub; agents, agentic workflows and AI specialists in AI Agent Studio.
Source: ServiceNow Brazil Enable AI documentation (Dec 26, 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowai #shorts
```
Tags: servicenow upgrade, servicenow ai not working, ai admin hub, ai agent studio, servicenow otto, now assist skills, servicenow brazil release, servicenow admin, servicenow shorts

**D. Foundation vs Advanced vs Prime**
```
ServiceNow product tiers (Brazil docs): Foundation = AI skills and routine AI agents. Advanced adds agentic workflows. Prime adds the autonomous AI workforce (AI specialists).
Foundation and Advanced: configure the out-of-the-box agents. Prime: build new agents from natural-language instructions.
Entitlements vary by contract: confirm with your ServiceNow account team.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowai #shorts
```
Tags: servicenow licensing, servicenow prime, servicenow product tiers, servicenow ai agents, ai agent studio, servicenow otto, servicenow ai specialists, servicenow pricing tiers, servicenow shorts

## Pinned comment (each Short, after it's live)
```
The full ServiceNow AI map (Otto, skills, agents, Agent Studio, licence tiers) is in the related video above 👆 What should I explain next?
```

## Before publishing
- [ ] E1 is public (Jan 23), then set it as the Related video on each Short
- [ ] Watch each Short once on a phone


---

# Interview #1 (#6)

# Interview #1 – YouTube upload sheet

| Item | Value |
|---|---|
| File | `Interview01_ClientScripts_UIPolicies.mp4` (13:15 incl. 20 s end-screen hold, 1920×1080 30 fps, −14.9 LUFS) |
| Captions | `Interview01_ClientScripts_UIPolicies.en.srt` (upload as English subtitles; API names spelled as code) |
| Thumbnail | **`Interview01_thumbnail_A.jpg`** (KB's pick; B kept as an A/B-test alternative), no face (`channel-kit/tools/long/iq1_thumb.py`) |
| Playlist | ServiceNow Interview Questions (new) |
| Publish | Sat Jan 30, 2027, 7:00 PM IST |
| Altered or synthetic content | Read the examples next to the checkbox. It's an AI narrator over slides, not a realistic person; tick it if unsure |

## Title (pick one)
1. **15 ServiceNow Client Script & UI Policy Interview Questions (2027)** (recommended)
2. ServiceNow Interview Questions: Client Scripts vs UI Policies, Explained (2027)
3. Client Script or UI Policy? 15 ServiceNow Developer Interview Questions

## Description
15 ServiceNow developer interview questions on client scripts and UI policies, each answered the way a senior developer would, with the exact form behaviour shown and one interview tip per answer.

What you'll learn:
• Which runs first on load: client scripts or UI policies, and who wins on the same field
• The 4 client script types (including onCellEdit) and why onChange starts with if (isLoading) return
• g_scratchpad vs GlideAjax, and why getXMLWait and client-side GlideRecord fail in scoped apps and Service Portal
• Reverse if false, On load, Run scripts, and UI policy vs data policy
• Catalog client scripts in the portal (UI Type), Isolate script, and debugging with the console
• When to use a UI policy, a client script, or no script at all

Chapters
0:00 Intro
0:44 Q1 Client script or UI policy: which runs first?
1:31 Q2 The 4 client script types
2:18 Q3 Why if (isLoading) return?
3:03 Q4 Stop a form from submitting
3:52 Q5 g_form vs g_user
4:39 Q6 g_scratchpad or GlideAjax?
5:26 Q7 Sync vs async GlideAjax
6:17 Q8 GlideRecord in a client script
6:57 Q9 Reverse if false & On load
7:46 Q10 UI policy actions vs Run scripts
8:29 Q11 UI policy vs Data policy
9:13 Q12 Catalog client script not running in the portal
9:57 Q13 Isolate script & the DOM
10:46 Q14 Debug a client script
11:37 Q15 UI policy, client script, or neither?
12:28 Recap

Mock-ups on screen are illustrative, not a live instance. Facts checked against ServiceNow docs:
• Client scripts: https://www.servicenow.com/docs/r/zurich/api-reference/scripts/client-scripts.html
• Supported client script types and APIs (Service Portal): https://www.servicenow.com/docs/r/zurich/platform-user-interface/service-portal/client-script-reference.html

Build it for real: HR Leave Request series, Episode 1.2 (client scripts + GlideAjax).

Voice: Kokoro TTS (open source, Apache 2.0)

#servicenow #servicenowinterview #servicenowdeveloper

## Tags (12)
servicenow interview questions, servicenow client script, servicenow ui policy, client script vs ui policy, servicenow developer interview, glideajax, g_scratchpad, servicenow data policy, servicenow tutorial, servicenow developer, servicenow 2027, servicenow cad

## Pinned comment
Which question would you add for the next interview video? 👇 I'll answer the best ones in Interview #2.

## End screen (last 20 s)
- Video: HRSD Leave Request Ep 1.2 (client scripts)
- Video: 30 ServiceNow Best Practices
- Subscribe button

## Shorts to cut from it (Related video = this video)
Q1, Q3, Q6, Q9, Q11, Q14, Q15, 2 a week from Feb 2.

## Before publishing
- [ ] Watch Q1 and Q15 in full; skim the rest at 1.5×
- [ ] Brand scan: only "ServiceNow Simplified" anywhere


---

# Interview #1 Shorts (#8–10, 13–15)

# Upload sheet: Interview #1 Shorts (6 Shorts)

All: 1080×1920 · PPT style · **Kokoro am_puck** · −14 LUFS · 38–46 s · captions burned in + `.srt` · Audience: not for kids · Category: Education · Altered or synthetic content: No (AI narrator over graphics, no realistic person)
Script: `channel-kit/tools/shorts/iq1_shorts.py`, cut from the fact-checked `interview-videos/Interview01_VO_Script.md`. Mock UI is labelled "Illustrative" on screen.
**Related video (all 6):** *15 ServiceNow Client Script & UI Policy Interview Questions (2027)*, published Sat Jan 30. Set it in Studio, because links in Shorts descriptions aren't clickable. The last line says "tap the related video".
Every description ends with: `Voice: Kokoro TTS (open source, Apache 2.0)`

Not cut: Q1 (Plan10 Short 1 covers it), Q6 (Plan10 Short 3), Q14 (the Ep 1.2 console Shorts).

## Schedule (7:00 PM IST, after Interview #1 is live)

| Date | # | File | Length | Title |
|---|---|---|---|---|
| Tue Feb 2 | F | `sns_iq_ui_policy_client_script_or_neither.mp4` | 46 s | UI Policy, Client Script, or Neither? The ServiceNow Interview Answer |
| Wed Feb 3 | D | `sns_iq_ui_policy_vs_data_policy.mp4` | 44 s | UI Policy vs Data Policy in ServiceNow (Interview Question) |
| Thu Feb 4 | B | `sns_iq_isloading.mp4` | 38 s | Why Every ServiceNow onChange Script Starts with isLoading |
| Tue Feb 9 | E | `sns_iq_catalog_script_portal.mp4` | 42 s | Catalog Client Script Not Working in Service Portal? Check These 2 Things |
| Wed Feb 10 | C | `sns_iq_reverse_if_false.mp4` | 41 s | Reverse if False in ServiceNow UI Policies, Explained (Interview Question) |
| Thu Feb 11 | A | `sns_iq_oncelledit.mp4` | 42 s | onCellEdit: The ServiceNow Client Script Type Everyone Forgets |

The calendar has 4 Interview #1 Short slots (Tue/Thu Feb 2–11). The 2 Wednesdays are extra: drop them if 3 a week is too many, and post D and C later.

Hashtags (all): `#servicenow #interviewquestions #shorts`

---

## Descriptions and tags

**F. UI policy, client script, or neither**
```
The interview answer in 4 steps:
1. Can configuration do it? Dictionary mandatory, default value, reference qualifier: no script.
2. Show, hide, mandatory or read-only on a condition: UI policy.
3. Logic, calculations or server data: client script (GlideAjax for the server).
4. Must it always hold, even outside the form: data policy or business rule.
Start with: "First, I check whether configuration can do it."
All 15 questions: see the related video.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: servicenow interview questions, ui policy vs client script, servicenow client script, servicenow ui policy, servicenow data policy, servicenow developer interview, servicenow best practices, servicenow tutorial, servicenow shorts

**D. UI policy vs data policy**
```
A UI policy runs in the browser, on the form. Imports and integrations never open the form, so it's skipped.
A data policy is enforced on the server: by default it also covers import sets, web services and scripts that write the record (import sets and SOAP can opt out). Tick "Use as UI policy on client" to show it on the form too.
If a rule must always hold, it's a data policy.
Docs: https://www.servicenow.com/docs/r/zurich/platform-administration/c_DataPolicy.html

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: servicenow data policy, ui policy vs data policy, servicenow ui policy, servicenow interview questions, servicenow mandatory field, servicenow import set, servicenow developer interview, servicenow tutorial, servicenow shorts

**B. isLoading**
```
onChange also fires while the form loads, when the field gets its saved value. The default template stops that:
if (isLoading || newValue === '') { return; }
isLoading = form is loading. newValue === '' = the user cleared the field. Delete it and your script runs every time the form opens.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: servicenow onchange client script, isloading servicenow, servicenow client script, servicenow interview questions, g_form, servicenow developer, servicenow scripting, servicenow tutorial, servicenow shorts

**E. Catalog client script in Service Portal**
```
Works in the classic view, nothing in the portal? Two checks:
1. UI Type: only "All" or "Mobile / Service Portal" run in the portal. "Desktop" is classic only.
2. Supported APIs: getXMLWait, client-side GlideRecord and direct DOM access still fail in the portal. Use g_form and GlideAjax with a callback.
Docs: https://www.servicenow.com/docs/r/zurich/platform-user-interface/service-portal/client-script-reference.html

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: catalog client script service portal, servicenow service portal, servicenow catalog client script, ui type servicenow, servicenow interview questions, glideajax, servicenow developer, servicenow tutorial, servicenow shorts

**C. Reverse if false**
```
Reverse if false: when the UI policy condition stops being true, its actions are undone (the mandatory star goes away). Unticked, the field stays mandatory even when the reason is gone.
On load: the policy also applies when the form opens, not only when a field changes.
Untick Reverse if false only when the action should stick. It's rare.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: servicenow ui policy, reverse if false servicenow, ui policy on load, servicenow mandatory field, servicenow interview questions, servicenow admin, servicenow tutorial, servicenow csa, servicenow shorts

**A. onCellEdit**
```
List edits skip the form, so onChange scripts and UI policies don't run there. onCellEdit is the 4th client script type: it runs when someone edits a list cell.
function onCellEdit(sysIDs, table, oldValues, newValue, callback) { callback(true); } // true = save, false = stop
The 4 types: onLoad, onChange, onSubmit, onCellEdit.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #interviewquestions #shorts
```
Tags: oncelledit servicenow, servicenow client script types, servicenow list edit, servicenow client script, servicenow interview questions, servicenow developer interview, servicenow scripting, servicenow tutorial, servicenow shorts

## Pinned comment (each Short, after it's live)
```
Full answers to all 15 Client Script & UI Policy questions: tap the related video above 👆 Which question should I cover next?
```

## Before publishing
- [ ] Interview #1 is public (Jan 30), then set it as the Related video on each Short
- [ ] Watch each Short once on a phone
- [ ] Cover frame: use the auto `_cover.jpg` (hook frame) or pick a frame in Studio


---

# Explainer E2 (#11)

# Explainer E2 – YouTube upload sheet

| Item | Value |
|---|---|
| File | `E2_ServiceNow_Brazil_Release_Explained.mp4` (9:56 incl. 20 s end-screen hold, 1920×1080 30 fps, −15.0 LUFS) |
| Captions | `E2_ServiceNow_Brazil_Release_Explained.en.srt` (upload as English subtitles; code names and "Otto" fixed) |
| Thumbnail | `E2_thumbnail.jpg` (no face; `channel-kit/tools/long/e2_thumb.py`) |
| Playlist | ServiceNow Explained |
| Publish | Sat Feb 6, 2027, 7:00 PM IST |
| Altered or synthetic content | AI narrator over graphics, no realistic person: read the examples next to the checkbox; tick it if unsure |

## Title (pick one)
1. **ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)** (recommended, 79 chars)
2. ServiceNow Brazil Upgrade: Basic Auth Is Going Away (and 12 Other Dev & Admin Changes)

## Description
```
Upgrading to the ServiceNow Brazil release? These are the platform changes that matter most for developers and admins, straight from ServiceNow's own Brazil documentation: basic authentication being prepared for deprecation, the new Basic Auth Restriction page, the getRefRecord cross-scope check, Developer Sandboxes patch changes, ServiceNow IDE and Build Agent, Next Experience defaults and the deprecations to plan for.

Not demoed: this is an explainer built from the official Brazil docs (PDF editions, updated Dec 2026). Anything labelled "My take" is my opinion as a consultant. Patch-specific changes name their patch.

Chapters
0:00 Intro
0:50 How to read the Brazil release notes
1:16 Basic authentication is on its way out
1:59 The Basic Auth Restriction page
2:25 Decide per account · new vs upgraded instances
3:07 Cross-scope getRefRecord
3:34 Search, audit and signing
4:17 API access policies
5:00 ServiceNow IDE and Build Agent
5:40 Developer Sandboxes
6:22 Workspace Builder vs UI Builder
6:47 Next Experience is the default
7:12 Date format, AI Search, Upgrade Console
7:37 Deprecations to plan for
8:14 My take: your Brazil checklist
8:54 Recap and next

Sources (ServiceNow docs, Brazil)
• Release notes: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-release-notes-enus.pdf
• Platform security: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-security-enus.pdf
• Platform administration: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-administration-enus.pdf
• Application development: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-application-development-enus.pdf
• Platform user interface: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-user-interface-enus.pdf
• Basic auth migration guidance: KB3220405 on Now Support

Watch next
• ServiceNow AI Explained: Otto, AI Agents & AI Agent Studio
• HRSD Leave Request series (Ep 3.2 moves an integration from basic auth to OAuth 2.0)

Voice: Kokoro TTS (open source, Apache 2.0)

#servicenow #servicenowbrazil #servicenowadmin
```

## Tags (12)
servicenow brazil release, servicenow brazil, servicenow upgrade, servicenow basic authentication, basic auth deprecation servicenow, servicenow oauth 2.0, servicenow release notes, servicenow developer sandboxes, servicenow ide, servicenow admin, servicenow 2027, servicenow tutorial

## Pinned comment
```
Quick check for your instance: All > Basic Auth Restriction shows which accounts still use basic auth (security_admin needed to change it). Which Brazil change hits your project first? 👇
```
(Menu path is from the docs; confirm it on your Brazil PDI before pinning.)

## End screen (last 20 s)
- Video: HRSD Ep 3.2 (OAuth 2.0) once live on Feb 13; until then ServiceNow AI Explained (E1)
- Playlist: ServiceNow Explained
- Subscribe button

## Possible Shorts from this video (not made yet)
1. Basic auth is going away: what to use instead (s04)
2. Basic Auth Restriction: tracking vs enforcing (s05–s06)
3. getRefRecord cross-scope check: new vs upgraded instances (s07)
4. Developer Sandboxes: Patch 2 and Patch 3 changes (s11)

## Before publishing
- [ ] Watch s04–s07 (security) in full; skim the rest at 1.5×
- [ ] Listen to s08 once ("Zing")
- [ ] On your Brazil PDI: confirm All > Basic Auth Restriction exists (also an Ep 3.1 check)
- [ ] Brand scan: only "ServiceNow Simplified" anywhere


---

# E2 Shorts (#17–20)

# Upload sheet: Explainer E2 Shorts (4 Shorts)

All: 1080×1920 · PPT style · **Kokoro am_puck** · −14 LUFS · 30–39 s · captions burned in + `.srt` · Audience: not for kids · Category: Education · Altered or synthetic content: No (AI narrator over graphics)
Script: `channel-kit/tools/shorts/e2_shorts.py`, from `explainers/E2_Brazil_Release_VO_Script.md` (official ServiceNow Brazil docs PDFs, Dec 2026). Every hook slide says "From ServiceNow Brazil docs (Dec 2026)".
**Related video (all 4):** *ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)*, published Sat Feb 6.
Every description ends with: `Voice: Kokoro TTS (open source, Apache 2.0)`

## Schedule (7:00 PM IST; A takes the Thu Feb 18 Basic Auth slot, then Sundays)

| Date | # | File | Length | Title |
|---|---|---|---|---|
| Thu Feb 18 | A | `sns_e2_basic_auth_going_away.mp4` | 39 s | ServiceNow Basic Auth Is Being Deprecated: What to Use Instead |
| Sun Feb 21 | B | `sns_e2_basic_auth_restriction.mp4` | 36 s | ServiceNow Basic Auth Restriction: Tracking vs Enforcing Mode |
| Sun Feb 28 | C | `sns_e2_getrefrecord_scope_check.mp4` | 30 s | getRefRecord Cross-Scope Check: New vs Upgraded ServiceNow Instances |
| Sun Mar 7 | D | `sns_e2_developer_sandboxes_patches.mp4` | 33 s | ServiceNow Developer Sandboxes: What Brazil Patch 2 and 3 Changed |

**Overlap:** the calendar has a planned Short on Thu Feb 18, "Basic Auth vs OAuth 2.0 in 40 seconds". Short A covers the same ground three days later.
Decision (Dec 29): A replaces the Feb 18 Short; B–D move up one Sunday.

Hashtags (all): `#servicenow #servicenowbrazil #shorts`

---

## Descriptions and tags

**A. Basic auth is being deprecated**
```
In the ServiceNow Brazil release, basic authentication (username + password on every API call) is being prepared for future deprecation. It still works, with restrictions. The docs recommend OAuth 2.0, mutual TLS or federated tokens; if you need a shared secret, use an API key or HMAC token with an API access policy. Newly provisioned instances restrict basic auth by default, so test your integrations on a fresh instance.
Source: ServiceNow Brazil platform security documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: servicenow basic authentication, basic auth deprecation, servicenow oauth 2.0, servicenow brazil release, servicenow integration, servicenow rest api, api access policy servicenow, servicenow security, servicenow shorts

**B. Basic Auth Restriction page**
```
ServiceNow Brazil adds a Basic Auth Restriction page (security_admin role to change it). Tracking mode only records which accounts use basic auth; enforcing mode blocks them, unless the account is web service access only, presents a valid MFA one-time password, or has the snc_basic_auth_api_access role. My tip: run tracking mode first and read who shows up.
Source: ServiceNow Brazil platform security documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: basic auth restriction, servicenow basic authentication, servicenow security admin, servicenow brazil release, servicenow integration user, web service access only, servicenow mfa, servicenow admin, servicenow shorts

**C. getRefRecord cross-scope check**
```
The property glide.script.enforce_scope_checks_on_get_ref_record makes getRefRecord() follow cross-scope access rules consistently. Starting with Brazil it's true on new instances; on upgraded instances it's false, so you opt in. If your scoped app reads another scope's records, test with the check on. (The code line on screen is an illustrative example.)
Source: ServiceNow Brazil platform administration documentation (Dec 2026), KB3142985.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: getrefrecord, servicenow scoped app, cross scope access servicenow, servicenow system property, servicenow brazil release, servicenow developer, glide element api, servicenow scripting, servicenow shorts

**D. Developer Sandboxes patch changes**
```
Brazil gives you four free Developer Sandboxes (production and non-production must both be on Brazil; run licence setup from production). From Brazil Patch 2, sandboxes aren't enabled automatically: set glide.dev_sandbox.enabled to true first. From Patch 3, upgrades keep sandboxes, but clones still retire them, so save your work before a clone.
Source: ServiceNow Brazil application development documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: servicenow developer sandboxes, servicenow brazil patch 3, servicenow brazil release, servicenow developer, servicenow clone, servicenow upgrade, glide.dev_sandbox.enabled, servicenow app development, servicenow shorts

## Pinned comment (each Short, after it's live)
```
Every Brazil change for developers and admins is in the related video above 👆 Which one hits your project first?
```

## Before publishing
- [ ] E2 is public (Feb 6), then set it as the Related video on each Short
- [ ] Decide the Feb 18 overlap (see above)
- [ ] Watch each Short once on a phone
