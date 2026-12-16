# HRSD Ep 2 – YouTube upload sheet

| Item | Value |
|---|---|
| File | `HRSD_Ep2_final.mp4` (39:35, 1920×1080 30 fps, −14.2 LUFS) |
| Thumbnail | `thumbnail_ep2_A.jpg` |
| Playlist | ServiceNow HRSD – HR Leave Request series |
| Related video (on Ep 2 Shorts A/B/C) | this video, once it is live |

## Title (pick one)
1. **ServiceNow HRSD Manager Approval in Flow Designer | Leave Request Ep 2** (recommended)
2. Flow Designer Ask for Approval: HR Leave Request in ServiceNow HRSD (Ep 2)
3. ServiceNow HRSD Leave Approval + HR Handoff to Workday/SAP (Ep 2)

## Description
Episode 2 of the ServiceNow HRSD Leave Request series: the employee submits a leave request, the case goes to their manager for approval in Flow Designer, and the HR team records the approved leave in the HRIS (a second ServiceNow instance stands in for Workday / SAP).

What you'll learn:
• Build a manager approval with Ask for Approval in Flow Designer (approver = requester's manager)
• Guard against requesters with no manager (route the case to the HR team)
• Approve and reject paths, and reading flow executions
• Fix "Awaiting Acceptance" with the HR service option "Skip automatic user acceptance state"
• Map Requested For on a record producer
• Record the leave in a mock HRIS table by hand (Episode 3 automates it over REST)

Chapters
0:00 What we're building
0:26 Intro & where we are
1:03 The full flow
1:28 Two systems, two jobs
2:09 Demo setup: two instances
2:55 Build order
3:19 Build 1: mock HRIS table (Instance B)
9:04 Build 2: manager approval flow
12:04 No-manager guard
15:11 Ask for Approval + approve/reject
19:14 Demo: submit a leave request
21:02 Fix: Requested For mapping
24:13 Reading flow executions
25:11 Manager approves
27:37 Fix: skip Awaiting Acceptance
28:38 Demo: employee with no manager
32:13 Demo: manager rejects
34:04 HR records the leave in the mock HRIS
37:22 What's next
38:40 Episode 3 preview

Series: Ep 1.1 HR service & record producer · Ep 1.2 client scripts · Ep 2 (this) · Ep 3 HRIS integration over REST (Basic Auth → OAuth 2.0) · Ep 4 notifications & SLAs · Ep 5 Employee Center.
Built on personal developer instances; users shown are ServiceNow demo data.

#servicenow #hrsd #flowdesigner

## Tags (11)
servicenow, servicenow hrsd, flow designer, ask for approval, servicenow approval, hr service delivery, servicenow tutorial, leave request servicenow, record producer, servicenow workflow studio, servicenow developer

## Pinned comment
In your real projects, where does leave data actually live: Workday, SAP, SuccessFactors, something else? I'll read the interesting answers at the start of Episode 3.

## Before publishing
- [ ] Watch the hook (0:00–0:18) and two or three zoomed sections.
- [ ] Chapters: the first must be 0:00 (it is). Check the YouTube progress bar splits correctly.
- [ ] Upload **`HRSD_Ep2_final_v2.mp4`**, not v1. v2 is identical except the last 20.9 s, which is an end-screen layout
      (text on the left, a "Watch next" frame and a "Subscribe" circle on the right as guides).
- [ ] **Subtitles:** Studio → Subtitles → English → Add → Upload file → *With timing* → `HRSD_Ep2_final.en.srt`.
      Set the video language to English first. Skim the first minute and the chapter starts after upload.
- [ ] **End screen** (Studio → Editor → End screen), all elements from **39:15** to the end (YouTube allows up to 20 s):
  - Video element on the "Watch next" frame: **Ep 1.2** for now (or "Best for viewer"). Switch it to **Ep 3.1** when it's live.
  - Subscribe element on the circle.
  - Elements are placed by hand, so drag them onto the guides; the guides are only outlines and look fine if slightly off.
- [ ] **Cards** (max 5; each shows a small teaser at the time):
  | Time | Card | Why |
  |---|---|---|
  | 0:26 | Playlist: HR Leave Request series | "start from Episode 1" |
  | 12:04 | Ep 2 Short A (no-manager guard) | same topic, 35 s recap |
  | 21:02 | Ep 1.1 (record producer) | the Requested For fix is in the Ep 1 record producer |
  | 37:22 | Ep 1.2 | client scripts, for viewers who skipped it |
- [ ] After it's live: set it as the Related video on Ep 2 Shorts A, B and C.
