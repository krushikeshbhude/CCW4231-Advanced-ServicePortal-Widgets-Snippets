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
