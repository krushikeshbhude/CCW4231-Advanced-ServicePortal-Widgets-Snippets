# Explainer E2 · Voice-over script (graphics version)
## ServiceNow Brazil Release Explained: What Changes for Developers & Admins (2027)

**Publish:** Sat Feb 6, 2027 · 1920×1080 · PPT style · **Not demoed: from ServiceNow docs** label on every content slide.
**Voice:** Kokoro TTS `am_puck` (channel default since Dec 28, 2026), generated with `channel-kit/tools/kokoro_tts.py`.
**Length:** about 1,260 spoken words in 17 blocks, so about 8:40 of audio (over the 8:00 mid-roll threshold).
Pronunciation is written into the text ("O Auth", "H Mac", "A C L"). Graphics notes are in *[brackets]* and are not read out.

**Scope:** platform changes only (security, developer, admin, deprecations). AI is covered in E1, so this video only links to it.
Every claim comes from the official Brazil docs PDFs (see Sources), not from blogs. Patch-specific items name their patch.

---

### s01 · Cold open
*[Hook: big "UPGRADING TO BRAZIL?" + 3 tiles: "Security", "Developers", "Admins". Amber chip: "Before you upgrade".]*

Your instance is going to Brazil. Before it does, there are a few changes that can quietly break an integration, surprise a developer, or confuse your users. In the next ten minutes, I'll walk you through the ones that matter most for developers and admins: security first, then development, then admin and user changes, and the deprecations you should plan for.

### s02 · Intro and the label
*[Logo. Chip: "Not demoed: from ServiceNow docs (Brazil, Dec 2026)". Chapter list: Security · Developers · Admins · Deprecations · Checklist.]*

Welcome to ServiceNow Simplified. This is an explainer, not a demo. Everything here comes from ServiceNow's own Brazil documentation, updated in December 2026, and the links are in the description. Where I give my own opinion as a consultant, I'll say so. And if you want the AI side of Brazil, Otto, agents and licensing, that's its own video, linked on screen.

### s03 · How to read the Brazil release notes
*[Three cards: "Upgrade from Australia", "Upgrade from Zurich", "Upgrade from Yokohama" → "Combined release notes". Below: "Patches: Patch 1 … Patch 4".]*

First, a tip on reading the release notes. ServiceNow publishes combined notes for each upgrade path: from Australia, from Zurich, and from Yokohama. So if you're jumping more than one release, read the combined notes for your path, not just the Brazil page. And Brazil has kept moving through its patches. A few changes in this video only apply from a specific patch, and I'll name the patch every time.

### s04 · Security 1: Basic authentication is on its way out
*[Card: "Basic auth" (amber) → "Prepared for future deprecation". Arrow to three green tiles: "OAuth 2.0", "Mutual TLS", "Federated tokens". Small note: "Need a shared secret? API key or HMAC + API access policy".]*

The biggest change for integrations: basic authentication, a username and password on every API call, is being prepared for future deprecation. The docs say that starting with the Brazil release, you should migrate your integrations to O Auth 2 point 0, mutual T L S, or federated token-based authentication. If an integration really needs a shared secret, the recommendation is an API key or H Mac token, with API access policies. Basic auth still works until a future release, but with restrictions.

### s05 · Security 2: The Basic Auth Restriction page
*[Mock page, labelled "Illustrative": "Basic Auth Restriction". Two toggles: "Feature", "Enforcement". Identified Users table: User · Usage count · Last seen · Decision.]*

Those restrictions are managed on a new Basic Auth Restriction page, and you need the security admin role to change it. It runs in two modes. In tracking mode, the platform only records which accounts use basic auth. In enforcing mode, it blocks them, unless the account is web service access only, presents a valid multi-factor one-time password, or has the basic auth exception role.

### s06 · Security 3: Decide per account
*[Four decision rows: "Maintain current login" (green) · "Revoke Basic Auth API login" (red) · "Convert to web service access only" (navy) · "Apply default from system property" (grey). Amber note: "New instances: stricter by default".]*

For every account it finds, you pick a decision. Keep the current login. Revoke basic auth for the API but keep the UI login. Convert it to a web service access only account. Or apply the default from a system property. One detail that matters: on newly provisioned instances, basic auth is restricted by default and enforcement is stricter. Upgraded instances get more room for backward compatibility. So test your integrations on a fresh instance, not just an upgraded one.

### s07 · Security 4: Cross-scope getRefRecord
*[Code chip: `getRefRecord()` across two scope boxes "Scope A" → "Scope B" with a lock. Table: "New instances: true" (green) · "Upgraded instances: false, opt in" (amber).]*

Next, a developer-facing security change. A property called glide dot script dot enforce scope checks on get ref record makes the getRefRecord method follow cross-scope access rules consistently. Starting with Brazil it's true by default on new instances. On upgraded instances it's false, so you have to opt in. If your scoped app reads reference records from another scope, test it with the check on, because that's where every new instance will be.

### s08 · Security 5: Search, audit and signing
*[Three cards: "Zing search honours column-level read A C Ls" · "Audit records written right after the change" · "J W T signing: ES256 option (default RS256)". Small footer: "Edge Encryption proxy: Java 21+ (Java 17 dropped)".]*

Three smaller ones. Zing, the platform's text search, now honours column-level read access controls on indexed columns, not just table-level ones. So some users may see fewer search results than before, and that's by design. Auditing is now created right after the record changes, so a cancelled transaction is less likely to lose its audit entry. And for O Auth JWT signing keys, you can now choose ES256. The default is still RS256. If you run Edge Encryption, its proxy now needs Java 21 or later.

### s09 · Security 6: API access policies
*[Card: "API access policy" → three rows: "REST API: global or per API" · "SOAP API: global or per API" · "Export processors: auth profiles". Green note: "Pair API key / HMAC with a policy".]*

That recommendation keeps coming back to API access policies, so here's what they are. An API access policy restricts inbound ServiceNow APIs by authentication type, with filter criteria you define. For REST and SOAP, an admin can set one global policy for every API, or a policy for a specific API. Export processors get their own auth profiles. So when you hand an integration an API key, you also decide which APIs that key is allowed to call. That's the habit to build before enforcement arrives.

### s10 · Developers 1: ServiceNow IDE and Build Agent
*[Two cards: "ServiceNow IDE: active by default on Brazil" · "Build Agent: app from a description (separately entitled)". Amber chip: "Build Agent skills: off after install, admin turns on in AI Admin Hub (Trial: on)".]*

Now developers. The ServiceNow IDE is active by default on Brazil instances. Update it to the latest version to get the newest features. Inside ServiceNow Studio and the IDE you'll also see Build Agent, an AI agent that generates an application from a natural-language description. It's separately entitled, so check your licence first. And unless you're on the trial, its skills are off by default after install, so an admin has to turn them on in AI Admin Hub.

### s11 · Developers 2: Developer Sandboxes
*[Timeline: "Brazil: 4 free sandboxes (prod + non-prod on Brazil)" → "Patch 2: not auto-enabled, set glide.dev_sandbox.enabled" → "Patch 3: upgrades keep sandboxes". Red note: "Clones still retire sandboxes: save your work".]*

Developer Sandboxes give each developer their own space on a shared development instance. In Brazil there are four free sandboxes, but both your production and non-production instances must be on Brazil, and you run the licence setup from production. From Patch 2, sandboxes aren't switched on automatically. You set the glide dot dev sandbox dot enabled property first. And from Patch 3, upgrades keep your sandboxes instead of retiring them. Clones still don't, so save your work before every clone.

### s12 · Developers 3: Workspace Builder and UI Builder
*[Split: "Workspace Builder: workspaces built starting with Brazil" · "UI Builder: older workspaces, more control". Footer: "New layout system in Brazil".]*

For UI work, Workspace Builder lets you edit a workspace's home page, list pages and record side panel right in a preview canvas. That's for workspaces built starting with Brazil. For older workspaces, or when you need more control, you still go to UI Builder. Brazil also brings a new page layout system there, so check which one a page uses before you follow a tutorial.

### s13 · Admins 1: Next Experience is the default
*[Three rows: "New customer on Brazil: Next Experience on" (green) · "Upgrade, no UI customisation: turned on" (green) · "Upgrade with UI customisation: check first" (amber).]*

Now admins and users. If you're a new customer on Brazil, Next Experience is on by default. If you upgrade and you haven't customised the UI much, it's turned on when you upgrade. If you have UI customisations, the docs tell you to review the impact first, and not to switch Next Experience on or off before you understand what it changes on your instance.

### s14 · Admins 2: Date format, search and plugins
*[Three cards: "Date & time format: also in Preferences > Language & Region" · "AI Search for Next Experience: installed and enabled" · "Upgrade Console: now from the ServiceNow Store".]*

A few changes your users and admins will notice. Date format and time format now also appear in Preferences, under Language and Region, not only on the user profile. AI Search for Next Experience is installed and enabled automatically, so you skip the old migration steps. And the Upgrade Console store app can now be installed from the ServiceNow Store.

### s15 · Deprecations to plan for
*[Table, "Prepared for future deprecation" header: "Basic authentication → OAuth 2.0 / mTLS" · "Virtual Agent N L U → hidden on new instances" · "User Registration Request → External User Self-Registration". Second header "Deprecated": "getFinalJSON() → build()".]*

Now the list to plan for. "Prepared for future deprecation" means hidden on new instances, still supported, gone in a future release. In Brazil that includes basic authentication, as we saw, Virtual Agent for N L U, and the User Registration Request plugin, which is replaced by External User Self-Registration. And one script function is already deprecated: getFinalJSON in the localization framework. The docs tell you to use build instead.

### s16 · My take: your Brazil checklist
*[MY TAKE badge. Five numbered rows: "1 Run the Basic Auth report in tracking mode" · "2 Move integrations to OAuth 2.0" · "3 Test scoped apps with the getRefRecord check on" · "4 Save sandbox work before clones" · "5 Read the combined notes for your path".]*

My take, as a consultant. Here's the order I'd work in. One: let the Basic Auth Restriction page run in tracking mode and read who shows up. Two: move those integrations to O Auth 2 point 0 before anyone turns enforcement on. Three: test your scoped apps with the getRefRecord check on. Four: save sandbox work before any clone. And five: read the combined release notes for your own upgrade path, because this video covers the platform, not every product.

### s17 · Recap and next
*[Recap strip: Security · Developers · Admins · Deprecations. Then end card: "Next: HRSD Ep 3.2 · OAuth 2.0", "Watch: ServiceNow AI Explained".]*

So, Brazil in one line: basic auth is on its way out, new instances are stricter than upgraded ones, and a few developer tools changed how they're switched on. If you're on an integration project, start with authentication today. And next week, in the H R S D series, I move a real integration from basic auth to O Auth 2 point 0, step by step. And if you missed it, the AI explainer covers Otto, agents and licensing. Which Brazil change hits your project first? Tell me in the comments.

---

## Sources (official ServiceNow Brazil docs, PDF editions, updated Dec 26–28, 2026)
- Brazil Release Notes: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-release-notes-enus.pdf (upgrade paths, deprecated and planned-for-deprecation plugins)
- Platform security: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-security-enus.pdf
  (Basic authentication, Basic Auth Restriction, Basic Auth Exceptions, enhanced audit, JWT signing key ES256, Edge Encryption Java requirements)
- Platform administration: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-administration-enus.pdf
  (`glide.script.enforce_scope_checks_on_get_ref_record`, Zing column-level ACLs, date/time format, AI Search for Next Experience, Virtual Agent NLU, User Registration Request, getFinalJSON, Upgrade Console)
- Application development: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-application-development-enus.pdf
  (ServiceNow IDE, Build Agent, Developer Sandboxes, Workspace Builder)
- Platform user interface: https://downloads.docs.servicenow.com/pdf/enus/servicenow-brazil-platform-user-interface-enus.pdf (Next Experience defaults)
- KB3220405 (basic auth migration guidance) is named in the docs; it's on Now Support, so the video only names it.

## Not claimed (couldn't verify the detail)
- The release-notes tables list "ServiceNow Studio" under deprecated plugins, but the PDF doesn't say which plugin or what replaces it.
  Studio itself is still documented as current (Build Agent runs in it), so the video says nothing about Studio being deprecated.
- No GA date, enforcement date or patch date is shown on screen.
