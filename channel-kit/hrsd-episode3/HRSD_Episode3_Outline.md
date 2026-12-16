# HRSD Episode 3: Connect HRSD to the HRIS over REST (prep pack v2)

**Goal:** remove the manual step that Episode 2 ends with. Today an approved leave request closes the case, and someone in HR
types the leave into the mock HRIS by hand. In Episode 3, **Instance A (HRSD)** sends the leave to **Instance B (Mock HRIS)**
over REST at approval time. Instance B returns its record number, and A writes it back to the HR case before closing it.
The auth is shown twice: **Basic Auth** first, to get it working, then **OAuth 2.0**.

v2 (16 Dec 2026) replaces the first outline. The changes match what Episode 2 actually built:
- The table on B is **global** `u_hris_leave_management`, not a scoped app.
- The approved branch **closes the case** (Closed Complete).
- The no-manager path goes to **HR Total Rewards**.
- There is no "Leave Management Team" and no assignment step in the approved branch.

**Recommended split.** Ep 2 ran 39 minutes with one integration-free build. Ep 3 has twice the setup, so record it as two videos:

| Part | Content | Target |
|---|---|---|
| **3.1 Basic Auth end to end** | contract → API on B → integration user → alias + Basic Auth on A → action → flow change → demo | 22–28 min |
| **3.2 Errors + OAuth 2.0** | 401 / 400 / B-down demos → safe retry → OAuth 2.0 swap → demo | 18–22 min |

Two videos also give two chances in search ("ServiceNow REST integration Basic Auth" and "ServiceNow OAuth 2.0 between instances").

Status key: ✅ verified in ServiceNow docs or community · ⚠️ check on your instance before recording · ❓ I need your answer.

---

## 0. Architecture (slide)
```
Instance A (HRSD)                                       Instance B (Mock HRIS)
HR case approved ──► Flow: Leave Request Approval        Scripted REST API  POST /leave
                     └─ action "Create HRIS Leave" ──►   └─ inserts u_hris_leave_management
                        (alias: Basic → OAuth 2.0)   ◄── 201 { number, sys_id }
HR case ◄── work note "Recorded in HRIS: HRIS0001001" + close
```
Line to say: "Instance B stands in for Workday or SAP. On a real project their API already exists; we build it so you can
see both sides."

## 1. The contract (slide, ~2 min)
Request A → B (JSON):

| Field | Taken from on A | Written on B |
|---|---|---|
| `employee_id` | Subject person → Email ⚠️ demo users have email; employee number is often empty | `u_employee_id` |
| `leave_type` | Leave type variable (choice **value**, not label) | `u_leave_type`: 100 Annual · 200 Casual · 300 Sick · 400 Flexi ✅ (A's variable values must match ⚠️) |
| `start_date`, `end_date` | Date variables, sent as `yyyy-MM-dd` | `u_start_date`, `u_end_date` |
| `days_taken` | Leave duration variable | `u_days_taken` (integer) |
| `approval_reference` | HR case number | `u_approval_reference` |
| `approved_by` | Approver (Subject person → Manager → Email) | `u_approval` (string) |

Responses:

| Code | Meaning | What A does |
|---|---|---|
| **201** | Created; body `{ number, sys_id }` | work note + close the case |
| **200** | Already recorded (same `approval_reference`); returns the existing number | same as 201 (this is what makes a retry safe) |
| **400** | Bad data (missing field, end date before start date) | work note, case stays open with HR; **never retry** |
| **401 / 403** | Auth or role problem | work note, case stays open; fix the config |
| **5xx / timeout** | HRIS down | one retry, then work note and the case stays open |

The 200 "already recorded" rule is the teaching point that makes retries safe: without it, a retry after a timeout can create
the leave twice.

---

## 2. Instance B: build the API (3.1, ~8 min)

**2.1 Table additions (prep, can be off camera)**
- ⚠️ Add an **auto-number** so B has a human-readable reference: open the table record for `u_hris_leave_management`,
  go to the **Controls** tab, tick Auto-number, use prefix `HRIS`. A `Number` field is added.
- ✅ Confirmed from KB's screenshot (16 Dec): `u_employee_id`, `u_leave_type` (choice), `u_start_date`, `u_end_date`,
  `u_days_taken`, `u_approval` (string), `u_approval_reference`, and **`u_request_statue`** (choice, label "Request Statue").
- ✅ Typo fixed: **Request Status** / `u_request_status` (choice): 100 Leave requested · 200 Leave approved ·
  300 Leave rejected · 400 Leave cancelled. The API writes **200** (it's only called after approval).
- ✅ **Number** / `u_number` added. ⚠️ Confirm the table's **Controls** tab has Auto-number ticked (prefix `HRIS`): open a
  *new* record and the number should be pre-filled. Existing records stay empty; that's normal.
- Employee ID stays a **string with the email**, not a reference to sys_user. Even though both PDIs have the same demo users,
  a real HRIS never shares sys_ids with ServiceNow, so a business key (email / employee number) is the honest pattern.
- `u_employee_id` currently holds a name ("Abel Tuter"). From Ep 3 the API writes the **email** instead: names aren't
  unique. Say this on camera; it's a real-project point.

**2.2 Role + integration user**
- Role `u_hris_integration` (global; no other roles in it).
- User `hris.integration`. Tick **Web service access only** ✅, so it can't log in to the UI. Give it role `u_hris_integration`
  only, and a long random password stored in your password manager.
- ACL: one **create** and one **read** ACL on `u_hris_leave_management` requiring `u_hris_integration`. This is defence in
  depth: the API script uses GlideRecord, which doesn't apply ACLs, so the real gate is the role check on the API (next step).

**2.3 Scripted REST API** (System Web Services → Scripted Web Services → Scripted REST APIs), in **Global** scope:
- Name `HRIS Leave`, API ID `hris_leave`. Base path is shown on the record as `/api/<namespace>/hris_leave`. ⚠️ In global
  scope the namespace is your instance's company code; **copy the base path from the record**, don't type it.
- Resource `Create leave`, HTTP method **POST**, relative path `/leave`.
- Security tab: **Requires authentication** ✓, **Requires ACL authorization** ✓, and set the ACL to a new REST_Endpoint ACL
  that requires `u_hris_integration`. ⚠️ check the default ACL on your release; the point is that only the integration
  role can call it.
- Script:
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
    if (body.end_date < body.start_date) {            // safe: yyyy-MM-dd strings sort like dates
        return fail(response, 400, 'end_date is before start_date');
    }
    var days = parseInt(body.days_taken, 10);
    if (isNaN(days) || days < 1) {
        return fail(response, 400, 'days_taken must be a whole number of 1 or more');
    }

    // Idempotency: one HRIS record per HR case. A retry returns the existing record.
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
    gr.setValue('u_leave_type', body.leave_type);
    gr.setValue('u_start_date', body.start_date);
    gr.setValue('u_end_date', body.end_date);
    gr.setValue('u_days_taken', days);
    gr.setValue('u_approval_reference', body.approval_reference);
    gr.setValue('u_approval', body.approved_by || '');
    gr.setValue('u_request_status', '200');        // Leave approved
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
Notes:
- The leave type isn't checked against B's choices. A wrong value is saved as-is, so make the choice values match on both
  instances (B uses 100–400).
- `u_number` is only filled if auto-number is on (2.1).
- Optional extra check: reject a `leave_type` that isn't 100–400 with a 400. Good for the 400 demo in 3.2.

**2.4 Test on B before touching A.** In REST API Explorer, pick the namespace and `HRIS Leave`, send the sample body below,
and expect **201**. Send it again and expect **200 + duplicate: true**.
```json
{ "employee_id": "abel.tuter@example.com", "leave_type": "100", "start_date": "2026-12-22",
  "end_date": "2026-12-24", "days_taken": 3, "approval_reference": "HRC0000000-TEST" }
```
⚠️ Explorer calls as the logged-in admin. The real test of the integration user is A's first call (or a curl call from your
laptop with `-u hris.integration`). Delete the test records afterwards.

---

## 3. Instance A: Basic Auth + the action (3.1, ~10 min)

**3.0 REST step vs script: ✅ KB has the REST step, so record Path A. Path B stays here as a backup.**
- The **REST step** in Action Designer needs IntegrationHub ✅ (community: it isn't in the base system). On a PDI, check
  Action Designer → new action → add step → is **REST** listed? If not, look in Plugins for "IntegrationHub" / "Starter Pack"
  (`com.glide.hub.integrations`); on a PDI it may or may not be activatable ⚠️.
- **Path A (REST step available):** Connection & Credential alias. Best story: "swap the credential, flow untouched".
- **Path B (no REST step):** an Outbound **REST Message** + a **Script step** using `sn_ws.RESTMessageV2`. The story becomes
  "swap the auth on the REST Message, flow untouched". It's the same lesson, and the APIs used are long-standing and documented.

**3.1 Path A: alias, connection, credential**
1. Connections & Credentials → **Connection & Credential Aliases** → New: `HRIS Leave`, Type *Connection and Credential* ✅.
2. On the alias, create an **HTTP(s) Connection**: URL `https://<instanceB>.service-now.com`.
3. **Basic Auth Credentials**: user `hris.integration`, password. Attach it to the connection. Blur the password in the edit.
   Line: "The password lives in the credential store. It's never in the flow, never in a script."
4. Action Designer → **Create HRIS Leave** (scope: the same scope as the Ep 2 flow, **Human Resources: Core** ⚠️, or global; if
   the flow can't see the action, that's a scope problem).
   - Inputs: the six required contract fields + `approved_by` (optional).
   - REST step: Connection = *Use Connection Alias* `HRIS Leave`, resource path `/api/<namespace>/hris_leave/leave`,
     method POST, header `Content-Type: application/json`, body = JSON built from the inputs.
   - ⚠️ Set the REST step to **not fail the action on a non-2xx** (look for an error-handling option on the step) so the
     flow can read the status code. If your release has no such option, wrap the call in the flow's error handling.
   - Script step to parse the body → outputs `status_code`, `hris_number`, `error_message`.

**3.2 Path B: REST Message + Script step**
1. System Web Services → Outbound → **REST Message** `HRIS Leave`, endpoint
   `https://<instanceB>.service-now.com/api/<namespace>/hris_leave/leave`. Authentication type *Basic*, with a Basic Auth
   profile (`hris.integration`). HTTP Method `create` = POST, header `Content-Type: application/json`.
2. Action **Create HRIS Leave**, Script step:
```javascript
(function execute(inputs, outputs) {
    var payload = {
        employee_id: inputs.employee_id, leave_type: inputs.leave_type,
        start_date: inputs.start_date, end_date: inputs.end_date,
        days_taken: inputs.days_taken, approval_reference: inputs.approval_reference,
        approved_by: inputs.approved_by
    };
    try {
        var rm = new sn_ws.RESTMessageV2('HRIS Leave', 'create');
        rm.setRequestBody(JSON.stringify(payload));
        rm.setHttpTimeout(30000);
        var res = rm.execute();
        outputs.status_code = res.getStatusCode();         // 0 if no HTTP response (timeout / DNS)
        var text = res.getBody() || '';
        var body = {};
        try { body = JSON.parse(text); } catch (e) { body = {}; }
        // Scripted REST may wrap the body as { result: {...} } ⚠️ check on the first call
        var data = body.result || body;
        outputs.hris_number = data.number || '';
        outputs.error_message = data.error || (outputs.status_code >= 300 || outputs.status_code === 0 ? res.getErrorMessage() || text : '');
    } catch (ex) {
        outputs.status_code = 0;
        outputs.error_message = 'Call failed: ' + ex.message;
    }
})(inputs, outputs);
```

**3.3 Getting the leave values in the flow.** In the Ep 2 flow, before the action, add **Get Catalog Variables** on the
trigger's HR case (template: the Leave Request record producer). ⚠️ Check this action offers your record producer for the HR
case. If not, use a small Script step that reads `current.variables` (the HR case record's variables).

**3.4 Change the Ep 2 flow (approved branch only).** Today: *Approved → Update Record: Closed Complete + comment.* New:
```
If approved
 ├─ Get Catalog Variables
 ├─ Create HRIS Leave (inputs from variables + Subject person.Email + Manager.Email + case Number)
 ├─ If status_code is 201 or 200
 │    └─ Update Record: work note "Recorded in HRIS: <hris_number>", comment "Your leave is approved and recorded",
 │       state Closed Complete
 └─ Else
      └─ Update Record: work note "HRIS update failed (<status_code>): <error_message>",
         assignment group HR Total Rewards, state stays open (Work in Progress)
Else (rejected) - unchanged from Ep 2
```
Line to say: "The manual step from Episode 2 isn't gone. It's now the fallback: if the HRIS call fails, the case goes to HR
exactly like before."
- Optional: a `u_hris_reference` field on the case. ⚠️ The HR case table is in a scoped app, so adding a field from another
  scope can be blocked. The work note is enough for the video; skip the field unless it's quick on your instance.

**3.5 Demo (end of 3.1).** Submit a leave as a user with a manager. The manager approves. On A: work note with `HRIS…`
and the case is closed. Switch to B: the record exists with the same values. Show the **Flow execution** details with the
REST call's status 201.

---

## 4. Errors and retry (3.2, ~7 min)
Show three failures on purpose, one per class:
1. **401:** change the credential password on A → run → work note "(401)", case open with HR Total Rewards. Fix the password.
2. **400:** submit a leave with end date before start date (or temporarily send `days_taken` empty) → "(400) end_date is
   before start_date". Line: "Never retry a 400. It will fail the same way every time; a person has to fix the data."
3. **B down / 5xx:** temporarily change the endpoint to a wrong path (that gives a 4xx), or better, make the B script throw
   ⚠️, then show one retry.
   - Retry design: in the flow, if status is 0 or ≥ 500, **Wait 1 minute → call again once**. It's safe only because of
     the 200 "already recorded" rule on B.
   - ⚠️ Some releases have retry settings on the REST step / connection. Show them if present, but the flow-level retry
     works everywhere.

## 5. OAuth 2.0 (3.2, ~8 min)
**Why:** a long-lived password isn't sent on every call. Tokens expire and can be revoked, and you rotate a secret without
touching the user.

**Grant choice:** **client credentials**. It's machine to machine, with no user password at all. Verified ✅: inbound
client credentials is supported from the Washington DC release, off by default, and turned on with system property
`glide.oauth.inbound.client.credential.grant_type.enabled = true`, plus the **OAuth Application User** field on the OAuth
entity. Your PDIs are on a current release, so this applies. Fallback if it gives 401: password grant with `hris.integration`.

**Instance B (token issuer):**
1. Switch to **Global** scope. Create the system property above (type true|false, value true). Role needed: `oauth_admin`.
2. System OAuth → Application Registry → New → *Create an OAuth API endpoint for external clients*: name `HRSD client`.
   Note the Client ID; let the Client Secret generate. **Blur the secret.**
3. Configure the form to add **OAuth Application User** and set it to `hris.integration`. The token then acts as that
   user, so the role check on the API still applies.
4. Token URL: `https://<instanceB>.service-now.com/oauth_token.do`.

**Instance A (client):**
- **Path A:** System OAuth → Application Registry → New → *Connect to a third party OAuth Provider*. Enter the Client ID and
  secret from B, Default Grant type **Client Credentials**, Token URL as above. Then create an **OAuth 2.0 Credentials**
  record with that profile and **replace the Basic Auth credential on the alias** with it.
- **Path B:** same OAuth provider record. Then on the REST Message, set Authentication type **OAuth 2.0** with the matching
  OAuth profile.
- ⚠️ On the OAuth credential / REST Message, get a token once (**Get OAuth Token** link) to confirm it before running the flow.

**The point on camera:** run the same leave request again, and it gets 201. "The flow didn't change. The action didn't change.
Only the credential did."

Then show the token in **System OAuth → Manage Tokens** on B and revoke it. The next call fetches a new one automatically
⚠️ (check this on your instance before saying it).

## 6. Recap + bridge (1 min)
Contract → API on B → integration user → alias + Basic Auth → action → flow → errors + safe retry → OAuth 2.0 swap.
Next: Episode 4, notifications and SLAs (tell the employee, chase slow approvers).

---

## Prep checklist
- [ ] Both PDIs awake: log in to A and B the day before and again an hour before recording
- [x] Questions answered (16 Dec)
- [x] B: `u_request_status` recreated (100–400), `u_number` added
- [ ] B: auto-number ticked on the Controls tab (new record shows HRIS…)
- [ ] A: leave type variable values are 100 / 200 / 300 / 400 like B
- [ ] Turn off "show field names" (the column-name pills) before recording, unless you want them on screen
- [ ] B: integration user + role, API built, Explorer test 201 then 200, test records deleted
- [x] A: REST step available → Path A
- [ ] A: Get Catalog Variables shows your record producer on the HR case
- [ ] B: client-credentials property tested with one token call **before** recording 3.2
- [ ] Copy the Ep 2 flow first (or note its current version) so you can roll back
- [ ] Recording: browser zoom 125–150%, record a 1920×1080 window (not the full 4K screen), hide bookmarks bar
- [ ] Never show passwords or client secrets; I'll blur them, but avoid lingering on those fields
- [ ] Instance badges A/B on every switch (I add them in the edit)
- [ ] Brand rule: only "ServiceNow Simplified" on screen; B is "Mock HRIS"
- [ ] Mention once: Ep 2's case short description bug ("…for System Administrator") is fixed. Fix it in the record producer
      script first (e.g. `current.short_description = 'Leave request for ' + producer.subject_person.getDisplayValue();` ⚠️ test)

## Questions for KB before I write the script and deck
1. ~~REST step~~ ✅ available → Path A.
2. ~~Field names on B~~ ✅ all confirmed, typo fixed.
3. Leave type values: B ✅ 100–400. Still check A's variable uses the same values.
4. **Split:** OK to make Ep 3 two videos (3.1 Basic Auth, 3.2 errors + OAuth)?

## Short ideas from this episode
1. "Never put a password in a script: Connection & Credential aliases" (3.1)
2. "Your retry just created the leave twice" (the idempotency rule, 3.2)
3. "Don't retry a 400" (3.2)
4. "Basic Auth → OAuth 2.0 without touching the flow" (3.2)

## Sources checked (16 Dec 2026)
- Inbound client credentials: [Client Credentials](https://www.servicenow.com/docs/r/8yND1KuvF7tjP~F577YThQ/AEoiXu_obRnyp4EWAJnxPg),
  [Create the Client Credentials system property](https://www.servicenow.com/docs/r/platform-security/authentication/create-cc-sys-prop.html),
  [Community: inbound client credentials with Washington](https://www.servicenow.com/community/developer-blog/up-your-oauth2-0-game-inbound-client-credentials-with-washington/bc-p/3002074)
- REST step needs IntegrationHub: [Integration steps](https://www.servicenow.com/docs/r/zurich/integrate-applications/integration-hub/integration-steps.html),
  [Community: REST step not available](https://www.servicenow.com/community/developer-forum/rest-step-is-not-available-in-flow-designer/m-p/2883287),
  [Community: IntegrationHub Starter on developer instance](https://www.servicenow.com/community/workflow-automation-forum/integrationhub-starter-plugin-not-available-in-developer/m-p/3502308)
- Aliases: [Explore credentials, connections, and aliases](https://www.servicenow.com/docs/r/platform-security/connections-and-credentials/credentials-connections-alias.html)
- RESTMessageV2: [RESTMessageV2 API](https://docs.servicenow.com/bundle/washingtondc-api-reference/page/app-store/dev_portal/API_reference/RESTMessageV2/concept/c_RESTMessageV2API.html)
