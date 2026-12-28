# ServiceNow Simplified: Interview video #1
## 15 ServiceNow Client Script & UI Policy Interview Questions (2027)
### Recording script: everything in one file

**Publish:** Sat Jan 30, 2027 · **Target length:** 25–32 min · **Format:** face-cam intro + PDI screen for every answer · **Voice:** yours
**Instance:** your PDI, global scope, the **Incident** form (out of the box, so viewers can copy it on their own PDI)

**How to read this file**
- **Bold [brackets]** = what's on screen / what you do. *Italics* = notes to you, don't read them out.
- Each question has the same 4 beats: **question card → short answer → show it → interview tip.** Keep each one 1½–2½ minutes.
- ⚠️ = check it on your instance off camera first. If your instance shows something different, say what's on your screen.
- ✂️ = a good Short. I cut these after the edit.

**Sources used for the facts (ServiceNow docs + Community):** [Client scripts](https://www.servicenow.com/docs/r/zurich/api-reference/scripts/client-scripts.html) ·
[Supported client script types and APIs (Service Portal)](https://www.servicenow.com/docs/r/zurich/platform-user-interface/service-portal/client-script-reference.html) ·
[Isolate script in London (Developer blog)](https://www.servicenow.com/community/developer-blog/isolate-script-in-london/ba-p/2275821) ·
[getXMLWait not available in scoped apps (Community)](https://www.servicenow.com/community/developer-forum/access-to-getxmlwait-is-not-available-in-scoped-applications/td-p/1412792)

---

## PART 1: PREP OFF CAMERA (30–40 min, the day before)

### PDI
- [ ] PDI awake, logged in as admin, **global** scope
- [ ] New update set **"Interview 01 demo"**, set as current. Everything you build goes in it; deactivate it all after recording.
- [ ] Incident form: **Short description**, **Category**, **Caller**, **Assignment group**, **Description** visible (out of the box they are)
- [ ] Browser zoom 125%, record a 1920×1080 window, DevTools docked at the bottom (F12) and closed until Q14
- [ ] Turn off column-name pills unless you want them

### Build these before recording, all **inactive** (you switch each on during its question)
Names start with `IQ` so they're easy to find and delete.

| Name | Type | Used in |
|---|---|---|
| `IQ01 onLoad make Description mandatory` | Client script, onLoad | Q1 |
| `IQ01 UI policy Description optional` | UI policy, On load ✔, no condition, action Description Mandatory = false | Q1 |
| `IQ03 onChange Category` | Client script, onChange on Category | Q3 |
| `IQ04 onSubmit block short description TEST` | Client script, onSubmit | Q4 |
| `IQ05 onLoad g_user demo` | Client script, onLoad | Q5 |
| `IQ09 UI policy Category = Network` | UI policy, condition Category is Network, action Assignment group Mandatory = true | Q9, Q10 |

Scripts for each are in the question below; paste them in now and test once each, then set Active = false.

### Check before recording (⚠️)
- [ ] **Q1:** switch on both IQ01 records, load a new incident. Is Description mandatory or not? Write down what you see.
      The common answer is "UI policy wins". If your form shows the client script winning, say that on camera; it still makes the point.
- [ ] **Q13:** open a new client script. Is **Isolate script** on the form, and ticked by default? (If not on the form: Configure → Form Layout.)
- [ ] **Q12:** open any catalog client script. Does **UI Type** show Desktop / Mobile / Service Portal / All on your release?
- [ ] **Q2:** list view of Incident, double-click a cell. Does inline editing work (needed for onCellEdit)?

---

## PART 2: THE SCRIPT

### [0:00] Cold open
**[Face-cam]**

Client scripts and UI policies come up in almost every ServiceNow developer interview. And most people know the definitions.
What gets you the job is knowing what actually happens on the form. So today, fifteen questions, and every answer I give, I'll show you on a real instance.

**[Screen: quick flash of 3 moments: Q1 the mandatory star appearing and disappearing, Q4 the red error on submit, Q14 the console]**

By the end you'll answer these the way a senior developer does.

### [0:25] Intro
**[Face-cam]**

I'm KB, welcome to ServiceNow Simplified. I've been building on ServiceNow on real projects for years, and these are the questions I'd ask
if I was interviewing you. Chapters are below, so jump to any question. And the last one is the one most people get wrong.

---

### Q1. [0:50] Client script or UI policy: which runs first, and who wins on the same field? ✂️
**[Card: "Q1 · Client script or UI policy: which runs first?"]**

**Answer:** On load, client scripts run first and UI policies run after. So if both set the same field, the UI policy usually has the last word.

**[Screen: show IQ01 client script: `g_form.setMandatory('description', true);`. Show IQ01 UI policy: Description Mandatory = false, On load ticked. Activate both. Load a new incident.]**

```javascript
function onLoad() {
    g_form.setMandatory('description', true);
}
```

Look at Description. *(Say what you see: "no star, the UI policy won" / or what your instance shows.)*

**Interview tip:** don't stop at the order. Add the rule: *never set the same field from both*. Use a UI policy for show, hide, mandatory and read-only;
use a client script only for logic a UI policy can't do. That sentence is what makes you sound senior.

**[Deactivate both IQ01 records]**

---

### Q2. [2:40] What are the four client script types?
**[Card: "Q2 · The 4 client script types"]**

**Answer:** onLoad, onChange, onSubmit and onCellEdit.
- **onLoad:** when the form opens. Set defaults, show messages.
- **onChange:** when one field changes. React to the user.
- **onSubmit:** when the user saves or submits. Last check before it goes to the server.
- **onCellEdit:** when someone edits a cell in a **list**, not the form. Easy to forget, and interviewers know it.

**[Screen: Client script → New → open the Type dropdown, show the 4. Then Incident list → double-click a cell to show list editing.]**

onCellEdit gets the old values and the new value, and a callback. You call `callback(true)` to let the edit through, or `callback(false)` to stop it.

```javascript
function onCellEdit(sysIDs, table, oldValues, newValue, callback) {
    callback(true);   // false = cancel the edit
}
```

**Interview tip:** mention that onCellEdit exists *because* list edits skip the form, so form scripts and UI policies don't run there.

---

### Q3. [4:30] Why does every onChange script start with `if (isLoading) return;`? ✂️
**[Card: "Q3 · Why `if (isLoading) return;`?"]**

**Answer:** because onChange also fires while the form is loading, when the field gets its saved value. Without that line, your logic runs on every form load, not just when the user changes something.

**[Screen: IQ03 onChange on Category. First without the guard: open an existing incident → the message shows on load. Add the guard → reload → no message. Change Category → message.]**

```javascript
function onChange(control, oldValue, newValue, isLoading, isTemplate) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.addInfoMessage('Category changed to ' + newValue);
}
```

This is the default template, by the way. People delete that line, and then wonder why their script runs when nobody touched anything.

**Interview tip:** say *both* parts: `isLoading` stops it on load, `newValue === ''` stops it when the field is cleared.

---

### Q4. [6:10] How do you stop a form from submitting?
**[Card: "Q4 · Stop a form from submitting"]**

**Answer:** in an onSubmit client script, return false. Show the user why, or they'll just think the button is broken.

**[Screen: IQ04, activate. New incident, Short description "TEST" → Submit → error, not saved.]**

```javascript
function onSubmit() {
    if (g_form.getValue('short_description') == 'TEST') {
        g_form.showFieldMsg('short_description', 'Please write a real short description.', 'error');
        return false;
    }
}
```

The follow-up question is always: *can you call the server here and wait for the answer?* With asynchronous GlideAjax, no: the answer
comes back after the form has already gone. That's question seven.

**Interview tip:** add that this is a **usability** check, not security. Anyone can save the record another way, by import or an API.
If the rule must always hold, it needs a server-side check too (a data policy or business rule).

**[Deactivate IQ04]**

---

### Q5. [8:00] g_form vs g_user: what does each give you?
**[Card: "Q5 · g_form vs g_user"]**

**Answer:** `g_form` is the form: read and set values, mandatory, read-only, visible, messages. `g_user` is the person logged in: name, user ID, and roles.

**[Screen: IQ05 onLoad, activate, load a new incident.]**

```javascript
function onLoad() {
    g_form.addInfoMessage('Hi ' + g_user.firstName + ', itil role: ' + g_user.hasRole('itil'));
}
```

Careful with `hasRole`. As admin it says true, because admin passes every role check. If you need the user to really have that role, use `hasRoleExactly`.

**[Impersonate a user without itil → reload → false. End impersonation.]**

**Interview tip:** say that `g_user` is for **convenience on the form**, not for security. Hiding a field for non-HR users on the client doesn't protect the data: ACLs do.

**[Deactivate IQ05]**

---

### Q6. [9:50] Server data on a form: g_scratchpad or GlideAjax? ✂️
**[Card: "Q6 · g_scratchpad or GlideAjax?"]**

**Answer:** if you need it **when the form loads**, a display business rule puts it in `g_scratchpad` before the form is sent. No extra call.
If you need it **after the user changes a field**, that's GlideAjax: the client calls a client-callable Script Include and gets the answer back.

**[Screen: show the display business rule pattern (no need to build): `g_scratchpad.vip = current.caller_id.vip;` and the onLoad reading `g_scratchpad.vip`.
Then show your Ep 1.2 GlideAjax client script + Script Include.]**

```javascript
// Display business rule (server)
g_scratchpad.callerIsVip = current.caller_id.vip.toString();

// onLoad client script
function onLoad() {
    if (g_scratchpad.callerIsVip == 'true') {
        g_form.addInfoMessage('VIP caller');
    }
}
```

I build the GlideAjax version step by step in my HRSD Leave Request Episode 1.2. It's in the description.

**Interview tip:** the wrong answer they're listening for is "GlideRecord in a client script". That's question eight.

---

### Q7. [11:40] Synchronous vs asynchronous GlideAjax: why is sync a problem?
**[Card: "Q7 · getXML vs getXMLWait"]**

**Answer:** asynchronous, `getXML` or `getXMLAnswer` with a callback, sends the request and lets the user keep working; the callback runs when the answer arrives.
Synchronous, `getXMLWait`, freezes the browser until the server answers.

Two reasons to avoid sync. One: a slow server means a frozen form. Two: `getXMLWait` **isn't available in scoped applications or in Service Portal**.
So code that relies on it breaks the day you move it to a scoped app or the portal.

**[Screen: a slide or the Ep 1.2 code, highlight `getXMLAnswer(function(answer) { … })`.]**

```javascript
// onChange on Requested For (your Ep 1.2 script)
var ga = new GlideAjax('LeaveRequestHelper');
ga.addParam('sysparm_name', 'getEmployeeType');
ga.addParam('sysparm_user_id', newValue);
ga.getXMLAnswer(function (answer) {
    g_form.setValue('employee_type', answer);
});
```

And the onSubmit problem from question four? The usual answer is: do the server check earlier, in onChange, and keep the result for onSubmit.
Or do the check on the server, in a business rule, where waiting is fine.

**Interview tip:** saying "getXMLWait isn't available in scoped apps or Service Portal" in one sentence shows real experience.

---

### Q8. [13:30] Why not use GlideRecord in a client script?
**[Card: "Q8 · GlideRecord in a client script?"]**

**Answer:** it exists on the client, but it's not recommended. It pulls whole records over to the browser when you need one value, it can mean
several database calls from every user's browser, and it **isn't supported in Service Portal or scoped applications**. Use GlideAjax with a Script Include,
or `g_form.getReference` with a callback for a simple reference lookup.

**[Screen: a slide with ❌ client GlideRecord vs ✅ GlideAjax. No need to build the bad version.]**

**Interview tip:** name the alternative straight away. "GlideAjax, or getReference with a callback for one reference field." That's the answer they want.

---

### Q9. [14:50] UI policy: "Reverse if false" and "On load"? ✂️
**[Card: "Q9 · Reverse if false / On load"]**

**Answer:**
- **Reverse if false:** when the condition stops being true, undo the actions. Without it, a field you made mandatory *stays* mandatory after the user changes their mind.
- **On load:** also apply the policy when the form opens, not only when a field changes. Untick it and the policy only reacts to changes.

**[Screen: IQ09 UI policy (Category is Network → Assignment group mandatory). Activate. New incident → Category Network → star appears → Category Software → star goes (Reverse if false ticked).
Untick Reverse if false → repeat → the star stays. Tick it back.]**

**Interview tip:** the follow-up is "why would you ever untick Reverse if false?". Answer: when the action should stick once triggered. It's rare; say so.

---

### Q10. [16:30] UI policy actions or "Run scripts"?
**[Card: "Q10 · UI policy actions vs Run scripts"]**

**Answer:** actions cover mandatory, visible and read-only without code. If you need more, tick **Run scripts** on the policy and you get
*Execute if true* and *Execute if false*. That's still a UI policy, so it follows the same condition and the same Reverse if false.

**[Screen: open IQ09 → Script tab → tick Run scripts → show the two script fields. Paste in Execute if true:]**

```javascript
function onCondition() {
    g_form.showFieldMsg('assignment_group', 'Network incidents go to the network team.', 'info');
}
```

**Interview tip:** say *when* you'd use it: a small extra action that belongs to the same condition. If the logic grows, it's a client script.

---

### Q11. [18:00] UI policy vs Data policy? ✂️
**[Card: "Q11 · UI policy vs Data policy"]**

**Answer:** a **UI policy** runs in the browser, on forms. A **Data policy** is enforced on the **server**, so it also applies to imports, web services and anything else that writes the record.
And a data policy can also act as a UI policy on the form, with the **Use as UI policy on client** option.

**[Screen: System Policy → Rules → Data Policies → New. Show the Apply to import sets / Apply to SOAP / Use as UI Policy on client options. Don't save.]**

⚠️ *Check the option names on your release before recording.*

**Interview tip:** this is the one that shows you think about data, not just screens: "If the rule must always hold, it's a data policy. A UI policy alone can be bypassed."

---

### Q12. [19:30] Catalog client scripts: why doesn't my script run in the portal?
**[Card: "Q12 · Catalog client script not running in the portal?"]**

**Answer:** check **UI Type**. Only **All** or **Mobile / Service Portal** run in Service Portal. **Desktop** runs only in the classic UI.
And even with the right UI Type, the script must use APIs the portal supports. Things like `getXMLWait`, client GlideRecord or DOM access will still fail there.

**[Screen: open your Leave Request catalog client script → show UI Type. Then the docs page "Supported client script types and APIs".]**

**Interview tip:** two-part answer: "UI Type, then supported APIs." Most people only know the first.

---

### Q13. [21:00] What does "Isolate script" do, and why avoid DOM manipulation?
**[Card: "Q13 · Isolate script & DOM"]**

**Answer:** new client scripts run **isolated**, in strict mode: no direct access to the DOM, `window`, jQuery or Prototype.
That's on purpose. DOM code depends on how ServiceNow draws the page, and that changes between releases and between UIs. It breaks on upgrade,
and it doesn't work in workspaces or the portal. Use the `g_form` API instead.

**[Screen: new client script form → show Isolate script ticked. ⚠️ add it to the form if it isn't there.]**

Older scripts, from before the London release, were set to not isolated, so you'll still see DOM code in old instances. That doesn't make it right.

**Interview tip:** "If there's a g_form method for it, use that. If there isn't, ask if you really need it." That's the senior answer.

---

### Q14. [22:30] How do you debug a client script? ✂️
**[Card: "Q14 · Debug a client script"]**

**Answer:** three tools.
1. **The browser console.** F12. A broken client script often just stops silently on the form, but the console shows the error and the line.
2. **`console.log` or `jslog`** in your script to see values at each step.
3. **Field watcher** in the classic UI, to see what changes a field and when.

**[Screen: break IQ03 on purpose (typo `g_form.addInfoMesage`) → change Category → nothing happens → F12 → the TypeError with the name → fix it.]**

In my Episode 1.2 a single typo broke the whole form, and the console showed the exact name in one second.

**Interview tip:** say "first thing I do is open the console". It's a small sentence that tells them you've actually debugged real forms.

**[Fix the typo, deactivate IQ03]**

---

### Q15. [24:10] When do you use a UI policy, a client script, or neither? ✂️
**[Card: "Q15 · UI policy, client script, or neither?"]**

**Answer:** this is the one most people get wrong, because they reach for code first.
1. **Can configuration do it?** Mandatory on the dictionary, a default value, a reference qualifier, a UI policy action. Then no script at all.
2. **Show, hide, mandatory, read-only on a condition?** UI policy.
3. **Logic, calculations, server data?** Client script, with GlideAjax if it needs the server.
4. **Must it always be true, even outside the form?** That's a data policy or a business rule, on the server.

**[Screen: a slide with the 4 steps as a ladder.]**

Fewer client scripts means faster forms and easier upgrades. In my best practices video I go through thirty rules like this one.

**Interview tip:** start with "first I check if configuration can do it". Interviewers hear "I'd write a client script" all day.

---

### [25:40] Recap + next
**[Face-cam]**

That's fifteen. If you only remember three: UI policies for show-hide-mandatory, never GlideRecord on the client, and the console first when something breaks.

If you want to see all of this used in a real app, my HR Leave Request series builds it end to end, and the client scripts are in Episode 1.2.
And tell me in the comments: which question would you add? I'll answer the best ones in the next interview video.

*(Hold on the face-cam or end card for 20 s: I replace that with the end screen.)*

---

## PART 3: PRODUCTION NOTES
- **After recording:** deactivate or delete all `IQ` records, close the update set (don't move it anywhere).
- **Chapters:** one per question; I set them from the real cut.
- **Thumbnail:** "15 INTERVIEW QUESTIONS" + "Client Scripts & UI Policies" + your face (new style).
- **Title:** *15 ServiceNow Client Script & UI Policy Interview Questions (2027)* · Description lists all 15 questions as chapters.
- **Playlist:** "ServiceNow Interview Questions" (new). End screen → Ep 1.2 + Best Practices.
- **Shorts (✂️):** Q1, Q3, Q6, Q9, Q11, Q14, Q15, 2 a week from Feb 2, Related video = this video.
- **Pinned comment:** "Which question would you add for the next interview video? 👇"
- **If something fails while recording:** keep it if it's interesting (a real error is good content) and explain what it tells you.
