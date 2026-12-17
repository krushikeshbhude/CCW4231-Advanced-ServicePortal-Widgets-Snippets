# Ep 3.1 build guide: off-camera dry run

Build everything once off camera, in this order, ticking each box. Then delete what you built on **B** (role, user, ACL, API)
and record building it again on camera. On **A**, keep the alias and credential if you like; the action and flow change
are what you record.

Scripts to paste are in `HRSD_Episode3_1_Recording_Script.md` (same names, same code). This file only says where to click.
Labels can differ slightly by release; if a field isn't where this says, search the form, and note what your instance shows.

**Your variables (from your screenshot, 17 Dec):** `subject_person` (Requested For), `manager`, `leave_category` (Select Box),
`start_date`, `end_date` (Date), `leave_duration` (Single Line Text, Number regex).

---

## Before you start (2 min)
- [x] ✅ (KB, 17 Dec: values are 100–400) **Leave category values.** Open the `leave_category` variable → Question Choices. The **Value** column (not the Text)
      must be `100` / `200` / `300` / `400` like B's Leave Type. If the values are words (`annual`, `sick`…), tell me:
      I'll add a 4-line mapping to the action. Don't change the values themselves: Ep 1.2 client scripts may use them.
- [ ] Back up the Ep 2 flow: open it → ⋮ → **Copy flow**, name it `… (Ep 2 backup)`, don't activate the copy.

---

## Instance B: Mock HRIS

### B1. Role (1 min)
- [ ] All → **User Administration → Roles** → New
- [ ] Name `u_hris_integration` → Submit. No contained roles.

### B2. Integration user (2 min)
- [ ] All → **User Administration → Users** → New
- [ ] User ID `hris.integration` · First name `HRIS` · Last name `Integration`
- [ ] Tick **Web service access only**. Not on the form? Right-click the header → Configure → Form Layout → add it.
- [ ] Save, then **Set Password** (form link or the Password field, depending on release). Use a long random one; store it
      in your password manager.
- [ ] Roles related list → Edit → add `u_hris_integration` only → Save.

### B3. Scripted REST API (3 min)
- [ ] Check the scope picker (top right / gear) says **Global**.
- [ ] All → **System Web Services → Scripted Web Services → Scripted REST APIs** → New
- [ ] Name `HRIS Leave` · API ID `hris_leave` → Submit, then reopen it.
- [ ] Note the **Base API path**, e.g. `/api/<your company code>/hris_leave`. Copy it to a note.

### B4. Resource (3 min)
- [ ] Resources related list → New
- [ ] Name `Create leave` · HTTP method **POST** · Relative path `/leave`
- [ ] Script: paste the Scripted REST script from the recording script (BUILD 1).
- [ ] Security tab: **Requires authentication** ticked. **Requires ACL authorization** ticked. Leave the ACL field for now → Submit.
- [ ] Note the full **Resource path** shown after save (base path + `/leave`).

### B5. ACL so only the integration role can call it (3 min)
- [ ] Profile menu → **Elevate role** → tick `security_admin` → Update.
- [ ] All → **System Security → Access Control (ACL)** → New
- [ ] Type **REST_Endpoint** · Operation **execute** · Name: pick your `HRIS Leave` / `Create leave` resource
      (the picker shows the resource; on some releases you type the resource path).
- [ ] Requires role: `u_hris_integration` → Submit.
- [ ] Back on the resource's Security tab, put this ACL in the ACL field if it isn't there → Update.
- [ ] De-elevate.

### B6. Test B on its own (3 min)
- [ ] All → **System Web Services → REST → REST API Explorer**
- [ ] Namespace = your company code · API = `HRIS Leave` · pick **Create leave**
- [ ] Request body: the TEST JSON from the script → Send → **201** with an `HRIS000…` number.
- [ ] Send again → **200**, `duplicate: true`.
- [ ] Change `end_date` to `2026-12-20` → **400**, "end_date is before start_date".
- [ ] Delete the TEST record from `u_hris_leave_management`.

(The Explorer calls as you, the admin. The integration user is really tested by A's first call in A4.)

---

## Instance A: HRSD

### A1. Alias (2 min)
- [ ] All → **Connections & Credentials → Connection & Credential Aliases** → New
- [ ] Name `HRIS Leave` · Type **Connection and Credential** · Connection type **HTTP** → Save.
- [ ] Note the alias's scope. If it's Global and your action will be in the HR scope, set **Accessible from = All application scopes**.
      (You said the REST step can see aliases; just confirm this one shows up in A3.)

### A2. Connection + Basic Auth credential (3 min)
- [ ] On the alias → Connections related list → New → **HTTP(s) Connection**
- [ ] Name `Mock HRIS` · Connection URL `https://<instance-B>.service-now.com` (host only, no path)
- [ ] Credential field → magnifier → New → **Basic Auth Credentials**:
      Name `HRIS integration user` · User name `hris.integration` · Password: the one from B2 → Submit
- [ ] Select that credential on the connection → Submit. Check the connection is **Active**.

### A3. Action (8 min)
- [ ] Flow Designer (Workflow Studio) → New → **Action** · Name `Create HRIS Leave` · **Application = same scope as the Ep 2 flow**
- [ ] Inputs (all String): `employee_email`, `leave_type`, `start_date`, `end_date`, `days_taken`, `case_number`, `approved_by`
- [ ] **Step 1: Script.** Input variables = the 7 inputs. Paste the "build the JSON" script. Output: `payload` (String).
- [ ] **Step 2: REST.** Connection: **Use Connection Alias** → `HRIS Leave` (base URL fills itself).
      Resource path = B's resource path from B4. Method POST. Header `Content-Type: application/json`.
      Request body: Request type **Text** (or Raw) → drag the `payload` pill.
- [ ] **Step 3: Script.** Inputs `status_code` and `response_body` from step 2's pills. Paste the "read the answer" script.
      Outputs `status_code`, `hris_number`, `error_message`.
- [ ] Action outputs: map the 3 outputs → **Save**.

### A4. Test the action (5 min): this is checks 3 and 4
- [ ] Click **Test**. Fill: employee_email `abel.tuter@example.com`, leave_type `100`, start `2026-12-22`, end `2026-12-24`,
      days `3`, case_number `TEST-A-0001`, approved_by `test`.
- [ ] Expected: status **201**, an `HRIS000…` number. On B, the record exists, **created by hris.integration**.
- [ ] Test again with the same case number → **200** (duplicate). Delete the TEST record on B.
- [ ] **Check 4, error handling:** change the REST step's resource path to `/leave-wrong` → Test.
      - Step 3 ran and status_code = `404` → ✅ nothing to change.
      - The action stopped at step 2 → open step 2's **error handling** setting (*If this step fails* / Error Evaluation,
        depends on release) → set it to continue → Test again. Tell me what your release calls it, and I'll put it in the script.
- [ ] Put the correct resource path back → **Publish**.
- [ ] If you get **401**: wrong password in the credential, or "Web service access only" user has no password set.
      **403**: the ACL in B5 doesn't include the role, or the user is missing the role.

### A5. Flow change (8 min)
- [ ] Open the Ep 2 flow (not the backup). In the **approved** branch, remove the old close-the-case step.
- [ ] **Get Catalog Variables**: Submitted request = Trigger → HR Case record · Template catalog item = **Leave request** ·
      move `leave_category`, `start_date`, `end_date`, `leave_duration` to Selected. **This is check 2:** if they're in the
      list, it works.
- [ ] **Create HRIS Leave**: employee_email = Subject person → Email · approved_by = Subject person → Manager → Email ·
      case_number = HR Case → Number · leave_type = `leave_category` · start/end = the date variables ·
      days_taken = `leave_duration`.
- [ ] **If** status_code is `201` **or** `200` → Update HR Case: work notes `Recorded in HRIS: ` + hris_number ·
      additional comments "Your leave is approved and recorded" · State **Closed Complete**.
- [ ] **Else** → Update HR Case: work notes `HRIS update failed (` + status_code + `): ` + error_message ·
      Assignment group **HR Total Rewards** · State **Work in Progress**.
- [ ] Save → Activate.

### A6. End-to-end (5 min)
- [ ] Impersonate the test employee → submit a leave (whole-day duration).
- [ ] Impersonate the manager → approve.
- [ ] Case: work note "Recorded in HRIS: HRIS000…", state Closed Complete. B: the record, created by `hris.integration`.
- [ ] Flow execution shows all steps green.
- [ ] Then reset for recording: delete the test records on B, and on B delete the role, user, ACL and the API (you rebuild
      them on camera). Leave A's alias/credential if you won't re-record that part.

---

## Small fix worth doing (not on camera)
The variable label **"Remianing Leave Balance"** is misspelt. Fix the **Question** text to "Remaining Leave Balance".
Don't rename the variable *name* (`remianing_leave_balaance`): Ep 1.2 client scripts use it.

## Official docs (check your release)
- [Create a scripted REST API](https://www.servicenow.com/docs/r/xanadu/api-reference/rest-api-explorer/t_CreateAScriptedRESTService.html)
- [Create a scripted REST API resource](https://docs.servicenow.com/bundle/orlando-application-development/page/integrate/custom-web-services/task/t_CreateAScriptedRESTAPIResource.html) (older release, same steps)
- [Credentials, connections and aliases](https://docs.servicenow.com/bundle/sandiego-servicenow-platform/page/product/credentials/concept/credentials-connections-alias.html)
- [REST step (Action Designer)](https://docs.servicenow.com/bundle/orlando-servicenow-platform/page/administer/flow-designer/reference/rest-request-action-designer-2.html)
- [ServiceNow Developer: REST integrations course](https://developer.servicenow.com/print_page.do?release=zurich&category=courses&identifier=app_store_learnv2_rest_zurich_rest_integrations&module=course) (hands-on, current release)
