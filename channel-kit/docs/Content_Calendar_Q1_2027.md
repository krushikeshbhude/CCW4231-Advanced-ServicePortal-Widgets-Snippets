# Content calendar: Jan – Mar 2027

**Goal:** watch hours. Fan-funding tier = 500 subscribers + 3,000 watch hours (365 days); ads from Feb 1, 2027 =
1,000 subscribers + 8,000 watch hours. **Start (Studio → Earn, Dec 23, 2026): 136 subscribers · 351 watch hours · 757 qualified Shorts views.**
Watch hours come from long videos; Shorts bring subscribers and send viewers to the long video (Related video).

**What the numbers say (Studio, Dec 28):** the 12 long videos have about **7,100 views**, almost all within the last 365 days,
for 351 watch hours: **≈ 3 minutes watched per view** on videos of 9–40 minutes. Retention matters as much as views:
the same views at 8 minutes each would already be ~950 hours. Every video below gets a stronger first 30 seconds and chapters,
and in week 1 we check where viewers drop off (Studio → Analytics → each video → Audience retention).

**Rhythm**
- **Long video every other Saturday, 7:00 PM IST** (6 in total). Each one gets chapters, SRT, an end screen to the next video, a playlist and a pinned comment.
- **2 Shorts a week, Tue + Thu 7:00 PM IST**, cut from the latest long video; Related video = that long video.
- **Your time per long video:** dry run + record about one weekend day; I do the edit, SRT, thumbnail, upload sheet and Shorts (2–3 days after you send the recording).
- If a week slips, move the long video by a week; never skip the end screen and playlist steps.

---

## January

| Week | Long video (Sat) | Shorts (Tue / Thu) | Your to-do |
|---|---|---|---|
| Dec 28 – Jan 3 | – | already scheduled (to Jan 3) | **Refresh old videos** (below), ~2 h |
| Jan 4 – 10 | – | Tue Jan 5: Ep 2 recap Short (reuse an Ep 2 clip not yet used, or skip) | **Ep 3.1 dry run** (`hrsd-episode3/HRSD_Episode3_1_Build_Guide.md`), then **record Ep 3.1** + slide VO |
| Jan 11 – 17 | **Sat Jan 16: Ep 3.1, REST integration with Basic Auth** | Tue 12 / Thu 14: none (Ep 3.1 not live yet) | Send recording by Jan 11 |
| Jan 18 – 24 | – | Tue 19: *Never put a password in a script (Connection & Credential alias)* · Thu 21: *"Web service access only": the checkbox every integration user needs* | **Record Interview video #1** (I send the script by Jan 10) |
| Jan 25 – 31 | **Sat Jan 30: Interview video #1** | Tue 26: *201 vs 200: create once, even when called twice* · Thu 28: *Why dates go as yyyy-MM-dd between systems* | Check Studio → Earn, send me the numbers |

## February

| Week | Long video (Sat) | Shorts (Tue / Thu) | Your to-do |
|---|---|---|---|
| Feb 1 – 7 | – | Tue 2 / Thu 4: 2 questions from Interview #1 | **Ep 3.2 dry run + record** (errors, safe retry, OAuth 2.0) |
| Feb 8 – 14 | **Sat Feb 13: Ep 3.2, errors, retries and OAuth 2.0** | Tue 9 / Thu 11: 2 more questions from Interview #1 | – |
| Feb 15 – 21 | – | Tue 16: *401 vs 403: which one is your problem?* · Thu 18: *Basic Auth vs OAuth 2.0 in 40 seconds* | **Record Interview video #2 (HRSD)** |
| Feb 22 – 28 | **Sat Feb 27: Interview video #2, HRSD** | Tue 23: *Retry without creating duplicates* · Thu 25: 1 question from Interview #2 | Check Earn, send numbers |

## March

| Week | Long video (Sat) | Shorts (Tue / Thu) | Your to-do |
|---|---|---|---|
| Mar 1 – 7 | – | Tue 2 / Thu 4: 2 questions from Interview #2 | **Ep 4 dry run + record** (notifications & SLAs) |
| Mar 8 – 14 | **Sat Mar 13: Ep 4, notifications and SLAs** | Tue 9 / Thu 11: 2 more from Interview #2 | – |
| Mar 15 – 21 | – | Tue 16 / Thu 18: 2 Shorts from Ep 4 (e.g. *SLA pause conditions*, *notification not sending? check this*) | **Record Ep 5** (Employee Center) |
| Mar 22 – 28 | **Sat Mar 27: Ep 5, Employee Center portal** *(fallback if Ep 5 isn't ready: Interview video #3, ITSM/admin)* | Tue 23 / Thu 25: 2 Shorts from Ep 4 | – |
| Mar 29 – 31 | – | Tue 30: 1 Short from Ep 5 | **Quarter review:** Earn numbers + top-5 average view duration |

Every Ep 3/4 Short topic gets fact-checked against the final recording before it's cut; titles above are working titles.

---

## Week 1 job: refresh the old videos (~2 h, no recording)
Highest watch-time return for the least work. Views from Studio (Dec 28).

**1. End screens that chain each series** (Studio → video → Editor → End screen; elements in the last 5–20 s):
- HRSD: Ep 1.1 (973) → **Ep 1.2** (329) → **Ep 2** (55) → Ep 3.1 when live. Ep 2 has only 55 views in 12 days; Ep 1.1's
  viewers are its best audience, so this link matters most.
- Flow Designer HRSD (1,116) → **Ep 1.1**.
- Beginners / ITSM: ServiceNow explained (189) → What is ITSM (95) → **Incident** (2,030) → Problem Management (823) →
  Service Desk workspace (583) → Free PDI (301).
- Best Practices (129) and ZZ_YY (342) → Free PDI, or "Best for viewer".

**2. Playlists** (create, then add): "HR Leave Request Series (HRSD)" in episode order · "ServiceNow ITSM for Beginners" in the
order above · "ServiceNow Interview Questions" (filled from Jan 30). Put the HRSD and ITSM playlists at the top of the channel home page.

**3. Comments:** reply to every unanswered comment, starting with **Ep 1.2 (10 comments)** and Flow Designer HRSD (5).
Comments are your warmest audience; a reply pointing to the next episode keeps them watching.

**4. Retention check:** for Incident, Flow Designer HRSD and Ep 1.1, send me a screenshot of the audience-retention graph.
I'll tell you where people leave and what to change in the next recordings.

**5.** Paste the two cleaned descriptions from `Description_Fixes_Dec2026.md`, if not done yet.

---

## Interview video #1: "25 ServiceNow Developer Interview Questions, Answered on a Real Instance"
Target 30–40 min, chapters per question, each answer shown in your PDI. Q1–6 are already fact-checked in the plan10 Shorts;
the rest I fact-check against ServiceNow docs while writing the script. Working list:

| # | Question | Status |
|---|---|---|
| 1 | Client script or UI policy: which runs first? | ✅ plan10 #1 |
| 2 | After vs async business rule | ✅ plan10 #2 |
| 3 | g_scratchpad or GlideAjax? | ✅ plan10 #3 |
| 4 | What does coalesce do in a transform map? | ✅ plan10 #4 |
| 5 | GlideRecord inside a loop: what's wrong and how to fix it | ✅ plan10 #5 |
| 6 | setWorkflow(false) and autoSysFields(false) | ✅ plan10 #6 |
| 7 | Before vs after business rule: when do you use current.update()? | to check |
| 8 | Display business rule: what is it for? | to check |
| 9 | Synchronous vs asynchronous GlideAjax | to check |
| 10 | UI action: client, server, or both? | to check |
| 11 | What is a Script Include, and client-callable vs not | to check |
| 12 | ACL evaluation order: table vs field, and what wins | to check |
| 13 | Reference qualifier: simple, dynamic, advanced | to check |
| 14 | Dictionary override: when to use one | to check |
| 15 | Update sets: what's captured and what isn't | to check |
| 16 | Scoped app vs global: why it matters | to check |
| 17 | Flow Designer vs Workflow vs business rule: when to use which | to check |
| 18 | Scheduled job vs event + script action | to check |
| 19 | gs.log vs gs.info / gs.debug in scoped apps | to check |
| 20 | GlideRecord vs GlideAggregate | to check |
| 21 | addQuery vs addEncodedQuery | to check |
| 22 | What does getRefRecord() do? | to check |
| 23 | Inbound REST: Table API vs Scripted REST API | to check |
| 24 | Outbound REST: where should credentials live? | ✅ Ep 3.1 |
| 25 | How do you debug a client script? (console, script debugger) | ✅ Ep 1.2 / ZZ_YY Shorts |

## Interview video #2: "20 ServiceNow HRSD Interview Questions"
COE and case tables · HR profile · why admin can't open HR cases · HR service vs record producer · case templates ·
Lifecycle events and activity sets · HR criteria · Employee Center vs Service Portal · contextual security · HR task vs HR case ·
skip user acceptance · sensitive data / restricted fields · … (20 in the script, each fact-checked; HRSD has almost no
interview competition on YouTube).

---

## Checkpoints (Studio → Earn, end of each month)
| | Dec 23 | Jan 31 | Feb 28 | Mar 31 |
|---|---|---|---|---|
| Subscribers | 136 | | | |
| Watch hours (365 d) | 351 | | | |
| Avg minutes watched per view (all long) | ≈ 3 | | | |

No targets yet on purpose: after Jan 31 we'll know the real monthly growth and can give a date for 3,000 hours.
If watch hours aren't rising by end of Feb, change the topic mix, not the cadence.
