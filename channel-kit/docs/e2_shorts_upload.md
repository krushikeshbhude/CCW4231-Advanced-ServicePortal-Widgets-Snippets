# Upload sheet: Explainer E2 Shorts (4 Shorts)

All: 1080×1920 · PPT style · **Kokoro am_puck** · −14 LUFS · 30–39 s · captions burned in + `.srt` · Audience: not for kids · Category: Education · Altered or synthetic content: No (AI narrator over graphics)
Script: `channel-kit/tools/shorts/e2_shorts.py`, from `explainers/E2_Brazil_Release_VO_Script.md` (official ServiceNow Brazil docs PDFs, Dec 2026). Every hook slide says "From ServiceNow Brazil docs (Dec 2026)".
**Related video (all 4):** *ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)*, published Sat Feb 6.
Every description ends with: `Voice: Kokoro TTS (open source, Apache 2.0)`

## Schedule (Sundays 7:00 PM IST, after the E1 Shorts end on Feb 14)

| Date | # | File | Length | Title |
|---|---|---|---|---|
| Sun Feb 21 | A | `sns_e2_basic_auth_going_away.mp4` | 39 s | ServiceNow Basic Auth Is Being Deprecated: What to Use Instead |
| Sun Feb 28 | B | `sns_e2_basic_auth_restriction.mp4` | 36 s | ServiceNow Basic Auth Restriction: Tracking vs Enforcing Mode |
| Sun Mar 7 | C | `sns_e2_getrefrecord_scope_check.mp4` | 30 s | getRefRecord Cross-Scope Check: New vs Upgraded ServiceNow Instances |
| Sun Mar 14 | D | `sns_e2_developer_sandboxes_patches.mp4` | 33 s | ServiceNow Developer Sandboxes: What Brazil Patch 2 and 3 Changed |

**Overlap:** the calendar has a planned Short on Thu Feb 18, "Basic Auth vs OAuth 2.0 in 40 seconds". Short A covers the same ground three days later.
Either let A replace the Feb 18 Short, or keep Feb 18 for the Ep 3.2 clip and move A to Mar 21.

Hashtags (all): `#servicenow #servicenowbrazil #shorts`

---

## Descriptions and tags

**A. Basic auth is being deprecated**
```
In the ServiceNow Brazil release, basic authentication (username + password on every API call) is being prepared for future deprecation. It still works, with restrictions. The docs recommend OAuth 2.0, mutual TLS or federated tokens; if you need a shared secret, use an API key or HMAC token with an API access policy. Newly provisioned instances restrict basic auth by default, so test your integrations on a fresh instance.
Source: ServiceNow Brazil platform security documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: servicenow basic authentication, basic auth deprecation, servicenow oauth 2.0, servicenow brazil release, servicenow integration, servicenow rest api, api access policy servicenow, servicenow security, servicenow shorts

**B. Basic Auth Restriction page**
```
ServiceNow Brazil adds a Basic Auth Restriction page (security_admin role to change it). Tracking mode only records which accounts use basic auth; enforcing mode blocks them, unless the account is web service access only, presents a valid MFA one-time password, or has the snc_basic_auth_api_access role. My tip: run tracking mode first and read who shows up.
Source: ServiceNow Brazil platform security documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: basic auth restriction, servicenow basic authentication, servicenow security admin, servicenow brazil release, servicenow integration user, web service access only, servicenow mfa, servicenow admin, servicenow shorts

**C. getRefRecord cross-scope check**
```
The property glide.script.enforce_scope_checks_on_get_ref_record makes getRefRecord() follow cross-scope access rules consistently. Starting with Brazil it's true on new instances; on upgraded instances it's false, so you opt in. If your scoped app reads another scope's records, test with the check on. (The code line on screen is an illustrative example.)
Source: ServiceNow Brazil platform administration documentation (Dec 2026), KB3142985.

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: getrefrecord, servicenow scoped app, cross scope access servicenow, servicenow system property, servicenow brazil release, servicenow developer, glide element api, servicenow scripting, servicenow shorts

**D. Developer Sandboxes patch changes**
```
Brazil gives you four free Developer Sandboxes (production and non-production must both be on Brazil; run licence setup from production). From Brazil Patch 2, sandboxes aren't enabled automatically: set glide.dev_sandbox.enabled to true first. From Patch 3, upgrades keep sandboxes, but clones still retire them, so save your work before a clone.
Source: ServiceNow Brazil application development documentation (Dec 2026).

Voice: Kokoro TTS (open source, Apache 2.0)
#servicenow #servicenowbrazil #shorts
```
Tags: servicenow developer sandboxes, servicenow brazil patch 3, servicenow brazil release, servicenow developer, servicenow clone, servicenow upgrade, glide.dev_sandbox.enabled, servicenow app development, servicenow shorts

## Pinned comment (each Short, after it's live)
```
Every Brazil change for developers and admins is in the related video above 👆 Which one hits your project first?
```

## Before publishing
- [ ] E2 is public (Feb 6), then set it as the Related video on each Short
- [ ] Decide the Feb 18 overlap (see above)
- [ ] Watch each Short once on a phone
