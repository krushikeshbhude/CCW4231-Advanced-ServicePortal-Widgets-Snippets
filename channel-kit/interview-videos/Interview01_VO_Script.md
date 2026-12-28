# Interview #1 · Voice-over script (graphics version)
## 15 ServiceNow Client Script & UI Policy Interview Questions (2027)

**For the voice:** generate **one audio file per block**, named exactly as the block (`s01.wav`, `s02.wav` …). WAV or MP3, any sample rate.
Same voice and settings for every file. Leave about half a second of silence at the end of each. Send them as one zip.
**Pace:** calm, a little slower than normal speech (about 130–140 words a minute). Total ≈ 1,900 spoken words ≈ 14–16 min of audio (video ≈ 16–18 min with graphics pauses).

**Pronunciation is already written into the text** (e.g. "G-form" for `g_form`, "get X-M-L wait" for `getXMLWait`).
Code appears on screen, so the voice never reads symbols. If your tool still mispronounces a word, tell me the word and I'll respell it.

**Voice tool: Google AI Studio (Gemini text-to-speech), checked Dec 28, 2026 against the live [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms):**
Google doesn't claim ownership of generated content, and AI Studio is meant for professional/business use, so a monetised channel is fine.
On the free tier Google may use what you submit (this script) to improve its products: fine here, the script is public anyway. You must be 18+.
- Pick **one voice and keep it for every block** (and for future interview videos, so the channel sounds consistent). Write its name down.
- Put the style in AI Studio's style/instruction box, not in the text: *"Calm, clear, friendly teacher. Medium pace. Pause briefly between sentences."*
  Listen to s01 first: if the instruction gets read out loud, remove it from the text box.
- AI Studio gives WAV at 24 kHz: that's fine, send it as is. Don't add music.
- **Description credit line:** `Voice: AI-generated with Google Gemini text-to-speech (Google AI Studio)`

Graphics notes for me are in *[brackets]*; they're not read out. Facts: same sources as `Interview01_ClientScripts_UIPolicies_Script.md`.

---

### s01 · Cold open
*[Hook graphic: "15 questions" counter, flashes of Q1 star, Q4 red error, Q14 console]*

Client scripts and UI policies come up in almost every ServiceNow developer interview. Most people know the definitions. What gets you the job is knowing what actually happens on the form. So today: fifteen questions, and for every answer, I'll show you exactly what the form does. By the end, you'll answer these the way a senior developer does.

### s02 · Intro
*[Logo, "ServiceNow Simplified", chapter list]*

Welcome to ServiceNow Simplified. These are the questions I'd ask if I was interviewing you for a developer role. The chapters are in the description, so you can jump to any question. And stay for the last one. It's the one most people get wrong.

### s03 · Q1 Client script or UI policy: which runs first?
*[Card Q1. Mock Incident form: client script sets Description mandatory → star; UI policy sets it optional → star disappears. Code card.]*

Question one. A client script and a UI policy both change the same field. Which one runs first, and who wins?

On load, client scripts run first, and UI policies run after them. So if a client script makes Description mandatory, and a UI policy makes it optional, the UI policy usually has the last word. The star appears, and then it's gone.

But don't stop at the order. The answer that sounds senior is this: never set the same field from both. Use a UI policy for show, hide, mandatory and read-only. Use a client script only for logic a UI policy can't do. Then the order never matters.

### s04 · Q2 The four client script types
*[Card Q2. Four tiles: onLoad, onChange, onSubmit, onCellEdit. Mock list view with a cell being edited. Code card for onCellEdit.]*

Question two. What are the four types of client script?

On load runs when the form opens. Use it for defaults and messages. On change runs when one field changes. On submit runs when the user saves or submits, as a last check before the record goes to the server. And the one people forget: on cell edit. It runs when someone edits a cell in a list, not on the form.

On cell edit gets the old values, the new value, and a callback. Call the callback with true to let the edit through, or with false to stop it.

Here's the interview tip. Say why on cell edit exists: list edits skip the form, so your form scripts and your UI policies don't run there.

### s05 · Q3 Why "if is-Loading, return"?
*[Card Q3. Timeline: form loads → field gets saved value → onChange fires. Code card with the guard highlighted. Before/after: message on load vs no message.]*

Question three. Why does almost every on change script start with: if is-Loading, return?

Because on change also fires while the form is loading, when the field receives its saved value. Without that line, your logic runs every time the form opens, not just when the user changes something. You open a record, and a message pops up that nobody asked for.

The default template actually checks two things. Is-Loading stops it during load. And new value is empty stops it when the user clears the field. People delete that line, and then wonder why their script runs when nobody touched anything.

### s06 · Q4 How do you stop a form from submitting?
*[Card Q4. Mock form: Short description "TEST", Submit → red field message, record not saved. Code card.]*

Question four. How do you stop a form from submitting?

In an on submit client script, return false. And always tell the user why, with a field message or an error message. Otherwise they just think the button is broken.

The follow-up question is always: can I call the server here, and wait for the answer? With asynchronous Glide Ajax, no. The answer comes back after the form has already gone. We'll come back to that in question seven.

And one more thing interviewers like to hear. This is a usability check, not security. Anyone can still write that record another way, through an import or an API. If the rule must always hold, it needs a server-side check as well.

### s07 · Q5 G-form versus G-user
*[Card Q5. Two columns: G-form = the form (values, mandatory, read-only, visible, messages); G-user = the person (name, user ID, roles). Code card with hasRole / hasRoleExactly.]*

Question five. What's the difference between G-form and G-user?

G-form is the form. You read and set values, and make fields mandatory, read-only or hidden, and show messages. G-user is the person who's logged in: their name, their user ID, and their roles.

Be careful with has-role. If you're an admin, has-role says true for almost any role, because admin passes role checks. If you need the user to really have that exact role, use has-role-exactly.

And the tip: G-user is for convenience on the form, not for security. Hiding a field from someone on the client does not protect the data. Access controls do.

### s08 · Q6 G-scratchpad or Glide Ajax?
*[Card Q6. Two paths: display business rule → G-scratchpad → onLoad reads it (no extra call); onChange → Glide Ajax → client-callable Script Include → answer. Code cards.]*

Question six. You need server data on a form. G-scratchpad, or Glide Ajax?

It depends on when you need it. If you need it when the form loads, use a display business rule. It runs on the server before the form is sent, and puts the values into G-scratchpad. Your on load script just reads them. No extra call to the server.

If you need data after the user changes a field, that's Glide Ajax. Your client script calls a client-callable script include, and gets the answer back in a callback. I build exactly this in my HR Leave Request series, episode one point two.

The wrong answer interviewers are listening for here is: GlideRecord in a client script. That's question eight.

### s09 · Q7 Synchronous versus asynchronous Glide Ajax
*[Card Q7. Side by side: get X-M-L answer with callback (browser free) vs get X-M-L wait (browser frozen, spinner). Badges: "Not available in scoped apps", "Not available in Service Portal". Code card from Ep 1.2.]*

Question seven. Synchronous or asynchronous Glide Ajax. Why is synchronous a problem?

The asynchronous way, get X-M-L answer, or get X-M-L with a callback, sends the request and lets the user keep working. The callback runs when the answer arrives. The synchronous way, get X-M-L wait, freezes the browser until the server answers.

There are two reasons to avoid it. First, a slow server means a frozen form. Second, get X-M-L wait is not available in scoped applications, or in Service Portal. So code that depends on it breaks the day you move it to a scoped app or to the portal.

So what about the on submit problem from question four? Do the server check earlier, in an on change script, and keep the result for on submit. Or do the check on the server, in a business rule, where waiting is fine.

### s10 · Q8 Why not GlideRecord in a client script?
*[Card Q8. Cross on "GlideRecord in a client script": whole records to the browser, extra database calls, not supported in Service Portal or scoped apps. Tick on Glide Ajax and get-reference with a callback.]*

Question eight. Why shouldn't you use GlideRecord in a client script?

It does exist on the client, but it's not recommended. It pulls whole records into the browser when you only need one value. It can mean extra database calls from every user's browser. And it isn't supported in Service Portal or in scoped applications.

Name the alternative straight away. Glide Ajax with a script include. Or, for one simple reference field, G-form get-reference, with a callback. That's the answer they want to hear.

### s11 · Q9 Reverse if false, and On load
*[Card Q9. Mock form: Category = Network → Assignment group gets a star; Category = Software → star goes (Reverse if false ticked) vs star stays (unticked). Checkbox graphics.]*

Question nine. On a UI policy, what do "Reverse if false" and "On load" do?

Reverse if false means: when the condition stops being true, undo the actions. Say the policy makes Assignment group mandatory when Category is Network. The user picks Network, and the star appears. They change to Software, and with Reverse if false ticked, the star goes away. Without it, the field stays mandatory, even though the reason is gone.

On load means the policy also applies when the form opens, not only when a field changes. Untick it, and the policy only reacts to changes.

And if they ask why you'd ever untick Reverse if false: when the action should stick once it's triggered. It's rare. Say so.

### s12 · Q10 UI policy actions or Run scripts?
*[Card Q10. UI policy form: Actions related list vs Script tab with "Run scripts" ticked → Execute if true / Execute if false. Code card.]*

Question ten. UI policy actions, or Run scripts?

Actions cover mandatory, visible and read-only, with no code at all. If you need a little more, tick Run scripts on the policy, and you get two script fields: execute if true, and execute if false. It's still a UI policy, so it follows the same condition and the same reverse-if-false behaviour.

Use it for a small extra action that belongs to the same condition, like a message next to the field. If the logic starts to grow, it belongs in a client script.

### s13 · Q11 UI policy versus data policy
*[Card Q11. Browser icon (UI policy: forms only) vs server icon (Data policy: forms, imports, web services). Option "Use as UI policy on client".]*

Question eleven. What's the difference between a UI policy and a data policy?

A UI policy runs in the browser, on forms. A data policy is enforced on the server. So it also applies to imports, to web services, and to anything else that writes the record. And a data policy can also act on the form, with the option to use it as a UI policy on the client.

This is the answer that shows you think about the data, not just the screen. If a rule must always hold, it's a data policy. A UI policy on its own can be bypassed.

### s14 · Q12 Catalog client script not running in the portal
*[Card Q12. Catalog client script form: UI Type dropdown: Desktop (classic UI only) / Mobile & Service Portal / All. Second check: supported APIs (no get X-M-L wait, no client GlideRecord, no DOM).]*

Question twelve. Your catalog client script works in the classic view, but not in the portal. Why?

First, check UI type. Only "All", or "Mobile and Service Portal", run in Service Portal. "Desktop" runs in the classic interface only.

Second, even with the right UI type, the script must only use APIs that the portal supports. Get X-M-L wait, client-side GlideRecord, or touching the page structure directly will still fail there.

So it's a two-part answer: UI type, then supported APIs. Most people only know the first part.

### s15 · Q13 Isolate script, and DOM manipulation
*[Card Q13. "Isolate script" checkbox ticked. Shield graphic: no direct access to the page structure, window, jQuery. Arrow: use G-form instead. Note: "Scripts from before the London release: not isolated".]*

Question thirteen. What does "Isolate script" do, and why should you avoid manipulating the page directly?

New client scripts run isolated, in strict mode. They have no direct access to the page structure, to the window object, or to libraries like jQuery. That's on purpose. Code that reaches into the page depends on how ServiceNow draws it, and that changes between releases and between interfaces. It breaks on upgrade, and it doesn't work in workspaces or in the portal.

Older scripts, from before the London release, were set to not isolated, so you'll still see that kind of code in older instances. That doesn't make it right.

The senior answer: if there's a G-form method for it, use that. If there isn't, ask whether you really need it.

### s16 · Q14 How do you debug a client script?
*[Card Q14. Mock form where nothing happens → browser console with "TypeError: g_form.addInfoMesage is not a function" → fixed. Three tool tiles: Console, console log / J-S log, Field watcher.]*

Question fourteen. How do you debug a client script?

Three tools. First, the browser console. Press F12. A broken client script often just stops silently on the form, but the console shows the error, and the line. Second, console log, or J-S log, inside your script, to see the values at each step. And third, the field watcher in the classic interface, to see what changes a field, and when.

Here's a real example. One typo in a method name, and nothing happens on the form at all. Open the console, and it tells you the exact name that doesn't exist. Fixed in a second. In my episode one point two, one typo broke the whole form, and the console found it straight away.

The tip: say "the first thing I do is open the console." It tells them you've debugged real forms.

### s17 · Q15 UI policy, client script, or neither?
*[Card Q15. Ladder graphic, 4 steps: 1 Configuration (dictionary mandatory, default value, reference qualifier) → 2 UI policy → 3 Client script (+ Glide Ajax) → 4 Data policy / business rule (always true).]*

Question fifteen. And this is the one most people get wrong, because they reach for code first. When do you use a UI policy, a client script, or neither?

Step one. Can configuration do it? Mandatory in the dictionary, a default value, a reference qualifier. Then you need no script at all.

Step two. Show, hide, mandatory or read-only, based on a condition? That's a UI policy.

Step three. Logic, calculations, or data from the server? That's a client script, with Glide Ajax if it needs the server.

Step four. Must it always be true, even outside the form? Then it's a data policy or a business rule, on the server.

Fewer client scripts means faster forms and easier upgrades. Start your answer with: "First, I check whether configuration can do it." Interviewers hear "I'd write a client script" all day.

### s18 · Recap + next
*[Recap card with 3 lines; end card with "HR Leave Request series" and "30 Best Practices" tiles; hold 20 s for the end screen.]*

That's fifteen questions. If you remember only three: UI policies for show, hide and mandatory. Never GlideRecord on the client. And the console first when something breaks.

If you want to see all of this used in a real application, my HR Leave Request series builds it end to end, and the client scripts are in episode one point two. And tell me in the comments: which question would you add? I'll answer the best ones in the next interview video.

---

## Notes for me (not read out)
- ≈ 1,900 spoken words → ~14–16 min audio; video ~16–18 min. Still well over 8:00 for mid-rolls.
- Mock UI labelled "Illustrative". Code cards = exact code from `Interview01_ClientScripts_UIPolicies_Script.md`.
- Description: chapters per question, sources, voice credit line for the tool KB uses.
- Shorts: s03, s05, s08, s11, s13, s16, s17.
