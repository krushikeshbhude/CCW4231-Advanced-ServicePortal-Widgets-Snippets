# ServiceNow Simplified: HR Leave Request Series
## Episode 3.1: Connect HRSD to the HRIS over REST (Basic Auth)
### Recording script: everything in one file

**Dry run first:** `HRSD_Episode3_1_Build_Guide.md` (every click, off camera) · **Deck:** `HRSD_Episode3_1.pptx` (8 slides; 4K PNGs in `slides_3_1/`) · **Target length:** 22–28 min · **Two instances:** A = HRSD, B = Mock HRIS
**Voice:** senior colleague explaining over coffee. **Part 2 of this episode (3.2):** errors, safe retry, OAuth 2.0.

**How to read this file**
- **Bold [brackets]** = what's on screen / what you do. *Italics* = notes to you, don't read them out.
- **SLIDE VO** boxes: read one numbered line, pause about 1 second, then the next. Record each slide as its own file
  (`slide1` … `slide8`) in a separate audio pass, like Ep 2.
- ⚠️ = check it off camera first; if it differs on your instance, say what's on your screen, not what's written here.

---

## PART 1: CHECK BEFORE YOU RECORD

### Instance B: Mock HRIS
- [ ] Logged in today (PDIs sleep after inactivity)
- [ ] Table `u_hris_leave_management`: Employee ID, Leave Type (100 Annual · 200 Casual · 300 Sick · 400 Flexi), Start Date,
      End Date, Days Taken, Approval, Approval Reference, Number (auto, `HRIS0001001`), Request Status (100–400)
- [ ] Delete old test records, so the list is empty or clean when you show it
- [ ] **Not built yet** (you build these on camera): role, integration user, ACL, Scripted REST API
- [ ] Have a long random password ready in your password manager for the integration user (never typed slowly on camera)

### Instance A: HRSD
- [ ] **Back up the Ep 2 flow** (Copy flow, or note the version) before editing it
- [ ] REST step visible in Action Designer ✅ (you confirmed)
- [ ] A test employee **with** a manager, both with an **email** on their user record
- [ ] ⚠️ **Get Catalog Variables** on the HR case lists your Leave Request record producer's variables (test once)
- [x] **Leave duration** holds a whole number like `3` ✅ (KB, 17 Dec)
- [ ] ⚠️ `leave_category` choice **values** are `100`/`200`/`300`/`400` (Question Choices → Value column)
- [ ] Optional quick fix from Ep 2: short description "…for System Administrator". If you fix it, mention it in one line
      in the recap section (line provided)

### Recording setup
- [ ] Browser zoom 125% (Flow Designer 150%), record a **1920×1080 window**, not the full 4K screen
- [ ] Turn off the column-name pills on forms (unless you want them in a shot)
- [ ] Never leave a password field on screen; I'll blur, but don't linger
- [ ] Only "ServiceNow Simplified" on screen; call B "Mock HRIS"

---

## PART 2: THE SCRIPT

### [0:00] Cold open
**[Screen: montage. Manager clicks Approve on A → case shows work note "Recorded in HRIS: HRIS0001001" → switch to B, the
record is there]**

Last episode ended with someone in HR typing the leave into the HRIS by hand. Today that step disappears. The manager clicks
approve, and a few seconds later the leave is in the HRIS, and the HR case has the HRIS number written on it. Nobody typed anything.

That's a real REST integration between two systems, and by the end of this video you'll have built both sides of it.

> **SLIDE VO · slide 1** (`slide1`)
> 1. Episode three, part one. Connect HRSD to the HRIS, over REST.

---

### [0:25] Series intro
**[Screen: intro card / face-cam]**

Hey, I'm KB, and welcome to ServiceNow Simplified. This is part of a series where we build a full HR leave request
application, end to end, the way you'd build it on a real project. If you're new, start with Episode 1. The playlist is in the description.

*Promise from the Ep 2 pinned comment ("where does leave data live?"). Read 1–2 real answers, 10–15 s. Never name a
company you've worked for; reading a viewer's answer is fine.*
- If there are answers: "Last episode I asked where your leave data actually lives. [Name] said [answer], and that's
  exactly why we're doing this today: whatever the HRIS is, the pattern is the same."
- If there are none: "Last episode I asked where your leave data lives. Drop your answer below, I read them all."

---

### [0:50] Where we are
> **SLIDE VO · slide 2** (`slide2`)
> 1. Episode one built the form. An employee submits a leave request, and an HR case is created.
> 2. Episode two added the approval. The manager approves or rejects, and the case closes.
> 3. But after approval, someone in HR still types the leave into the HRIS by hand.
> 4. Today, ServiceNow sends it automatically.

Why does that manual step matter? Because it's where things go wrong on real projects. Someone's on holiday, the leave never
gets recorded, and payroll can pay the wrong amount. Every manual copy between two systems is a place for that to happen.

---

### [1:40] Today's plan
> **SLIDE VO · slide 3** (`slide3`)
> 1. Instance A is our HRSD. Instance B is the mock HRIS. It stands in for Workday or SAP.
> 2. When the manager approves, a flow on A calls a REST API on B.
> 3. B creates the leave record and sends back its number.
> 4. A writes that number on the HR case, and closes it.
> 5. Today we use Basic Auth. In part two we handle errors, and upgrade to OAuth two point oh.

One honest note. On a real project, you don't build the HRIS side. Workday or SAP already has an API, and they give you the
documentation. We're building B ourselves so you can see both ends of the wire. That makes the client side much easier to understand.

---

### [2:40] The contract
> **SLIDE VO · slide 4** (`slide4`)
> 1. Before anyone builds anything, both sides agree on a contract.
> 2. A sends six fields. Employee email, leave type, start and end date, days taken, and the HR case number.
> 3. Plus who approved it.
> 4. B answers two zero one, created, with its record number.
> 5. If the same case is sent twice, B answers two hundred, with the record it already has. That matters in part two.
> 6. Anything wrong with the data is a four hundred.

**[Face-cam or slide hold]**

Two choices worth pointing out. First, the employee is identified by **email**, not by name, and not by a ServiceNow
record ID. Names aren't unique, and an HRIS never shares ServiceNow's internal IDs. Use a business key that both systems know.

Second, dates go as year-month-day. Never send dates in a user's display format between systems. One person's
"03/04" is March, another person's is April.

---

## BUILD 1: Instance B: the API

### [4:00] Who is allowed to call it
**[Overlay: Instance B] [Screen: B, User Administration → Roles → New]**

> **SLIDE VO · slide 5** (`slide5`)
> 1. The caller is never an admin. It's an integration user that can't log in to the screen.
> 2. It gets one role, and that role can do one thing: call this API.
> 3. If the password ever leaks, the attacker gets a user that can't log in, with almost no rights.

First, a role. I'll call it `u_hris_integration`. No other roles inside it.

**[Save. User Administration → Users → New]**

Now the user. User ID `hris.integration`, first name HRIS, last name Integration. And this checkbox is the important one:
**Web service access only**. This user can call APIs, but it can never log in to the UI. Set a password. I'm using a long random
one from my password manager. **[Blur]** Then add the role `u_hris_integration`, and nothing else.

*⚠️ If "Web service access only" isn't on the form, configure the form and add it. It's the `internal_integration_user` field.*

---

### [6:30] The Scripted REST API
**[Screen: System Web Services → Scripted Web Services → Scripted REST APIs → New. Application scope: Global]**

Name: `HRIS Leave`. API ID: `hris_leave`. Submit.

**[Point at Base API path]**

Look at the base path. It's `/api/`, then a namespace, then `hris_leave`. In global scope the namespace is your instance's
company code, so yours will be different from mine. Don't type it. Copy it from here when we need it.

**[Resources related list → New]**

Resource name: `Create leave`. HTTP method: **POST**. Relative path: `/leave`.

**[Security tab]**

*⚠️ Check what your release shows here before recording.* Requires authentication is ticked: no anonymous calls.
Requires ACL authorization is ticked, and I'm creating an ACL so only our integration role can call it.

**[Elevate role → security_admin first (creating ACLs needs it). Create a REST_Endpoint ACL requiring u_hris_integration, or pick it in the ACL field. Save]**

One thing that catches people: creating an ACL needs the elevated security admin role, even as admin. Elevate first.

**[Script field. Paste and walk through, don't type live]**

```javascript
(function process(request, response) {
    var body = request.body.data || {};
    var required = ['employee_id', 'leave_type', 'start_date', 'end_date', 'days_taken', 'approval_reference'];
    for (var i = 0; i < required.length; i++) {
        if (body[required[i]] === undefined || body[required[i]] === null || body[required[i]] === '') {
            return fail(response, 400, 'Missing field: ' + required[i]);
        }
    }
    var dateRe = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRe.test(body.start_date) || !dateRe.test(body.end_date)) {
        return fail(response, 400, 'Dates must be yyyy-MM-dd');
    }
    if (body.end_date < body.start_date) {
        return fail(response, 400, 'end_date is before start_date');
    }
    if (['100', '200', '300', '400'].indexOf(String(body.leave_type)) < 0) {
        return fail(response, 400, 'Unknown leave_type: ' + body.leave_type);
    }
    if (!/^\d+$/.test(String(body.days_taken)) || parseInt(body.days_taken, 10) < 1) {
        return fail(response, 400, 'days_taken must be a whole number of 1 or more');   // "2.5" is rejected, not cut to 2
    }
    var days = parseInt(body.days_taken, 10);

    // One HRIS record per HR case: if it already exists, return it instead of creating a second one
    var existing = new GlideRecord('u_hris_leave_management');
    existing.addQuery('u_approval_reference', body.approval_reference);
    existing.setLimit(1);
    existing.query();
    if (existing.next()) {
        response.setStatus(200);
        response.setBody({ number: existing.getValue('u_number'), sys_id: existing.getUniqueValue(), duplicate: true });
        return;
    }

    var gr = new GlideRecord('u_hris_leave_management');
    gr.initialize();
    gr.setValue('u_employee_id', body.employee_id);
    gr.setValue('u_leave_type', String(body.leave_type));
    gr.setValue('u_start_date', body.start_date);
    gr.setValue('u_end_date', body.end_date);
    gr.setValue('u_days_taken', days);
    gr.setValue('u_approval_reference', body.approval_reference);
    gr.setValue('u_approval', body.approved_by || '');
    gr.setValue('u_request_status', '200');   // Leave approved
    var id = gr.insert();
    if (!id) {
        return fail(response, 500, 'Insert failed');
    }
    response.setStatus(201);
    response.setBody({ number: gr.getValue('u_number'), sys_id: id });

    function fail(res, code, msg) {
        res.setStatus(code);
        res.setBody({ error: msg });
    }
})(request, response);
```

Walk through it in four parts:
1. **Check the data.** Every required field is there, the dates are year-month-day, the end isn't before the start,
   the leave type is one we know, and days taken is a real number. If anything fails, we answer four hundred with a clear
   message. Never let bad data into the system of record.
2. **Already recorded?** If this HR case number is already here, we return the existing record with two hundred.
   You'll see why that matters in part two, when we add retries.
3. **Create the record.** Write the fields. Request status two hundred, leave approved.
4. **Answer two zero one,** with the HRIS number.

**[Save]**

---

### [11:30] Test B on its own
**[Screen: REST API Explorer on B. Namespace → HRIS Leave → Create leave. Paste body]**

```json
{ "employee_id": "abel.tuter@example.com", "leave_type": "100", "start_date": "2026-12-22",
  "end_date": "2026-12-24", "days_taken": 3, "approval_reference": "TEST-0001", "approved_by": "test" }
```

Before we touch Instance A, test B on its own. If something breaks later, you'll know it's not this side.

**[Send → 201, number HRIS000xxxx]** Two zero one, and here's the HRIS number.

**[Send again → 200, duplicate: true]** Same request again, and we get two hundred with the same number. It didn't create a
second record.

**[Change end_date to 2026-12-20 → 400]** And bad data gets a four hundred with the reason.

*The Explorer calls as you, the admin. The real test of the integration user is A's first call. Delete the TEST record now.*

**[Delete the test record]**

---

## BUILD 2: Instance A: credentials and the action

### [13:30] Where the password lives
**[Overlay: Instance A]**

> **SLIDE VO · slide 6** (`slide6`)
> 1. Instance A needs B's address, and a password. Neither goes in a script or a flow.
> 2. A connection and credential alias holds both.
> 3. The flow only knows the alias name.
> 4. Change the password, or switch to OAuth, and the flow doesn't change at all.

**[Screen: Connections & Credentials → Connection & Credential Aliases → New]**

Name: `HRIS Leave`. Type: Connection and Credential. Save.

*⚠️ Your action lives in the HR scope. If the REST step can't find this alias, check the alias's **Accessible from** setting (all application scopes), or create the alias in the same scope as the action. Test this off camera.*

**[Related list: Connections → New → HTTP(s) Connection]**

Name: `Mock HRIS`. Connection URL: Instance B's address, just the host, `https://` and the instance name. No path.

**[Credential field → New → Basic Auth Credentials]**

Name: `HRIS integration user`. User name: `hris.integration`. Password: the one we set on B. **[Blur]** Save.

So this is where the password lives: the credential store. Not in a script, not in a flow, not in a system property.

---

### [15:30] The action
**[Screen: Flow Designer → New → Action. Name: Create HRIS Leave. Scope: same as the Ep 2 flow ⚠️]**

Inputs: employee email, leave type, start date, end date, days taken, case number, approved by. All strings.

**Step 1: a Script step, build the JSON.**

```javascript
(function execute(inputs, outputs) {
    function ymd(v) {                       // make sure dates leave in yyyy-MM-dd
        if (/^\d{4}-\d{2}-\d{2}$/.test(v)) return v;
        var gd = new GlideDate();
        gd.setDisplayValue(v);              // converts the user's display format
        return gd.getValue();
    }
    outputs.payload = JSON.stringify({
        employee_id: inputs.employee_email,
        leave_type: inputs.leave_type,
        start_date: ymd(inputs.start_date),
        end_date: ymd(inputs.end_date),
        days_taken: inputs.days_taken,
        approval_reference: inputs.case_number,
        approved_by: inputs.approved_by
    });
})(inputs, outputs);
```
Output: `payload` (String).

Why build the JSON in a script and not by typing it into the REST step? If any value has a quote or a line break in it,
hand-typed JSON breaks. `JSON.stringify` never does.

**Step 2: the REST step.**
- Connection: **Use Connection Alias** → `HRIS Leave`. Look, the base URL fills itself from the alias.
- Resource path: the path we copied from B, plus `/leave`.
- HTTP method: POST.
- Header: `Content-Type` = `application/json`.
- Request body: the `payload` pill from step 1.
- ⚠️ Error handling: we need a 4xx/5xx answer to reach step 3, not stop the action. **Test off camera:** temporarily set a wrong resource path, run the action with Test, and check step 3 ran with status 404. If the action stopped instead, look for the step's *If this step fails* setting (or the action's Error Evaluation) and set it to continue.

**Step 3: a Script step, read the answer.** Inputs: the REST step's status code and response body.

```javascript
(function execute(inputs, outputs) {
    var data = {};
    try { data = JSON.parse(inputs.response_body || '{}'); } catch (e) {}
    data = data.result || data;             // Scripted REST wraps the body in "result"
    outputs.status_code = String(inputs.status_code);
    outputs.hris_number = data.number || '';
    var ok = outputs.status_code == '200' || outputs.status_code == '201';
    // a 404 page or an empty 500 has no JSON "error", so keep a short piece of the raw body instead
    outputs.error_message = ok ? '' : (data.error || String(inputs.response_body || 'no response body').substring(0, 200));
})(inputs, outputs);
```
Action outputs: `status_code`, `hris_number`, `error_message`. **[Save, Publish]**

---

### [19:30] Change the Ep 2 flow
**[Screen: open Leave Request Approval process]**

> **SLIDE VO · slide 7** (`slide7`)
> 1. Only the approved branch changes.
> 2. Get the leave details, and call the HRIS.
> 3. Two zero one or two hundred: write the HRIS number on the case, and close it.
> 4. Anything else: the case goes to the HR team with the error, exactly like the manual step in episode two.
> 5. The manual step isn't deleted. It becomes the fallback.

In the approved branch, I remove the old "close the case" step and add:

1. **Get Catalog Variables**: record = the trigger's HR case, template = Leave Request. Move `leave_category`, `start_date`,
   `end_date`, `leave_duration` to Selected.
2. **Create HRIS Leave**: employee email = Subject person → Email. Approved by = Subject person → Manager → Email.
   Case number = the case Number. Leave type = `leave_category`, days taken = `leave_duration`, dates from the variables.
3. **If** status code is 201 **or** 200:
   - Update record: work note `Recorded in HRIS: ` + HRIS number, additional comment "Your leave is approved and recorded",
     state Closed Complete.
4. **Else**:
   - Update record: work note `HRIS update failed (` status code `): ` error message, assignment group HR Total Rewards,
     state Work in Progress.

The rejected branch doesn't change. **[Save, Activate]**

---

## DEMO

### [23:00] End to end
**[Overlay: Instance A] Log in as the employee → submit a leave: Annual, 3 days**

**[Impersonate the manager → approve]**

**[Back to the HR case]** Work note: **Recorded in HRIS: HRIS000…**. Case closed. Nobody typed anything.

**[Overlay: Instance B] Open HRIS Leave Management list**

And here it is on B. Same email, annual leave, the same dates, three days, approved by the manager, the HR case number as the
reference, and status Leave approved.

**[Back to A → Flow executions → open the latest → expand the action → REST step]**

And here's the proof of what happened. The request we sent, status two zero one, and the response body with the number.
When something breaks, this execution view is the first place you look.

---

### [25:30] Recap + part 2
> **SLIDE VO · slide 8** (`slide8`)
> 1. A contract first. Then an API on the HRIS, called by an integration user with one role.
> 2. On HRSD, the address and password live in an alias, never in the flow.
> 3. An action calls the API. The flow writes the HRIS number back, or hands the case to HR.
> 4. Part two: we break it on purpose. Wrong password, bad data, HRIS down. And then we swap Basic Auth for OAuth, without touching the flow.

*Optional, if you fixed the Ep 2 short description:* "And if you noticed last episode's case said 'for System
Administrator', that's fixed. The record producer now uses the subject person."

That's part one. See you in part two.

---

## PART 3: PRODUCTION NOTES

- **End screen:** keep talking or hold the recap slide for **~20 s after your last line**. I replace those last 20 s
  with the end-screen card (`channel-kit/tools/long/ep2_finish/endcard.py`), with space for YouTube's video + subscribe elements.
- **Subtitles:** I generate an English `.srt` from the final cut (`tools/long/transcribe.py` + `make_srt.py`) with
  ServiceNow terms corrected; you upload it in Studio → Subtitles.
- **Blur list:** the integration user's password field, the Basic Auth credential password, any PDI admin password.
- **Overlays:** A/B badge on every switch (I add them in the edit, like Ep 2).
- **Zoom-ins I'll add:** the base API path, the Security tab, each script while you explain it, the REST step's alias
  field, the work note with the HRIS number, the execution's status 201.
- **Draft chapters** (I'll fix them to the real cut): 0:00 What we're building · 0:50 Where we are · 1:40 Plan · 2:40 Contract ·
  4:00 Integration user · 6:30 Scripted REST API · 11:30 Test on B · 13:30 Alias + Basic Auth · 15:30 The action ·
  19:30 Flow change · 23:00 Demo · 25:30 Recap.
- **If something fails while recording:** keep going if it's interesting (a real 400 or 401 is good content), and say
  what the error tells you. Ep 2's best moments were the fixes.
- **Shorts from this part:** "Never put a password in a script: Connection & Credential aliases"; "Web service access
  only: the checkbox every integration user needs".
