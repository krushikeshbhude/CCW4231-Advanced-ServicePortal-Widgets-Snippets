# CLAUDE.md

This repo has two parts:
- `Lab_1` … `Lab_6`: Service Portal widget code snippets (CreatorCon CCW4231 workshop).
- `channel-kit/`: everything for KB's YouTube channel **ServiceNow Simplified** (Shorts, long videos, HRSD series).
  **Read `channel-kit/README.md` before making any new Short, video, script or upload sheet.**

## Channel defaults (apply to every new Short / video unless KB says otherwise)

- **Visual style = KB's PPT style** (see `channel-kit/brand/ppt_style_reference_*.png` and `channel-kit/hrsd-episode2/HRSD_Episode2_Hybrid_v2.pptx`):
  white / light background, navy `#1E2761`, green `#4E9E5F`, amber `#F5C518` (highlight/warning), light grey `#E5E7EB`,
  font Calibri (render with Carlito, which is metric-compatible), logo `channel-kit/brand/logo.png`, two small amber+green squares top-right.
  Earlier Shorts used a dark theme. New ones should follow the PPT style.
- **AI voice from Dec 28, 2026 (KB: "use this for all next videos"):** **Kokoro TTS, voice `am_puck`** (open source, Apache 2.0),
  tool `channel-kit/tools/kokoro_tts.py` (speed 0.82, respellings, −16 LUFS). Credit line: `Voice: Kokoro TTS (open source, Apache 2.0)`.
  Interview #1 was started in Gemini "Sadaltager" (credit line in its upload sheet). Voice 9 below = older Shorts only.
- **Voice:** KB's own voice for the HRSD series (face-cam, personal). For faceless Shorts/long videos (before Dec 28, 2026): **"voice 9"** =
  Piper TTS, LibriTTS speaker **522** (CC BY 4.0). Always add `Voice: Piper TTS, LibriTTS dataset (CC BY 4.0)` to descriptions.
  Don't use the Piper "Ryan" voice: it's non-commercial only. ElevenLabs may replace voice 9 later.
- **Formats:** Shorts 1080×1920, 25–45 s, hook in first 2 s, captions burned in, logo badge + end card.
  Long videos 1920×1080, chapters, ≥ 8:00 if mid-roll ads matter. Loudness ≈ −14 to −16 LUFS.
- **Branding rule (hard):** the only name/brand shown anywhere (video, slides, file names, descriptions, scripts) is
  **ServiceNow Simplified**. Never show a client or employer name. Before delivering, scan text files, PPT text and the
  rendered slide images for client names.
- **Accuracy first:** verify ServiceNow claims (docs/community) before putting them on screen; never show unverified numbers
  or real client names (the HRSD scope was renamed to **"HRIS Leave"** for this reason). Say "illustrative" for mock UI.
- **YouTube:** links in Shorts descriptions/comments are not clickable, so use the Related video field. 3 hashtags, 8–12 tags.
  Short requests: `channel-kit/docs/Short_Request_Template.md`. Upload sheet format: see `channel-kit/docs/YouTube_Upload_Guide_ALL_13_videos.md`.

## Current series status

| Series | Status |
|---|---|
| ZZ_YY Shorts 1–6 | Done (voice 9). Related video: https://www.youtube.com/watch?v=RwLf7Vw4QGQ |
| Best Practices Shorts 1–6 + long video "30 ServiceNow Best Practices" (8:02) | Done (voice 9) |
| HRSD Ep 1.1 Short: auto-populate Manager/Location (PPT style, voice 9, 43 s) | Done (`channel-kit/tools/shorts/ep1_autopopulate.py`) |
| HRSD Ep 1.2 Shorts A (employee type via GlideAjax, 43 s) + B (leave duration/balance + console debug, 40 s) | Done (`channel-kit/tools/shorts/ep12_shorts.py`) |
| HRSD Ep 2 Shorts A (no-manager guard, 35 s), B (manager pill + rejection rule, 37 s), C (HRSD requests / HRIS records, 39 s) | Done (`channel-kit/tools/shorts/ep2_shorts.py`); Related video = Ep 2 once published |
| Ep 2 clip Shorts 1–5 (KB's own voice, cut from the Ep 2 recording: Awaiting Acceptance fix 40 s, flow executions 39 s, record producer mapping 34 s, trigger condition 41 s, impersonate approver 38 s) | Done (`channel-kit/tools/shorts/ep2_clip_shorts.py`, thumbnails `ep2_clip_thumbs.py`); upload sheet `channel-kit/docs/ep2_clip_shorts_upload.md` |
| Ep 1.1/1.2 clip Shorts A–C (KB's own voice, cut from the raw Ep 1 recordings: HR case model 45 s, auto-populate demo 36 s, console typo 40 s; each overlaps a voice-9 Short, so publish one per topic or space 2+ weeks) | Done (`channel-kit/tools/shorts/ep1_clip_shorts.py`); upload sheet `channel-kit/docs/ep1_clip_shorts_upload.md`. Voice-9 Ep 1.2 Short B re-rendered with the real typo `pareseInt` |
| Concept Shorts 1–3 (attachments & inheritance, browser folders, output became input; 71–75 s) | Done (`channel-kit/tools/shorts/concept_shorts.py`); publish order 2 → 1 → 3 |
| Shorts plan Dec 2026: 10 PDI-recorded Shorts (interview Q&A, mistake-fix, HRSD, career) + 4 clips | Scripts fact-checked in `channel-kit/docs/Shorts_Plan_Dec2026.md`; KB records #1, #7, #5 first |
| Plan Dec 2026: 10 faceless Shorts rendered (voice 9, PPT style, 31–44 s; interview Q&A, mistake-fix, HRSD, career) | Done (`channel-kit/tools/shorts/plan10_shorts.py`); upload sheet `channel-kit/docs/plan10_shorts_upload.md`; publish 1 → 7 → 5 first. 4 clips still need KB's source videos |
| Interview video #1 (15 Client Script & UI Policy questions) | **Rendered** as graphics + Kokoro am_puck (13:15, −14.9 LUFS, SRT): `channel-kit/tools/long/iq1_slides.py` + `iq1_assemble.py`, VO script `channel-kit/interview-videos/Interview01_VO_Script.md`, upload sheet `Interview01_upload.md`; publish Jan 30. Thumbnails A/B (no face) via `iq1_thumb.py` |
| Interview #1 Shorts A–F (onCellEdit, isLoading, Reverse if false, UI vs data policy, catalog script in portal, UI policy/client script/neither; Kokoro am_puck, 38–46 s) | Done (`channel-kit/tools/shorts/iq1_shorts.py`); upload sheet `channel-kit/docs/iq1_shorts_upload.md`; publish Feb 2–11 after Interview #1 |
| Explainer E1: ServiceNow AI Explained: Otto (Now Assist), AI Agents & AI Agent Studio (Jan 23) | **Script done** (16 blocks, ~1,300 words, from the official Brazil AI docs PDF dated Dec 26, 2026; Now Assist was renamed **ServiceNow Otto** in Brazil): `channel-kit/explainers/E1_AI_Explained_VO_Script.md`; **Rendered** (10:16, −14.9 LUFS, 15 chapters, SRT): `channel-kit/tools/long/e1_slides.py` + `e1_assemble.py`, thumbnail `e1_thumb.py`, upload sheet `channel-kit/explainers/E1_upload.md` |
| Explainer E2: ServiceNow Brazil Release Explained: What Changes for Developers & Admins (Feb 6) | **Script done** (17 blocks, ~1,260 words, from the official Brazil docs PDFs: release notes, platform security/admin/UI, app development; key point: Basic Auth prepared for deprecation + Basic Auth Restriction page, ties into Ep 3.2 OAuth): `channel-kit/explainers/E2_Brazil_Release_VO_Script.md`; **Rendered** (9:56, −15.0 LUFS, 16 chapters, SRT): `channel-kit/tools/long/e2_slides.py` + `e2_assemble.py`, thumbnail `e2_thumb.py`, upload sheet `channel-kit/explainers/E2_upload.md` |
| E2 Shorts A–D (basic auth deprecation, Basic Auth Restriction modes, getRefRecord scope check, Developer Sandboxes patches; Kokoro am_puck, 30–39 s) | Done (`channel-kit/tools/shorts/e2_shorts.py`); upload sheet `channel-kit/docs/e2_shorts_upload.md`; A Thu Feb 18 (replaces the planned Basic Auth Short), B–D Sundays Feb 21 – Mar 7. Full upload queue from Dec 29: `channel-kit/docs/Upload_Queue_from_Dec29.md` |
| E1 Shorts A–D (Otto rename, skill vs agent vs workflow, AI off by default, licence tiers; Kokoro am_puck, 32–38 s) | Done (`channel-kit/tools/shorts/e1_shorts.py`); upload sheet `channel-kit/docs/e1_shorts_upload.md`; Sundays Jan 24 – Feb 14. Kokoro says Otto /ˈɑːɾoʊ/ (correct) |
| Content calendar Jan–Mar 2027 v3 (watch-hours plan; 12 long videos incl. monthly docs-based Explainers (AI first, own voice, "Not demoed" label), incl. ITSM + HRSD full-course compilations, CSA video for YPP: 136 subs / 351 h on Dec 23; new bar from Feb 1, 2027 = 1,000 subs + 8,000 h) | `channel-kit/docs/Content_Calendar_Q1_2027.md`: long video every other Sat, 2 Shorts/week, Interview #1 Client Scripts & UI Policies (Jan 30), #2 HRSD (Feb 27); new thumbnail/title rules |
| **Automation (from Jan 2027)**: weekly scheduled session makes faceless docs-based content (explainers + their Shorts, docs-based Shorts) | Runbook `channel-kit/automation/WEEKLY_RUN.md`, topic queue `channel-kit/automation/QUEUE.md`, setup `channel-kit/automation/SETUP.md`, one-command tools `channel-kit/tools/pipeline/`. Never uploads; KB reviews and schedules. HRSD stays manual |
| HRSD HR Leave Request series, 5 episodes | Ep 1.1, 1.2 done. **Ep 2: DONE – final `HRSD_Ep2_final.mp4` (39:35, 1080p, −14 LUFS; finishing pass = `channel-kit/tools/long/ep2_finish/`), thumbnail A, upload sheet `channel-kit/hrsd-episode2/Ep2_upload.md`. Recorded 44 min v1 cut. Review in `channel-kit/hrsd-episode2/Ep2_Review_v1.md`; slides fixed to match the recorded flow (approval closes the case, HR records in HRIS afterwards) in deck v4 + `slides_v4/EDIT_LIST.md`. Mock HRIS table is global: `u_hris_leave_management`, `u_` fields (use these in Ep 3).** Ep 3 = REST integration A → B, Basic Auth then OAuth 2.0, recommended as 3.1 + 3.2 (prep pack v2 `channel-kit/hrsd-episode3/HRSD_Episode3_Outline.md`; 3.1 script `HRSD_Episode3_1_Recording_Script.md` + deck `HRSD_Episode3_1.pptx` (`channel-kit/tools/long/ep31_deck.py`); KB to test off-camera checks, then record), Ep 4 = notifications & SLAs, Ep 5 = portal/Employee Center |

## HRSD demo architecture
Two ServiceNow instances: **Instance A = HRSD** (forms, flow, HR Case) and **Instance B = "Mock HRIS"** (stand-in for the client's
Workday/SAP; global table `u_hris_leave_management` with `u_` fields). Ep 2 = manual entry on B, no auth yet. Ep 3 = Scripted REST API on B,
Connection & Credential alias on A with Basic Auth, then OAuth 2.0. Details: `channel-kit/README.md`.
