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
