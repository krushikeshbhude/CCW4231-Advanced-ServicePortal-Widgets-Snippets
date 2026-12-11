# Upload sheet: Shorts plan Dec 2026 (10 Shorts)

All: 1080×1920 · PPT style · voice 9 · −14 LUFS · 30–44 s · captions burned in + `.srt` · Audience: not for kids · Category: Education · Altered content: No
Scripts: `Shorts_Plan_Dec2026.md` (fact-checked). Mock UI is labelled "Illustrative" on screen.
Every description ends with: `Voice: Piper TTS, LibriTTS dataset (CC BY 4.0)`

**Publish order (from the plan):** 1 → 7 → 5, then 2, 3, 6, 9, 8, 4, 10, every 2–3 days.
**Related video** = the long video named per Short. Set it in YouTube Studio; it's said out loud in the last line.

| # | File | Length | Title | Hashtags | Related video |
|---|---|---|---|---|---|
| 1 | `sns_client_script_vs_ui_policy.mp4` | 42 s | Client Script or UI Policy: Which Runs First? (ServiceNow Interview Question) | #servicenow #interviewquestions #shorts | Leave Request Ep 1.2 |
| 2 | `sns_after_vs_async_business_rule.mp4` | 40 s | After vs Async Business Rule in ServiceNow (Interview Question) | #servicenow #businessrules #shorts | 30 ServiceNow Best Practices |
| 3 | `sns_gscratchpad_vs_glideajax.mp4` | 34 s | g_scratchpad or GlideAjax? Getting Server Data on a ServiceNow Form | #servicenow #glideajax #shorts | Leave Request Ep 1.2 |
| 4 | `sns_coalesce_transform_map.mp4` | 35 s | Coalesce in ServiceNow Transform Maps, Explained in 45 Seconds | #servicenow #transformmap #shorts | 30 ServiceNow Best Practices |
| 5 | `sns_gliderecord_in_loop.mp4` | 36 s | Stop Running GlideRecord Inside a Loop (ServiceNow Performance) | #servicenow #gliderecord #shorts | 30 ServiceNow Best Practices |
| 6 | `sns_setworkflow_false_data_fix.mp4` | 44 s | Update ServiceNow Records Without Firing Business Rules (setWorkflow false) | #servicenow #datafix #shorts | 30 ServiceNow Best Practices |
| 7 | `sns_hrsd_lifecycle_event.mp4` | 37 s | What Is a Lifecycle Event in ServiceNow HRSD? (Onboarding in 45 Seconds) | #servicenow #hrsd #shorts | Flow Designer in ServiceNow HRSD |
| 8 | `sns_hr_service_vs_record_producer.mp4` | 34 s | HR Service vs Record Producer in ServiceNow HRSD: Why You Need Both | #servicenow #hrsd #shorts | Leave Request Ep 1.1 |
| 9 | `sns_hrsd_interview_questions.mp4` | 44 s | 3 ServiceNow HRSD Interview Questions, Answered | #servicenow #hrsd #shorts | HRSD tutorials / Leave Request Ep 1.1 |
| 10 | `sns_csa_or_cad_first.mp4` | 31 s | CSA or CAD First? ServiceNow Certification Advice | #servicenow #servicenowcertification #shorts | How to Get Free ServiceNow Access (PDI) |

---

## Descriptions

**1. Client Script vs UI Policy**
```
On load, client scripts run first and UI policies run after, so when both set the same field, the UI policy usually has the last word. Test it on your own form.
Rule: UI policy for show/hide, mandatory, read-only. Client script only for logic a UI policy can't do (like server calls). Never set one field from both.
```
Tags: `servicenow, service now, servicenow interview questions, client script, ui policy, servicenow developer, servicenow admin, servicenow tutorial, g_form, servicenow tips`

**2. After vs Async Business Rule**
```
Both run after the record saves. After = same transaction, the user waits. Async = queued in the background, the user doesn't wait.
Use after when the result is needed right away; async for slow work (outbound REST, heavy calculations).
Catch: async has no previous, so changes(), changesTo() and changesFrom() don't work there.
```
Tags: `servicenow, service now, business rule, async business rule, after business rule, servicenow interview questions, servicenow developer, servicenow scripting, servicenow tutorial, servicenow tips`

**3. g_scratchpad vs GlideAjax**
```
On load: a display business rule fills g_scratchpad before the form is sent; the onLoad client script reads it with no extra call.
After a field changes: GlideAjax calls a client-callable Script Include and returns the answer.
Interview trap: GlideRecord in a client script is the wrong answer.
```
Tags: `servicenow, service now, g_scratchpad, glideajax, display business rule, script include, client script, servicenow interview questions, servicenow developer, servicenow tips`

**4. Coalesce**
```
Coalesce decides whether an import updates or inserts. Match on the coalesce field: update. No match: insert. No coalesce: every row inserts, so a second run duplicates everything.
Two coalesce fields = both must match. Choose a field that's unique and always filled (employee number), never a name.
```
Tags: `servicenow, service now, transform map, coalesce, import set, data import, servicenow integration, servicenow interview questions, servicenow admin, servicenow tips`

**5. GlideRecord in a loop**
```
A query inside a loop = one database call per row.
Fix 1: only need a count? GlideAggregate with COUNT, one query.
Fix 2: need the records? Collect the sys_ids, then one query with IN.
Fix 3: only need one row? setLimit(1).
```
Tags: `servicenow, service now, gliderecord, glideaggregate, servicenow performance, servicenow scripting, servicenow developer, servicenow best practices, background script, servicenow tips`

**6. setWorkflow(false)**
```
For one-off data fixes in a background script:
setWorkflow(false) skips business rules and engines for the update, and the change isn't audited (no history entry).
autoSysFields(false) keeps Updated / Updated by unchanged (global scope only).
Test in sub-prod first. Never use them in normal business logic.
```
Tags: `servicenow, service now, setworkflow, autosysfields, data fix, background script, servicenow scripting, servicenow interview questions, servicenow developer, servicenow tips`

**7. Lifecycle Event**
```
In HRSD, onboarding is a Lifecycle Event: one parent HR case split into activity sets (before day one, first day, first week).
Each set holds activities: HR tasks, employee tasks, approvals, IT requests. A set starts immediately, on a date, or after another set finishes.
Same pattern for offboarding.
```
Tags: `servicenow, service now, servicenow hrsd, lifecycle events, hr onboarding, employee onboarding, activity sets, hr service delivery, servicenow tutorial, servicenow tips`

**8. HR Service vs Record Producer**
```
Record producer = the form employees fill in on Employee Center (the front door).
HR service = the process behind it: COE and case table, template, fulfillment.
They're linked, so the case is created already set up the right way.
```
Tags: `servicenow, service now, servicenow hrsd, hr service, record producer, employee center, hr service delivery, servicenow admin, servicenow tutorial, servicenow tips`

**9. HRSD interview questions**
```
1. COE: a Center of Excellence (Payroll, Benefits…) with its own case table extending the core HR case.
2. HR profile: employee HR data kept apart from the user record, visible to HR roles.
3. Why admin can't open HR cases: HR data sits behind HR roles, and admin alone doesn't grant them. An admin can add the role, but that's a deliberate, visible step.
```
Tags: `servicenow, service now, servicenow hrsd, hrsd interview questions, servicenow interview questions, hr profile, center of excellence, hr service delivery, servicenow admin, servicenow tips`

**10. CSA or CAD first**
```
My take as a consultant: CSA first (tables, roles, forms, ACLs, update sets), then build something real on a free developer instance, then CAD.
What gets you hired is showing what you built.
Exam rules change: check ServiceNow University for current prerequisites.
```
Tags: `servicenow, service now, servicenow certification, csa, cad, servicenow admin, servicenow developer, servicenow career, servicenow pdi, servicenow tips`

---

## Before publishing
- [ ] Check every on-screen claim against your PDI (same ⚠️ list as in `Shorts_Plan_Dec2026.md`). These are faceless versions; if a PDI demo shows something different, tell me and I'll re-render.
- [ ] #10: check exam prerequisites on ServiceNow University before publishing.
- [ ] Brand scan: only "ServiceNow Simplified" ✅
