# Explainer E2 – YouTube upload sheet

| Item | Value |
|---|---|
| File | `E2_ServiceNow_Brazil_Release_Explained.mp4` (9:56 incl. 20 s end-screen hold, 1920×1080 30 fps, −15.0 LUFS) |
| Captions | `E2_ServiceNow_Brazil_Release_Explained.en.srt` (upload as English subtitles; code names and "Otto" fixed) |
| Thumbnail | `E2_thumbnail.jpg` (no face; `channel-kit/tools/long/e2_thumb.py`) |
| Playlist | ServiceNow Explained |
| Publish | Sat Feb 6, 2027, 7:00 PM IST |
| Altered or synthetic content | AI narrator over graphics, no realistic person: read the examples next to the checkbox; tick it if unsure |

## Title (pick one)
1. **ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)** (recommended, 79 chars)
2. ServiceNow Brazil Upgrade: Basic Auth Is Going Away (and 12 Other Dev & Admin Changes)

## Description
```
Upgrading to the ServiceNow Brazil release? These are the platform changes that matter most for developers and admins, straight from ServiceNow's own Brazil documentation: basic authentication being prepared for deprecation, the new Basic Auth Restriction page, the getRefRecord cross-scope check, Developer Sandboxes patch changes, ServiceNow IDE and Build Agent, Next Experience defaults and the deprecations to plan for.

Not demoed: this is an explainer built from the official Brazil docs (PDF editions, updated Dec 2026). Anything labelled "My take" is my opinion as a consultant. Patch-specific changes name their patch.

Chapters
0:00 Intro
0:50 How to read the Brazil release notes
1:16 Basic authentication is on its way out
1:59 The Basic Auth Restriction page
2:25 Decide per account · new vs upgraded instances
3:07 Cross-scope getRefRecord
3:34 Search, audit and signing
4:17 API access policies
5:00 ServiceNow IDE and Build Agent
5:40 Developer Sandboxes
6:22 Workspace Builder vs UI Builder
6:47 Next Experience is the default
7:12 Date format, AI Search, Upgrade Console
7:37 Deprecations to plan for
8:14 My take: your Brazil checklist
8:54 Recap and next

Sources (ServiceNow docs, Brazil)
• Release notes: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-release-notes-enus.pdf
• Platform security: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-security-enus.pdf
• Platform administration: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-administration-enus.pdf
• Application development: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-application-development-enus.pdf
• Platform user interface: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-user-interface-enus.pdf
• Basic auth migration guidance: KB3220405 on Now Support

Watch next
• ServiceNow AI Explained: Otto, AI Agents & AI Agent Studio
• HRSD Leave Request series (Ep 3.2 moves an integration from basic auth to OAuth 2.0)

Voice: Kokoro TTS (open source, Apache 2.0)

#servicenow #servicenowbrazil #servicenowadmin
```

## Tags (12)
servicenow brazil release, servicenow brazil, servicenow upgrade, servicenow basic authentication, basic auth deprecation servicenow, servicenow oauth 2.0, servicenow release notes, servicenow developer sandboxes, servicenow ide, servicenow admin, servicenow 2027, servicenow tutorial

## Pinned comment
```
Quick check for your instance: All > Basic Auth Restriction shows which accounts still use basic auth (security_admin needed to change it). Which Brazil change hits your project first? 👇
```
(Menu path is from the docs; confirm it on your Brazil PDI before pinning.)

## End screen (last 20 s)
- Video: HRSD Ep 3.2 (OAuth 2.0) once live on Feb 13; until then ServiceNow AI Explained (E1)
- Playlist: ServiceNow Explained
- Subscribe button

## Possible Shorts from this video (not made yet)
1. Basic auth is going away: what to use instead (s04)
2. Basic Auth Restriction: tracking vs enforcing (s05–s06)
3. getRefRecord cross-scope check: new vs upgraded instances (s07)
4. Developer Sandboxes: Patch 2 and Patch 3 changes (s11)

## Before publishing
- [ ] Watch s04–s07 (security) in full; skim the rest at 1.5×
- [ ] Listen to s08 once ("Zing")
- [ ] On your Brazil PDI: confirm All > Basic Auth Restriction exists (also an Ep 3.1 check)
- [ ] Brand scan: only "ServiceNow Simplified" anywhere
