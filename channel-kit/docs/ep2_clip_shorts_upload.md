# Upload sheet: Ep 2 clip Shorts (5), cut from KB's own recording

All: 1080×1920 · PPT-style frame · **KB's own voice** (no TTS credit needed) · −14 LUFS · captions burned in
Built by `channel-kit/tools/shorts/ep2_clip_shorts.py` from the Ep 2 4K source + final audio.
Playlist: **HR Leave Request Series (HRSD)** · Audience: not for kids · Category: Education · Altered content: No
**Related video = Episode 2** (publish Ep 2 first). Shorts descriptions can't hold clickable links, so use the Related video field.

Publish order: **1 → 2 → 3 → 4 → 5**, 1–2 days apart. Space them from the voice-9 Ep 2 Shorts A/B/C.

---

## SHORT 1: Awaiting Acceptance fix (40 s)
**File:** `short1_awaiting_acceptance.mp4` (+ `_thumb.jpg` = custom thumbnail)

**Title (pick one):**
1. ✅ `HR Case Stuck in Awaiting Acceptance? One Case Option Fixes It (ServiceNow HRSD)`
2. `Approved, But the HR Case Won't Close? (ServiceNow HRSD)`

**Description:**
```
The approval went through, but the HR case went to Awaiting Acceptance instead of closing.
Fix: open the HR service › Case options › add "Skip Automatic User Acceptance State".
Now the case closes without waiting for the employee to accept.
Use it when the employee doesn't need to confirm the result (like an approved leave request).

From Episode 2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #hrsd #shorts
```

**Tags:**
```
servicenow, service now, servicenow hrsd, hr case, awaiting acceptance, hr service, case options, servicenow tutorial, servicenow tips, flow designer
```

**Pinned comment:**
```
When WOULD you keep user acceptance on? I'd keep it for cases where the employee must confirm the fix. 👇
```

---

## SHORT 2: Find the flow run for one HR case (39 s)
**File:** `short2_flow_executions.mp4` (+ `_thumb.jpg` = custom thumbnail)

**Title (pick one):**
1. ✅ `Which Flow Run Belongs to This HR Case? (ServiceNow Flow Designer Debugging)`
2. `Flow Didn't Fire? Check Executions + Source Record (ServiceNow)`

**Description:**
```
Debugging a flow? Open the flow › ⋯ menu › Executions.
Add the "Source record" column from the list settings (gear icon), then match your case number.
Open that execution to see every step: which branch ran and where the flow is waiting.

From Episode 2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #flowdesigner #shorts
```

**Tags:**
```
servicenow, service now, flow designer, flow executions, servicenow debugging, servicenow hrsd, hr case, servicenow developer, servicenow tutorial, servicenow tips
```

**Pinned comment:**
```
What's the first thing you check when a flow doesn't do what you expected? 👇
```

---

## SHORT 3: Record producer variable not reaching the case (34 s)
**File:** `short3_record_producer_mapping.mp4` (+ `_thumb.jpg` = custom thumbnail)

**Title (pick one):**
1. ✅ `Record Producer Variable Not Reaching the HR Case? 2 Fixes (ServiceNow)`
2. `Map a Record Producer Variable to an HR Case Field (ServiceNow HRSD)`

**Description:**
```
Your record producer variable isn't filling the field on the HR case? Two ways:
1. Name the variable the same as the case field (here: subject_person).
2. Or set it in the record producer script:
   current.opened_for = producer.subject_person;
Check the result on the generated case.

From Episode 2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #hrsd #shorts
```

**Tags:**
```
servicenow, service now, record producer, servicenow hrsd, hr case, record producer script, catalog variables, servicenow developer, servicenow tutorial, servicenow tips
```

**Pinned comment:**
```
Variable name or script: which one do you use on projects? 👇
```

---

## SHORT 4: Trigger condition on the HR service (41 s)
**File:** `short4_trigger_condition.mp4` (+ `_thumb.jpg` = custom thumbnail)

**Title (pick one):**
1. ✅ `Flow Firing for Every HR Case? Add This Trigger Condition (ServiceNow HRSD)`
2. `Flow Designer Trigger on an HR Case Table: Filter by HR Service (ServiceNow)`

**Description:**
```
An HR case table (a COE, like HR Total Rewards) holds cases for many HR services.
Trigger your flow on "Created" for that table and it runs for ALL of them.
Fix: add a trigger condition, HR service is <your service> (here: Leave request).

From Episode 2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #flowdesigner #shorts
```

**Tags:**
```
servicenow, service now, flow designer, flow trigger, trigger condition, servicenow hrsd, hr service, coe, hr case, servicenow tutorial
```

**Pinned comment:**
```
Which other conditions do you put on your flow triggers? 👇
```

---

## SHORT 5: Test the approval as the real approver (38 s)
**File:** `short5_impersonate_approver.mp4` (+ `_thumb.jpg` = custom thumbnail)

**Title (pick one):**
1. ✅ `Test ServiceNow Approvals as the Real Approver (Impersonate User)`
2. `Don't Approve as Admin: Test Approvals Like This (ServiceNow)`

**Description:**
```
As admin you can approve anything, but that doesn't prove the manager can.
Impersonate the approver (profile menu › Impersonate user), open the portal,
find the approval under My tasks and approve it there.
Do this in a dev or test instance.

From Episode 2 of the HR Leave Request series. Full build: related video above ⬆️

#servicenow #hrsd #shorts
```

**Tags:**
```
servicenow, service now, impersonate user, servicenow approval, servicenow testing, employee center, servicenow hrsd, flow designer, servicenow tutorial, servicenow tips
```

**Pinned comment:**
```
What else do you always test while impersonating? Roles, ACLs, portal views... 👇
```

---

## Before publishing (KB)
- **Thumbnails** (`*_thumb.jpg`, 1080×1920, built by `channel-kit/tools/shorts/ep2_clip_thumbs.py`): in the YouTube **mobile app** at upload, tap the pencil on the thumbnail → *Add* → pick the `_thumb.jpg`. (custom Short thumbnails are a mobile-app upload option; if you don't see it, pick a frame instead). Key text sits in the centre so the feed crop keeps it.
- Watch each once on a phone. #2–#5 are trimmed harder (fillers and pauses cut; #3 joins two moments, #5 skips the page loads), so flag any cut that sounds abrupt.
- Brand scan done on captions and frames: only ServiceNow Simplified is shown.
