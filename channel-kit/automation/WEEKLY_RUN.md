# Weekly automated run (faceless, docs-based content)

This file is the instruction set for the scheduled weekly session. It makes **faceless videos only**
(explainers, explainer Shorts, interview/concept Shorts), in the channel's PPT style with Kokoro `am_puck`.
The HRSD series (KB's voice, KB's PDI) and the full-course compilations are never made here.

## 0. Setup (every run)
- Work on branch `claude/servicenow-video-script-v5gl05`: `git fetch origin claude/servicenow-video-script-v5gl05 && git checkout claude/servicenow-video-script-v5gl05`
  (create a local branch from it if needed). Push only to that branch. Never open a PR.
- Read `CLAUDE.md`, `channel-kit/README.md`, this file and `QUEUE.md`.
- Tools: `export SNS_PY=/opt/sns-venv/bin/python SNS_KOKORO=/opt/kokoro`. If `/opt/sns-venv` or `/opt/kokoro` is missing, run the
  environment's setup steps by hand (see `SETUP.md`) before anything else.
- Work files go in the session scratchpad, never in the repo (MP4/WAV/PNG are not committed).

## 1. Pick the work
Open `QUEUE.md`. Take, in this order:
1. **The monthly explainer**, if its row is `todo` and its publish date is ≤ 24 days away: script + video + thumbnail + upload sheet + 4 Shorts.
2. Otherwise **the next 2 Shorts** marked `todo` (top first).
Never take more than one explainer per run. If nothing is `todo`, add 4 new Short topics to the queue from the backlog rules below,
and make the first 2.

## 2. Research (accuracy first; this is the step that protects the channel)
- Source = **official ServiceNow documentation only**: the release PDFs at
  `https://downloads.docs.servicenow.com/pdf/enus/servicenow-<release>-<area>-enus.pdf` (e.g. `brazil`, areas `release-notes`,
  `platform-security`, `platform-administration`, `application-development`, `platform-user-interface`, `build-workflows`,
  `intelligent-experiences`, `it-service-management`, `employee-service-management`). Use the current family release.
  Save PDFs in their own scratch folder and extract with `pdftotext -layout`.
- Every claim on screen or in the voice-over must be traceable to a line in those PDFs. Keep a `Sources` section in the script.
- If a claim can't be verified, **drop it** and list it under "Not claimed" in the script. Never guess numbers, dates, licence
  entitlements or UI paths. Mark mock UI "Illustrative".
- Name the release and patch when a change is patch-specific.

## 3. Build
**Shorts** (1080×1920, 25–45 s, hook in the first 2 s, captions burned in, end card):
- Follow `channel-kit/tools/shorts/e2_shorts.py` (scene builders from `plan10_shorts.py`, Kokoro via `iq1_shorts`).
  New file per batch: `channel-kit/tools/shorts/auto_<yyyymmdd>_shorts.py`; add its output folder pattern to `.gitignore`.
- Render: `SNS_KOKORO=/opt/kokoro $SNS_PY <file> <key>`, then `bash channel-kit/tools/pipeline/norm_short.sh IN OUT` (−14 LUFS).
- If a spoken line changes, delete that Short's `build/` folder before re-rendering (the voice is cached).

**Explainer** (1920×1080, ≥ 8:00, chapters, "Not demoed: from ServiceNow docs (<release>, <month year>)" on every content slide):
- Script `channel-kit/explainers/E<n>_<Topic>_VO_Script.md` in the E2 format (`### sNN · Title`, *[graphics notes]*), ~1,250–1,350 words.
- Slides `channel-kit/tools/long/e<n>_slides.py` and assembler `e<n>_assemble.py` (copy E2's; cues = spoken words, letters only).
- One command: `bash channel-kit/tools/pipeline/build_long.sh SCRIPT SLIDES ASSEMBLE WORKDIR NAME`.
- Thumbnail `e<n>_thumb.py` (no face), like `e2_thumb.py`.

## 4. Check before delivering (all must pass, or say exactly what failed)
- `$SNS_PY channel-kit/tools/pipeline/transcribe.py <files>`: the transcript matches the script. Fix mispronounced terms with
  respellings in `kokoro_tts.py` FIXES or by rewording, and re-render.
- Length and loudness: Shorts 25–45 s at −14 LUFS; explainer ≥ 8:00 at −14 to −16 LUFS.
- Look at a contact sheet of every scene: no overlapping or cut-off text.
- **Brand scan**: only "ServiceNow Simplified" anywhere (scripts, sheets, slide text). No client or employer names.
- Captions (`.srt`): technical names spelled as code (extend `CAPFIX`).

## 5. Deliver
- Upload sheet per batch in `channel-kit/docs/` (format of `e2_shorts_upload.md`): date, file, title, description ending
  `Voice: Kokoro TTS (open source, Apache 2.0)`, 3 hashtags, 8–12 tags, pinned comment, Related video.
- Dates: Shorts go **after** their Related video is public. Use the slots in `QUEUE.md`; never double-book a date already in
  `channel-kit/docs/Upload_Queue_from_Dec29.md` or the calendar.
- Add the new items to the upload queue file and a Chrome-extension prompt for the first item (fill details, stop before Schedule).
- Update `QUEUE.md` (status `made`, files, dates) and `CLAUDE.md` status table. Commit (message ends with the session's
  attribution lines) and push to the branch.
- Send KB the files (zip per batch + long video, SRT, thumbnail, upload sheet) with a short summary: what was made, publish dates,
  anything you couldn't verify, and the 2–3 things KB should check.

## Never
- Upload, schedule, publish, comment, or change anything on YouTube or any other site.
- Ask for or store passwords or tokens.
- Make HRSD episodes, face-cam videos or anything in KB's voice.
- Skip the research or brand-scan step to finish faster. A smaller, correct batch beats a full one with a wrong claim.
