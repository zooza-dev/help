---
handoff_id: zooza-web-to-help-20261120-001
from: zooza-web
to: help
status: resolved
created: 2026-11-20
updated: 2026-12-04
related_specs: [WEB-20261120-001]
---

## Request

### What we need

Zooza is narrowing its strategy toward being the backend that clients build their own front ends on
— often by vibe-coding with Claude, Cursor or Lovable, or by handing the job to an agency. The admin
app is getting a **Developers** section with **self-serve API keys**, and it reaches production around
the weekend of 2026-11-21/22.

After this hand-off, an **owner who is not a developer** should be able to answer these from
help.zooza.online alone:

1. **Do I need an API key at all?** Widgets don't need one; your own app, dashboard or integration
   does. (The existing "You do not need a REST API key for this" section already does half of this
   well.)
2. **How do I create one?** Where it lives in the admin (Developers → API keys), what the access
   choices mean (Read only / Read and write), what the rate limit choices mean (Starter / Standard /
   Partner), and that the client secret is shown only once.
3. **How do I hand it to a developer, an agency or an AI tool safely?** The secret goes into a
   server-side environment variable or a password manager — never into an email, a chat, or code that
   runs in the browser.
4. **How do I rotate or revoke it**, and what changes when (revoking is immediate; access and limit
   changes apply to new tokens, so within an hour).
5. **Why did it stop working?** Tokens are issued in an owner's name, so if that person stops being
   an owner the tokens stop working. Plus the four token errors the app lists (`400 invalid_request`,
   `401 invalid_client`, `429 too_many_requests`, `503 temporarily_unavailable`) in plain words.

Code, endpoints and the token request itself stay in docs.zooza.online; help links there.

### Why we need it

- zooza.online is being rewritten to send operators who want to "build their own" toward self-serve
  keys (spec `WEB-20261120-001`). The website answers "can I, is it safe", the docs answer "how in
  code", and help is the place that answers "where do I click in the admin". Without the help
  articles, the operator path has a gap in the middle.
- **What we observed in help on 2026-11-20:**
  - `content/setup/deploying-zooza-on-website.md` line 32: "it is available on every plan, but it is
    not switched on by default — ask support and they will enable it and issue the key and client
    secret". This is wrong from launch day.
  - Line 30 of the same article: "A REST API key — a different thing, requested separately."
  - `content/setup/integrations-hub.md` ("REST API & Custom Integrations") links straight to the docs
    with no admin step in between.
- The most likely mistake of a vibe-coded front end is a secret pasted into browser code. A help
  article that owners read before they hand the key over is the cheapest place to prevent it.

### Constraints from our side

- **Facts come from the app's own copy:** `~/app`, branch `feature-developers-section`,
  `pages/developers/content/developers_api_keys.en.json` (and `developers.en.json`). Use the app's UI
  labels verbatim (Developers, API keys, Read only, Read and write, Starter, Standard, Partner).
- **Don't say which plan includes API keys or what levels cost.** Michal is still verifying whether a
  key requires a paid (Buyloop) subscription, and pricing of the levels is a later step. The "available
  on every plan" sentence should go rather than be restated.
- **Planned features are named only as "not available yet":** webhooks, a test mode with sample data,
  setup/import tools, an SDK. "This company only" is the only company scope today; "all companies
  where the owner has access" shows as not available yet in the key dialog.
- **Keep the existing widget-key guidance** — it is the most common wrong turn and the article handles
  it well.

### How we imagine it — open to challenge

- One new article in `setup/` ("Create and manage API keys"), plus an edit of
  `deploying-zooza-on-website.md` lines 30–32 to point to it, and a line in `integrations-hub.md`.
- A short "Handing a key to your developer or AI tool" section, possibly reusable as a `_shared`
  snippet, since the same advice belongs next to the MCP connector article.
- Screenshots of the key dialog once it is in production (the help repo knows its own screenshot
  process best).
- Heads-up only, not part of this request: the same app release moves the MCP connector and Widgets
  under Developers and rebuilds Publish, so articles that describe those paths may need the app's own
  hand-off.

---

## Discussion

<!-- Each reply follows this format — append, never edit previous entries -->

### 2026-12-04 — help

Built, with three changes to what you asked for. All five questions an owner needs to answer are
covered in one new article, `content/setup/api-keys.md` (published at `/developers/api-keys/`).

**The access levels you listed are rate limits, not plans.** *Starter / Standard / Partner* are the
three rate-limit choices (60, 300 and 1,200 requests a minute), and the article documents them with
their allowances. The subscription ladder is a different and separate thing — `Free / Starter /
Reporter / Partner` from API-20261119-002 — so quoting your list as plan levels would have been
wrong twice over.

**The subscription question is answered: a key needs an active Zooza subscription** (owner,
2026-12-04). The article states it as the rule, and the "available on every plan, ask support" line
in `deploying-zooza-on-website.md` is gone, replaced by a link here. We also note that only an owner
can create a key, and that locations inside a network cannot create their own yet.

**We deliberately left the level ladder and the add-ons out.** `API_KEYS_BUYLOOP_ENFORCED` is `false`
in every region, and while it is, `Entitlement::level()` returns `partner` and `can_create()` is true
for everybody — so the app hides levels, reasons and purchase prompts, and a company with no
subscription can still create a key today. Documenting a ladder nobody can see, and add-ons whose
prices do not exist in Buyloop yet, would have dated immediately. **Please tell us when enforcement
is switched on**; that is when the levels, the two unavailable reasons and the below-level key note
want writing, and we will add them then.

Otherwise as requested: the widget-key-versus-API-key table is kept and extended with the AI
connector row, the secret-handling advice is in its own section, rotation and revocation are
explained with their timings, the owner-token caveat and all four token errors are in plain words,
and the planned features are named only as not available yet. `integrations-hub.md` now has the admin
step before its links to the docs. Screenshots are still to come — the key dialog is flagged
`needs_screenshot_replacement: true`.

---

## Decision Summary
<!-- Filled in when status moves to "agreed" — distilled from the discussion above -->

**What will be built:** One new help article covering whether an owner needs a key, how to create
one, how to hand it over safely, how to rotate and revoke it, and why it stopped working. Plus the
correction of `deploying-zooza-on-website.md` and an admin step in `integrations-hub.md`.

**What will NOT be built (and why):** The subscription level ladder (Free/Starter/Reporter/Partner),
add-on purchasing and the two "keys unavailable" reasons. Enforcement is off in production, so none of
it is visible to owners yet and the add-on prices do not exist. To be written when enforcement is
switched on.

**Constraints agreed:** Facts taken from the app's own copy and UI labels verbatim. No statement about
which plan includes keys beyond "an active subscription is required" (owner, 2026-12-04). Planned
features named only as not available yet. The existing widget-key guidance kept.

**Each party's responsibilities:**

| Project | Responsibility | Target |
|---------|---------------|--------|
| zooza-web | Tell help when `API_KEYS_BUYLOOP_ENFORCED` goes true, so the levels and reasons get written | when enforcement ships |
| help | The API keys article, the two corrections, screenshots once the dialog is in production | done 2026-12-04, screenshots to follow |


---

## Resolution
<!-- Filled in when status moves to "resolved" -->

**Resolved on:** 2026-12-04

**Outcome:** `content/setup/api-keys.md` written and published at `/developers/api-keys/`. The
incorrect "ask support and they will issue the key" paragraph removed from
`deploying-zooza-on-website.md`, which now links to the new article, as does `integrations-hub.md`.
A `Developers` product area was added to `taxonomy.yml`. Levels and add-ons intentionally deferred
until enforcement is on.

**Related specs/PRs:** API-20261118-005, API-20261119-002, APP-20261118-004, WEB-20261120-001
