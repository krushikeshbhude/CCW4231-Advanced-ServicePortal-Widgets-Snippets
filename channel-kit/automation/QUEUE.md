# Automation queue (the weekly run reads and updates this)

Statuses: `todo` → `made` (files delivered, upload sheet written) → `live` (KB marks it, or the run sees it on the public channel).
Publish slots: explainers on the calendar Saturday; their 4 Shorts on the Sundays after; other Shorts on free Tue/Thu slots
(7:00 PM IST). Check `channel-kit/docs/Upload_Queue_from_Dec29.md` and `Content_Calendar_Q1_2027.md` before picking a date.

## Explainers
| # | Publish | Title (working) | Status | Notes |
|---|---|---|---|---|
| E1 | Sat Jan 23 | ServiceNow AI Explained: Otto, AI Agents & AI Agent Studio | made | + Shorts A–D |
| E2 | Sat Feb 6 | ServiceNow Brazil Release Explained: What Changes for Developers & Admins | made | + Shorts A–D |
| E3 | Sat Mar 20 | CMDB & CSDM Explained Simply (2027) | todo | Script due Mar 14. Source: CMDB/CSDM docs PDFs for the current release |
| E4 | Sat Apr 17 | (pick from backlog: Flow Designer vs Workflow Studio, ACLs explained, or the next family release) | todo | Confirm topic with KB in the delivery note of E3 |

## Shorts (docs-based, faceless)
| # | Slot | Topic | Status | Source / note |
|---|---|---|---|---|
| S6 | Tue Jan 12 | Impact × Urgency = Priority in ServiceNow | todo | it-service-management docs; Related video: incident video |
| S1 | Tue Jan 19 | Never put a password in a script: Connection & Credential alias | todo | integration docs; Related video: Ep 2 (or Ep 3.1 if live) |
| S2 | Thu Jan 21 | "Web service access only": the checkbox every integration user needs | todo | platform-security (user record, basic auth restriction ties in) |
| S3 | Tue Jan 26 | 201 vs 200: create once, even when called twice | todo | Scripted REST API docs; HTTP status semantics |
| S4 | Thu Jan 28 | Why dates go as yyyy-MM-dd between systems | todo | GlideDateTime docs |
| S5 | Tue Feb 16 | 401 vs 403: which one is your problem? | todo | REST API docs / platform-security |
| S7 | later | ACL evaluation order in 40 seconds | todo | platform-security |
| S8 | later | Before vs after business rule: which one updates current? | todo | application-development |
| S9 | later | What is a data policy, and when does it run? | todo | platform-administration |
| S10 | later | Scheduled job vs flow schedule trigger | todo | build-workflows |

Slots S1–S6 are the calendar's planned Tue/Thu Shorts; if KB sends the Ep 3.1 recording or the ITSM files first, clip Shorts
from those take the slot and the faceless one moves to the next free date.

## Run log
| Run date | Made | Delivered to KB | Notes |
|---|---|---|---|
