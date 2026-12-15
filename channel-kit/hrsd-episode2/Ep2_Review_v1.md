# HRSD Episode 2 – Review of first cut (v1)

Source: KB's render, 44:00, 3840×2160 60 fps HEVC, 881 MB.
Method: full transcript (Whisper), a frame every 10 s + OCR, EBU R128 loudness, silence detection.
Timestamps below are in the **current** cut.

## Verdict
The build is real and useful: a working flow, a real bug found and fixed on camera, and approve, reject and no-manager paths all demoed.
Three things hold it back: (1) the approved path does not match what the slides promise, (2) the screen text is too small to read on a phone,
(3) the audio is quiet and uneven, with ~5 min of dead air. All three are fixable without re-recording the whole episode.

## Must fix

> **Update (KB chose "edit slides"):** items 1, 2 and 11 are handled by deck v4 + `slides_v4/EDIT_LIST.md` (slide swaps + two 6 s audio cuts).

| # | Where | Issue | Fix |
|---|---|---|---|
| 1 | 19:04–19:53 (flow), 38:05–41:45 (HRIS entry) | **On approval the flow sets the case straight to Closed Complete.** The slides (Full Flow step 4–5, Build Order item 4 "Auto-assign to Leave Mgmt group") say: approve → assign to the leave team → team records in HRIS → close. In the video the case is already closed before HR touches the HRIS. Step 4 is never built. A sharp viewer will see the slide and the demo disagree. | **Best:** short pick-up recording (~3–4 min): approved branch = *Update Record: Assignment group = leave team, State = Work in Progress, work note "Approved by manager – record in HRIS"*. Then HR enters the HRIS row, puts the HRIS ref in close notes, and closes. **Cheaper:** edit the Full Flow + Build Order slides to say "Ep 2 closes on approval; HR records afterwards (fixed properly in Ep 3)" and record one line saying so. |
| 2 | 15:32–15:50 | Slides say **Leave Management Team**; the demo uses **HR Total Rewards** ("we don't have this group"). | One spoken line or a text overlay: "I'm using HR Total Rewards as our leave team here." Or create the group before the pick-up. |
| 3 | Whole demo section | **Text is unreadable on phones.** Full 4K desktop at 100% zoom. On a 1080p YouTube stream the field labels are ~6 px. | In the edit: zoom/crop into the active area (I can do this from a list of timestamps). For Ep 3: browser zoom 150% and record a 1920×1080 window, not the full 4K screen. |
| 4 | Whole file | **Audio:** −20.0 LUFS integrated (target −14 to −16). Minutes 15–41 sit ~6 dB quieter than the slide sections (−24 vs −18). True peak +0.3 dBFS (clipping). | I can fix it: section leveling + light compression + loudnorm to −14 LUFS / −1.5 dBTP. |

## Should fix

| # | Where | Issue | Fix |
|---|---|---|---|
| 5 | 00:00–00:25 | Hook is spoken over a static title slide for 25 s. | Put 3–4 s clips of the result under the hook lines: submit (22:46), manager approves (29:40), case closed (30:06), HRIS row (41:30). I can cut this. |
| 6 | 02:16–04:03 | Demo-setup slide is explained twice (02:16–03:00 and 03:01–04:03). | Cut 03:01–04:02 (~1 min). |
| 7 | 44 gaps > 4 s = **282 s** of silence | Typing/loading pauses, e.g. 16:16 (9 s), 18:29 (16 s), 20:59 (13 s), 23:53 (11 s), 31:44 (10 s). | Speed up silent typing 4× (smoother than jump cuts). I have the full list in `silences.txt`. |
| 8 | 29:16, 36:20, 38:10 | Short description still reads **"Leave request case for System Administrator"** after the Opened-for fix. You said "we will correct this" but it is not corrected on camera. | Fix the template/script, or one line: "short description still uses the opener; we fix that in Ep 5." |
| 9 | 05:00–11:20 | Both instances look identical (same "Build anywhere" home). Instance B has "Mock HRIS System" in the header, which helps, but the badge overlays were not used. | Add `overlays/overlay_instance_A_hrsd.png` / `_B_mock_hris.png` at each switch (≈05:00, 10:50, 38:15, 40:50). I can do it. |
| 10 | 06:00 | Red system message on screen (business rule "Flush aiuxnav" ACL message) and "please ignore this error". | Cut 3 s or blur. Harmless, but looks like a failure. |
| 11 | 04:41 slide vs 06:30 | Slide says "Scoped table on Instance B"; the table is **u_hris_leave_management in Global scope**. | Change the slide word "Scoped" to "Custom". **Ep 3 note:** the REST API must use `u_` field names (u_employee_id, u_leave_type …). |

## Nice to have
- 23:31–25:30 and 32:30–34:20 (the record-producer mapping fix and the employee-type script) are genuinely useful debugging. Keep them, but tighten the waiting and label them as a chapter ("Fix: Requested For mapping").
- 30:50–31:40, the "Awaiting Acceptance → Skip automatic user acceptance state" fix, is a great real-world tip. Consider a Short from it.
- Your PDI URL (dev217070…) is visible in the address bar in ~20 frames. Low risk (no client data), but use a strong admin password, or blur the address bar.
- Test users (Abel Tuter, Adela Cervantsz, Aileen Mottern, Abraham Lincoln) are ServiceNow demo data, so fine to show.

## Brand scan
OCR on 264 frames + transcript: **no client or employer names.** Names visible: your own (title and end slides) and ServiceNow demo users. "Based on an actual client project" is spoken (no name), which is fine.

## Background music (after the fixes)
Music bed on the intro, slide sections and chapter transitions; off or −30 dB under the demo sections; sidechain ducking under voice.
Source: a YouTube Audio Library track (send me the file) or a generated bed.

## Draft chapters (current timestamps, will shift after edits)
00:00 What we're building · 00:25 Intro & where we are · 01:01 The full flow · 01:34 Two systems, two jobs · 02:16 Demo setup: two instances ·
04:03 Build order · 04:41 Build 1: mock HRIS table · 10:45 Build 2: manager approval flow · 13:43 No-manager guard · 17:02 Ask for Approval + outcomes ·
21:26 Demo: submit leave · 23:31 Fix: Requested For mapping · 27:14 Reading flow executions · 28:12 Manager approves · 30:50 Fix: skip Awaiting Acceptance ·
32:01 Demo: no manager · 36:00 Demo: manager rejects · 38:05 HR records leave in mock HRIS · 41:47 What's next · 43:04 Episode 3 preview
