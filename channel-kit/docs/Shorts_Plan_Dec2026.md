# Shorts plan, Dec 2026: 10 scripts, fact-checked

Source: KB's plan of 11 Dec 2026 (demand signals, 10 scripts, 4 clip ideas). This copy adds an accuracy pass.
**✏️ = line changed for accuracy · ⚠️ = demo this on your PDI before you say it.**
View counts and other channels' data in the plan were read by the plan's author; they were not re-checked here.
Competitor channel names are for research only. They never go on screen or in descriptions (brand rule).

## Record first
1. **#1 Client Script or UI Policy** (interview demand is the biggest)
2. **#7 Lifecycle Event in HRSD** (best topic for this channel, few HRSD Shorts compete)
3. **#5 GlideRecord in a loop** (mistake-and-fix, the format behind your 2nd and 3rd best Shorts)

## Rules for every Short (from the plan)
- Title = the phrase people search, then the hook: `After vs Async Business Rule in ServiceNow (Interview Question)`
- One question or one mistake per Short, under 50 s (100–130 spoken words)
- Recorded on your PDI, not slides. Your edge over text-card interview Shorts.
- Related video = one long video, and say it in the last line
- Hashtags: #servicenow + the topic (#hrsd only on HRSD Shorts); 3 total
- Lesson from the data: narrow edge cases (the 3 concept Shorts, 14–70 views) don't travel. Searched questions do.

## Clips to cut from existing videos (< 50 s, new hook recorded on top)
| From | Moment | Hook | Title |
|---|---|---|---|
| Incident demo | Impact × Urgency setting Priority | "Why is this incident P3, not P1?" | ServiceNow Incident Priority: Impact x Urgency Explained |
| Flow Designer in HRSD | Trigger firing an activity | "This onboarding task created itself." | Automate HRSD Onboarding Tasks with Flow Designer |
| Problem Management | Incident vs problem vs known error | "Fixing incidents isn't fixing the problem." | Incident vs Problem vs Known Error in ServiceNow |
| Service Desk workspace | One shortcut that saves clicks | "Agents, stop opening five tabs." | ServiceNow Service Desk Workspace Tip for Agents |

No more ZZ_YY clips: six is enough.

---

## 1. Client Script or UI Policy: Which Runs First? (ServiceNow Interview Question)
**Hook (0–2 s):** on screen "Client Script vs UI Policy. Who wins?" Say: "This interview question catches a lot of people."
**On screen:** one field. An onLoad client script makes it mandatory; a UI policy makes it not mandatory. Load the form.
**Script:**
> Same field. A client script makes it mandatory. A UI policy makes it optional. Which one wins? On load, client scripts run first, and UI policies run after. So when both touch the same field, the UI policy usually has the last word. ✏️ *(was "has the last word")* Don't take my word for it: load the form and look. My rule on projects: use a UI policy for show, hide, mandatory and read-only. Use a client script only for logic a UI policy can't do, like calling the server. And never set the same field from both. I build real client scripts in my Leave Request series. Link below.

⚠️ The order (onLoad client scripts → UI policies) is the common answer, but forum answers disagree on edge cases. Your on-screen demo is the proof, so make sure the result you show matches what you say.
**Related video:** Leave Request Ep 1.2.

## 2. After vs Async Business Rule in ServiceNow (Interview Question)
**Hook:** on screen "Your user is waiting because of this rule."
**On screen:** two business rules, When = after and When = async. Save a record and show the form return time.
**Script:**
> After and async business rules both run after the record saves. The difference is who waits. An after rule runs in the same transaction, so the user's form waits until it finishes. An async rule is queued and runs in the background, so the user gets control back straight away. Use after when the user needs the result right now, like a related record they'll open next. Use async for slow work: outbound REST calls, heavy calculations. One catch: in async there's no previous, ✏️ so changes, changesTo and changesFrom won't work either. More rules like this in my best practices video.

✏️ Added the `changes()` point: same cause, and it's the bug people actually hit.
⚠️ Make the timing difference visible (e.g. a short deliberate loop in both rules, on your PDI only).
**Related video:** 30 ServiceNow Best Practices Every Developer Should Know.

## 3. g_scratchpad or GlideAjax? Getting Server Data on a ServiceNow Form
**Hook:** on screen "Server data on a form. Two ways. One costs nothing."
**On screen:** display business rule filling g_scratchpad → onLoad client script reading it; then an onChange client script calling a client-callable Script Include via GlideAjax.
**Script:**
> Need server data on a form? If you need it when the form loads, use a display business rule. It runs on the server before the form is sent, and puts values into g_scratchpad. Your onLoad client script just reads them. No extra call. If you need data after the user changes a field, that's GlideAjax: the client script calls a client-callable script include, and gets the answer back. Interviewers like this one because the wrong answer is GlideRecord in a client script. I use GlideAjax in my Leave Request build, linked.

✅ No changes. ("One costs nothing": the scratchpad rides along with the form load, so no extra round trip. Fair.)
**Related video:** Leave Request Ep 1.2.

## 4. Coalesce in ServiceNow Transform Maps, Explained in 45 Seconds
**Hook:** on screen "Import the same file twice. Duplicates?"
**On screen:** transform map with Employee number = Coalesce; run the import twice; untick coalesce and run again.
**Script:**
> Import the same file twice. Do you get duplicates? Coalesce decides. Mark a field as coalesce in the transform map, say employee number, and ServiceNow looks for a target record with the same value. Match found: it updates that record. No match: it inserts a new one. No coalesce at all: every row is inserted, so the second run duplicates everything. Coalesce on two fields, and both must match. Pick a field that is unique and always filled, like an employee number. Never a name.

✅ No changes. ⚠️ If the source value is empty, behaviour depends on the "Coalesce empty fields" setting; don't put an empty row in the demo file.
**Related video:** none yet; use the Best Practices video. Candidate long video: HR data import.

## 5. Stop Running GlideRecord Inside a Loop (ServiceNow Performance)
**Hook:** on screen "This loop runs 1,000 queries."
**On screen:** background script with a GlideRecord on sys_user inside a loop over incidents, then the rewrite.
**Script:**
> Code like this shows up on real projects all the time. Loop through a thousand incidents, and inside the loop, query the user table for each one. That's a thousand extra database calls. Fix one: if you only need a count, don't loop. GlideAggregate with COUNT does it in one query. Fix two: if you need the records, collect the sys_ids first, then run one query with IN. Fix three: when you only need one row, add setLimit one. Same result, a fraction of the load. More in my 30 best practices video.

✏️ "always put setLimit on queries that only need one row" → "when you only need one row, add setLimit one" (same meaning, says the number).
⚠️ Run both versions on the PDI and show the time difference only if it's visible; don't put an invented number on screen.
**Related video:** 30 ServiceNow Best Practices Every Developer Should Know.

## 6. Update ServiceNow Records Without Firing Business Rules (setWorkflow false)
**Hook:** on screen "Fix 5,000 records. Send 0 emails."
**On screen:** background script data fix with the two lines highlighted; then the record's Updated by unchanged.
**Script:**
> Bulk data fix in a background script. If you just call update, every business rule runs, notifications can fire, and Updated by says your name on five thousand records. Two lines change that. setWorkflow false skips business rules and engines for that update, ✏️ and the change isn't audited, so it won't show in the history. autoSysFields false keeps updated and updated by as they were, in global scope. Use them for one-off data fixes only. Test in sub-prod first, and never put them in normal business logic, because you're skipping rules other people depend on.

✏️ Added "isn't audited": setWorkflow(false) also turns off audit for that update. Viewers who skip history on a data fix need to know that, and it's the kind of thing a commenter will call out.
⚠️ Check on the PDI that no notification fires and the history shows no entry, before using the "0 emails" hook.
**Related video:** 30 ServiceNow Best Practices Every Developer Should Know.

## 7. What Is a Lifecycle Event in ServiceNow HRSD? (Onboarding in 45 Seconds)
**Hook:** on screen "New joiner Monday. 14 things must happen."
**On screen:** an onboarding Lifecycle Event case on the PDI: activity sets, then the tasks each creates.
**Script:**
> New joiner starts Monday. Laptop, access, payroll, a welcome call, documents to sign. In HRSD, that's a Lifecycle Event. One parent HR case, split into activity sets: before day one, first day, first week. Each set holds activities, like HR tasks, ✏️ employee tasks, approvals or IT requests. A set can start straight away, on a date, or when another set finishes, so each person gets the right task at the right time. Same pattern for offboarding. I automate these with Flow Designer in my HRSD video, linked.

✏️ Activity examples now match what the docs list (HR/employee tasks, approvals); "checklist for the manager" removed. Trigger types now include "straight away" (Immediate), per the docs.
⚠️ Only name the activity types your PDI's LE case actually shows. "14 things" is illustrative: count what your demo case has, or drop the number.
**Related video:** Flow Designer in ServiceNow HRSD (Lifecycle Event activities).

## 8. HR Service vs Record Producer in ServiceNow HRSD: Why You Need Both
**Hook:** on screen "HRSD has two things that look the same. They aren't."
**On screen:** Employee Center form → record producer → the HR service it links to → the case it creates.
**Script:**
> In HRSD, the record producer is the form the employee fills in on Employee Center. The HR service is the process behind it: which COE and case table, which template fills the case, what fulfillment runs. The two are linked ✏️, so when the employee submits, the case is created already set up the right way. Short version: record producer is the front door, HR service is the process behind it. I build both, step by step, in Leave Request Ep 1.1.

✏️ Removed "who it goes to" (assignment usually comes from matching rules/templates, not the HR service itself) and "The record producer is linked to the HR service" → "The two are linked" (which record holds the link differs by setup; show the field on screen).
**Related video:** Leave Request Ep 1.1.

## 9. 3 ServiceNow HRSD Interview Questions, Answered
**Hook:** on screen "HRSD interview tomorrow? Learn these 3."
**On screen:** each question as a title card, then the PDI screen (COE case tables, an HR profile, an admin blocked from an HR case).
**Script:**
> One. What is a COE? A Center of Excellence, like Payroll or Benefits. Each has its own case table extending the core HR case, so you can secure and report per area. Two. What is an HR profile? It holds employee HR data separate from the user record, so only HR roles see it. Three. Why can't a system admin open HR cases? HR data is locked behind HR roles, and admin alone doesn't grant them. ✏️ An admin can give themselves the role, but that's a deliberate, visible step. That's on purpose: IT shouldn't read HR cases by default. Full HRSD builds on my channel.

✏️ Added the "admin can grant the role" line: without it, an experienced viewer will say "admin can just add the role", and they're right.
⚠️ Demo the admin block with a fresh admin user that has no HR roles.
**Related video:** HRSD Tutorials playlist or Leave Request Ep 1.1.

## 10. CSA or CAD First? ServiceNow Certification Advice
**Hook:** on screen "Admin cert or developer cert first?"
**On screen:** you on camera, then a split screen of what each exam covers.
**Script:**
> Admin cert or developer cert first? My take, as a consultant: CSA first. It teaches you how the platform fits together: tables, roles, forms, ACLs, update sets. Developers who skip that write code for problems configuration already solves. Then CAD, once you've built something real in a free developer instance. And whichever you pick, what gets you hired is showing what you built, not the badge. Here's how to get your free instance.

✅ No changes (it's opinion, and framed as "my take").
⚠️ Check current exam prerequisites on ServiceNow University before recording; they change.
**Related video:** How to Get Free ServiceNow Access (PDI).

---

## Sources used for the accuracy pass (community posts unless noted)
- Async BR has no `previous`; `changes()` etc. depend on it: ServiceNow Community, "Previous object in Async BR"
- onLoad order client scripts → UI policies (forum consensus, with disagreement on edge cases): ServiceNow Community, "Which runs first client script or ui policy?"
- setWorkflow(false) disables business rules, engines and audit; autoSysFields not allowed in scoped apps: ServiceNow Community threads on setWorkflow / autoSysFields
- LE activity set triggers (Immediate, Date, Condition, other activity sets) and activity types: ServiceNow docs, "Lifecycle Events activity set trigger types" / "Configure a lifecycle event activity"
