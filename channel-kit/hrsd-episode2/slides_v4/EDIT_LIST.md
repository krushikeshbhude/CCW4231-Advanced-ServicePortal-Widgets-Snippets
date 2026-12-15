# Ep 2 – slide swap + 2 audio cuts (v1 cut → v2)

Why: in the recorded flow the case closes on approval and HR records the HRIS row afterwards.
The v3 slides promised an auto-assign-to-Leave-Management step that was never built. These v4 slides match what the video shows.
Deck: `../HRSD_Episode2_Hybrid_v4.pptx`. PNGs here are 3840×2160 to match the recording.

## 1. Replace slide images (times = v1 cut, found by frame matching)

| Replace with | From – to (v1 timeline) | What changed |
|---|---|---|
| slide1.png | 0:00.0 – 0:35.5 | Subtitle "Approve, route, close, record" |
| slide2.png | 0:35.5 – 1:03.3 | Ep 2 line: "Approve or reject, no-manager route, manual HRIS update." |
| slide3.png | 1:03.3 – 1:34.3 | Step 4 "Case closes on approval (no manager → HR team)", step 5 "Team records the leave in Workday / SAP", amber note |
| (slide 4 unchanged) | 1:34.3 – 2:15.8 | – |
| slide5.png | 2:15.8 – 4:03.3 | Instance A bullet "No manager → case routed to the HR team" |
| slide6.png | 4:03.3 – 4:38.5, 10:43.3 – 10:50.0, 21:24.0 – 21:36.5 | Build Order: 2 builds + 3 demos; item 4 = DEMO "No manager → HR team" (HR Total Rewards group); item 5 = HR records after close; "Custom table" |
| slide7.png | 4:38.5 – 4:58.8, 9:42.5 – 9:51.3 | Footer: global table, so `u_` column prefix |

## 2. Cut two spoken lines that contradict the new slides (do this AFTER the swaps; times are v1)

| Cut | Words removed | Result |
|---|---|---|
| 1:14.3 – 1:20.1 | "…and then case will get assigned to the Leave Management Team, which will be a platform auto-population" | "…based on the request. And then team updates in the Workday or SAP…" |
| 4:19.8 – 4:25.5 | "and next we build the auto-assignments to the Leave Management Team." | "Then we do the demo for the manager side. And finally, the HR team records the leave…" |

Both cuts sit on a static slide, so cut audio + video together; add a 2–3 frame audio crossfade.
Every later timestamp moves 11.6 s earlier after both cuts.
