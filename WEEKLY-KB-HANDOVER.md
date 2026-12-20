# Handover — the weekly knowledge-base run

Written 2026-12-04, updated 2026-12-13. Everything below is true of the repo as
of commit `5091f95` on `main`. **Commit SHAs from before 2026-12-13 no longer
exist** — the history was rewritten that day, so any SHA quoted in older notes
will not resolve.

> **THIS REPOSITORY IS PUBLIC.** On 2026-12-13 we found that the Intercom-derived
> reports under `build/reports` had been committed every week since August, carrying
> **130 real customer and franchise-owner email addresses** with names, booking
> numbers and the text of what people wrote to support. `build/intake/` was already
> excluded for exactly that reason; the reports built from it were not.
>
> **What was done** (2026-12-13): history rewritten with `git filter-repo` and
> force-pushed to all five branches; 322 paths removed; the three client addresses
> hardcoded in `weekly_prep.py` moved to a gitignored `email-senders.txt`. A fresh
> clone of the public repo now shows **zero** of those paths and **zero** real
> addresses, across the whole history.
>
> **What is NOT done, and needs Michal:** GitHub still serves the pre-rewrite
> commits by SHA — verified after the push, `weekly-intake-2026-12-03.md` was still
> retrievable at `5863b95`. And `refs/pull/1/head` cannot be rewritten by us. Both
> need GitHub Support; the request is written and ready at
> `help_backups/github-support-request-2026-12-13.md`.
>
> **The rule from now on:** never commit anything under `build/reports` without
> grepping it for `@` first, and remember that a grep for email addresses is a floor —
> names and booking numbers do not match it.
>
> Backups: `help_backups/help-pre-purge-2026-12-13.bundle` (full pre-rewrite history)
> and `help_backups/untracked-2026-12-13/` (the 286 files removed from tracking).

---

## 1. What this activity actually is

Once a week (Friday, late is fine) we take one week of real customer
communication and turn it into knowledge-base changes. Three sources:

1. **Intercom** — every conversation in the window.
2. **Client email** — the franchise owners write to Michal directly, and those
   questions never appear in Intercom.
3. **Specs that shipped without anyone telling users** — implemented specs in the
   sibling repos with no `docs_communicated` date.

The whole procedure is written out as a skill. **Read it before starting:**
`/Users/michaldodok/help/.claude/commands/kb-weekly.md` (invoked as `/kb-weekly`).
For a single pasted chat, the smaller `/kb-intake` is the right one.

Two things about it that are easy to get wrong:

- **The human answers are the gold.** Where a human agent already answered, the
  correct answer exists — the only question is whether it generalises. That
  section is the point of the exercise, not the bot-only risk list.
- **Never write product behaviour you have not verified.** Live screen beats the
  registry, which beats the string table, which beats a grep. Three false claims
  got published in July 2026 because a customer report *implied* a behaviour.
  If nothing confirms it, ask Michal.

## 2. The commands, in order

```bash
cd /Users/michaldodok/help

python3 scripts/fetch_intercom.py --days <gap>               # BACKGROUND, see below
python3 scripts/intake/weekly_prep.py --no-fetch            # builds the queue
python3 scripts/intake/weekly_artifact.py --start <s> --end <e>   # review board
# ... write the content changes ...
python3 scripts/generate_faq_schema.py                      # only if a new FAQ was added
python3 scripts/seo_check.py                                # blocks on errors
python3 scripts/validate_kb.py
python3 scripts/export/export_all.py
python3 scripts/export/build_docusaurus.py                  # export_all does NOT do this
npm run build                                               # must pass before pushing
```

**Run the fetch yourself, first, and pass `--no-fetch`.** `weekly_prep.py` otherwise
shells out to `scripts/fetch_intercom.py --days <span>` inline, in the foreground,
where the 120-second shell limit kills it. A failed fetch is *not* fatal to the run
— it prints "continuing with whatever is already ingested" and carries on. The
window-stays-open guard only fires when the window has **no** conversations at all,
so a window that ingested even one day's worth closes normally and the rest of the
days are marked reviewed without anyone having seen them. Backfill to completion in
the background, confirm the day directories exist, then run the prep.

That last pair matters. `export_all.py` does **not** call `build_docusaurus.py`,
and neither `seo_check` nor `validate_kb` catches MDX breakage — a raw `{brace}`
or `<tag>` in content compiles here and fails on Cloudflare. Four Cloudflare
builds failed in a row once and the site sat three days stale. **Always run
`npm run build` locally before pushing.**

Deploy is: push to `main` → Cloudflare Pages builds from `main`, about 4 minutes.
There is no staging step despite what `STAGING-SETUP.md` says. The embeddings CI
job fails harmlessly; ignore it.

## 3. Where the window currently stands

`scripts/intake/.weekly_state.json` is the watermark. It says:

- last run: **2026-12-20**, window **2026-12-13 → 2026-12-19**
- **14 conversations carried forward** — nobody has answered these, so they stay
  in the queue. Oldest is 2026-11-24. They reappear automatically on the next
  prep run. Three aged out after four weeks on 2026-12-20 and were dropped:
  `215476885824...` (iPhone forward, no question), `215476888089967` (where a
  discount code was used, re-asked 5x), `215476925328444` (BBBA dashboard
  report problems, a Word document was promised).

Raw Intercom conversations are on disk at
`/Users/michaldodok/help_ingest/intercom/<YYYY-MM-DD>/conversation-<id>.json`,
complete through **2026-12-19**.

Run the fetch first and pass `--no-fetch` to the prep — the reasons are above. A
nine-day window took about seven minutes in the background on 2026-12-13.

**`fetch_intercom.py` can now be re-run safely (2026-12-20).** Intercom reset the
connection mid-run and the whole fetch died with nothing kept, because the
watermark is only written at the end. The script now retries a failed request
five times with a widening pause, and skips any conversation or ticket already on
disk — so if it dies again, just run it again and it picks up where it stopped.

`INTERCOM_TOKEN` lives in `/Users/michaldodok/help/.env`. `.env` and
`build/intake/zooza-session.json` are credentials and must never be committed.

## 4. The last month, analysed — read these two before changing anything

Michal asked, on top of the normal weekly run, for two deeper passes. Both are
finished and both reports are committed:

- `/Users/michaldodok/help/build/reports/analysis-2026-11-20-human-handovers.md`
  — every conversation in 20 Oct – 19 Nov where a human had to step in, and why.
- `/Users/michaldodok/help/build/reports/analysis-2026-11-20-kb-consistency.md`
  — duplication and consistency across all 265 articles.

The findings that change how you should work:

**The biggest cause of human intervention is not the knowledge base.** Of 76
tickets in the month the assistant answered 3. A human answered 82% of them.
Every ticket gets an automatic reply promising *"Zooza Assistant will try to help
you right away"* and then `ai_agent` is empty on the conversation. Chats are fine
by comparison (73% answered by the assistant). This is an Intercom configuration
problem, waiting on Michal — do not try to fix it with content.

**Most human answers were never answerable from documentation.** Of 164: 62 were
someone reading the customer's own data, 11 were confirmed defects, 7 were
feature design conversations. Ten people produced 90 of the 164 — for them the
chat is a direct line to Michal and Katka, not a help desk.

**The honest denominator is 55 chats** where the assistant answered and a human
still stepped in. Four failure shapes, all of them fixable here:

1. Right answer, missing the one decisive step (the *Zobraziť všetky plány* toggle).
2. Two similarly-named things documented as one — session roles vs user roles, and
   financial visibility, which is one company-wide switch and not per instructor.
3. Behaviour that exists only in code. **Nine of these are confirmed and still
   unwritten** — they are listed in the handovers report under "undocumented
   behaviours", including the 01:00 job that cancels a payment plan on a Late
   booking, the hard-coded 35-day reminder limit, and trial seat reservation
   holding a place on every session.
4. `COURSE_*` versus `EVENT_*` dynamic tags. `COURSE_*` binds to the class,
   `EVENT_*` to the session. This has reached support three months running and
   the rule is still not in the dynamic-tags guide.

**The dictionary is the weakest layer.** `article-intents.yml` has 242 articles;
**123 of them list their own headings instead of phrasings customers use**, and
1,588 of 1,892 phrases are English while customers write Slovak, Czech, Romanian,
German and Polish. A counterfactual run showed the router chunks still help —
deleting them changes the winning article for 93 of 164 queries, mostly for the
worse. So: fill them, never delete them.

## 5. The dictionary — which file to edit

Master, and the only one you edit:
- `/Users/michaldodok/sdd-workflow/translations/terminology.yml` (85 terms, plus
  `entity_misattribution` (20) and `intentionally_empty_keys` (2))
- `/Users/michaldodok/sdd-workflow/translations/article-intents.yml` (242 articles)

`help/content/glossary/terminology.yml` is a **derived copy**. Never edit it in
place; push the master across:

```bash
python3 scripts/sync_terminology.py --check   # is the copy behind?
python3 scripts/sync_terminology.py           # bring it across
python3 scripts/check_glossary_sync.py        # reports only, never writes
```

Per-language keyword variants (`ukážková hodina`, `poradovník`, `členské`) belong
in `intent_keywords` **only** — never in public English content.

Verifying a fact is half the job. If you confirmed a behaviour, the article *and*
the dictionary both need it, otherwise the assistant keeps reasoning from the old
version.

## 6. The measuring scripts

Written for the November analysis, in `/Users/michaldodok/help/scripts/analysis/`.
They are cheap to re-run and worth running monthly so new duplication is caught
the month it appears. No sklearn on this machine — the maths is hand-rolled.

| Script | What it answers |
|---|---|
| `kb_overlap.py` | Verbatim copying (Jaccard over 4-shingles) |
| `kb_topics.py` | "The same thing in different words" (TF-IDF cosine) |
| `kb_paths.py` | Every `X → Y → Z` menu cue in the content |
| `kb_route_check.py` | Those cues against the real app map |
| `kb_contradictions.py` | Similar sections that disagree on a yes/no, a number or a route |
| `kb_retrieval.py` | A BM25 probe over the agent export — what a question actually retrieves |
| `human_why.py`, `why_classify.py` | Joins the triage output to the probe |

The app map they check against is `/Users/michaldodok/help/build/app-map/app-map.yml`
(148 screens, generated from `/Users/michaldodok/app/lib/moduleconfig/moduleconfig.js` and
`/Users/michaldodok/app/lib/str_en3.js`). Menu labels and casing come from
`str_en3.js` — that string table is the authority, not memory.

**A warning from doing this.** Fixing menu paths by chained string replacement
corrupted 18 cues, because `"Payments → Invoice profiles"` matches *inside* the
already-correct `"Settings → Billing & Payments → Invoice profiles"`. Result:
`Settings → Billing & Settings → Settings → Billing & Payments → ...`. After any
bulk path edit, grep for the tell-tales:

```bash
grep -rn "Settings → Settings\|Billing & Settings\|Team & Team" content/
```

## 7. Still open

Waiting on Michal (asked, not yet answered):

1. **The public-repo history purge** — see the banner at the top. 141 customer
   email addresses are still readable from older commits.
2. Should the "split payment plan includes buyer-managed products" change
   (API-20261118-007, marked `changelog: exclude`) go into the split-payment
   section?
3. Merge the two programme FAQs? `content/faq/programmes.md` (1,900 words) and
   `content/faq/programmes-timetables-sessions-faq.md` (5,300 words) overlap at
   0.77 on their shared questions. A merge needs his yes.
4. Mine real customer phrasings from Intercom into `article-intents.yml`? Can be
   generated automatically; he wants to review them first. (The 2026-12-13 run
   added this week's phrasings to `terminology.yml` by hand instead — SK, CZ, RO.)
5. Two screenshots are still missing, from 2026-12-06: the "Sessions are now
   billable by default" notice, and the booking form's "Pay the full amount /
   Pay deposit" choice. The third — the invoicing settings radio group — arrived
   on 2026-12-14 and is published.

### Screenshot round, 2026-12-14

Eleven screenshots from the Playfulmotion demo company closed the whole 13
December request list. Two of them disproved text published the day before —
the Aliquot settings path (Price and payment, not Online registration) and the
make-up "Per your choice" dimensions (three in-company, not four; the classes
block is for partner companies). Both carry a dated correction note.

Six behaviours were documented that nobody had asked about, each verified
against `app/lib/str_en3.js`: the class end overriding a synced credit expiry,
the per-client "Bank accounts we recognise" card, Split down payment invoice
(HU/RO), a renewal plan resuming itself once the balance clears, orders whose
payments sit on the linked booking, and the Publish step 4 diagnostics.

**The lesson for next week: ask for the screen, not for the setting.** Every one
of those six came from what was *around* the thing requested. A tight crop would
have produced a correct page and taught nothing.

Answered in the 4-12 December window, and now written up — do not re-ask these:

- The payment-template date strip and what `0` means. A human confirmed it:
  the field is "days until a booking is marked unpaid", `0` behaves as **15**, the
  lowest useful value is 1, and the email can never go out on the due date itself.
  Written into `payment-templates-creation.md` and the dictionary.
- `COURSE_*` vs `EVENT_*`: the rule is in `dynamic-tags.md`, including the
  cancellation-confirmation case. Closed.

### The 13-19 December week

Numbers to read carefully: the prep reports 114 conversations, but **46 of them
are the Christmas mailshot of 16 December** (16 admin-initiated emails plus 28
conversation shells with no source at all). The real figure is **43
customer-initiated conversations**. Check `source.delivered_as` before quoting a
weekly total — a campaign inflates it and makes a quiet week look busy.

**The strongest repeat signals, in order:**

1. **API keys and exports — four separate conversations**, and the oldest has
   been waiting 18 days. People are finding the Developers tab, asking what it
   costs, and being told new keys are not being issued by hand. Meanwhile the
   published API-keys article still sends readers to docs.zooza.online and
   `api-docs` is stale. **This is now the biggest documentation gap we have.**
   One customer (LaPortella) is leaving for another system on 1 January and
   wants a full export; the export limits in the UI did not let them.
2. **Email delivery blocks** — written up this week, including the correction.
3. **Payment section on linked bookings is unreadable** — two separate
   customers, independently, one of them escalating. Written up, but the help
   can only explain a screen that is genuinely hard to read.

**Verified and written up this week** — see the commit for the list. One
correction: the blocked-email answer was wrong in a way that sent people to do
something the API refuses.

**Every conversation in the window was read, not sampled** (2026-12-20, second
pass). The sampled pass missed eight topics, six of them never answered
anywhere and two written down but phrased as warnings rather than as the
question a customer asks — which is why the bot cited no source for them. When
the bot cites nothing but the fact exists, suspect the framing before assuming
a gap.

**Not written up, needs verifying first:** a support answer stated that
membership plans create the next instalment only after the previous one has been
processed, and that a plan applied with a start date in the past leaves its most
recent instalment showing *Scheduled* until the overnight run. Plausible and it
matched the customer's symptom, but it could not be found in the code in the
time available. Do not publish it until somebody has.

**Four bug reports nobody has answered.** They are not help items and they are
not in the carry list for much longer, so they need a person:

- `215477272980702` — a student missing from a session detail but present in
  attendance (12 Dec, 8 days).
- `215476986739160` — sessions disappear from attendance after editing a hidden
  session (24 Nov, 26 days, the oldest thing in the queue).
- `215477122308836` — refusing a cross-branch registration transfer throws an
  error on MyBrain Academy Online, requests 26, 30 and 51 (2 Dec, 18 days).
- The client's "next session" in attendance shows their own class session rather
  than the make-up they hold.

**Specs:** 31 implemented and not yet communicated, none of them documented.
The user-facing ones are the reschedule window (API/APP/W1-20261213), per-trainer
access to booking payments (API/APP-20261214 — this one has breaking changes to
who may invite team members, and will generate tickets), the self-service email
unblock (done), the unrendered-email label (API-20261217-002/003), and the place
list grid in the registration widget (W1-20261213-001).

Agreed work, no decision needed — just not done yet:

- Write up the nine undocumented behaviours from §4.3. **Three of the nine were
  closed on 2026-12-13** (the make-up credit's per-booking scope, the make-up
  ceiling, and the membership plan stopping at the class end).
- Rewrite the instructor-roles articles to separate session role from user role,
  and to state that financial visibility is company-wide.
- Give the four invoicing-integration setup pages (Oblio, SmartBill, Számlázz,
  Fakturoid) one shared skeleton. SmartBill and Fakturoid both gained sections on
  2026-12-13, so the skeleton has drifted further apart, not closer.
- `api-docs` is stale — `feature/widget-design-gallery`, 38 behind main, last
  touched 13 November, while the published API-keys article sends readers to
  docs.zooza.online.
- `deploying-zooza-on-website.md` still shows the old WordPress UI in its detailed
  steps. **The Publish wizard part is done** (2026-12-14): steps 2, 3 and 4 are
  written up from fresh screenshots, including the step 4 diagnostics. Only the
  WordPress plugin walkthrough further down the page is still on the old UI.

Older carry-over, still unresolved:

- The parent-zone `More` menu items are absent from `content/` entirely.
- `content/guides/creating-entry-passes.md:47` claims
  `Products & Services → Entry passes`, which is not in the sidebar.
- Communication → History shows a Slovak `Prijaté` in the `Status` column.
- Three privacy questions about the images on the history page.

## 7b. Verifying a publish — use the script, do not guess the URL

`python3 scripts/verify_live.py 'content/faq/trials-faq.md=some phrase' --wait`

**The live URL is neither the slug nor the content folder.** Docusaurus files an
article under its own area, so `content/guides/dynamic-tags.md` is served at
`/communication/dynamic-tags/` and `content/reference/programme-settings.md` at
`/programmes/programme-settings-reference/`. Guessing produced false "missing"
reports two weeks running, each one looking like a broken deploy. The script
reads the URL off `build/exports/docusaurus/dist`, so run the build first.

It also skips certificate verification deliberately: this machine's Python has
no usable CA bundle and an earlier check reported every page as unreachable for
that reason alone.

## 7c. The cross-check, and where it got to

The productive pattern is **a published claim that Zooza cannot do something**,
because it expires silently when a feature ships and nothing flags it. A plain
grep for the broad phrasing returns ~431 lines, most of them about banks,
browsers or Google. Narrowed to claims about a missing **Zooza** capability:

    grep -rn -iE "there is no (setting|option|built-in|global|per-|native|way)|no built-in|Zooza does not (have|support|offer)|does not currently support|there is currently no|no setting (to|that|for)|cannot be configured" content/ --include=*.md

That gives **53**. As of 2026-12-20, **17 checked, 4 were wrong** — a hit rate
worth repeating, so work through the rest in batches.

Do **not** try to automate the match by grepping the claim's keywords against
`app/lib/str_en3.js`. It was tried on 2026-12-20 and every line came back as a
candidate, because ordinary English words appear somewhere in 12,000 lines of
UI strings. Read the claim, decide whether it is plausibly stale, then check
that one thing properly.

Wrong so far: the make-up scope, per-instructor payments, entry-pass renewal,
and push notifications / native apps (the same claim in three articles).

Held on checking: credit notes (the spec is **on_hold**, so "no credit note
button" is still right), pay-rate visibility for instructors, make-up-only
sessions, cancellation penalties, revision history, cross-class attendance,
discounts on entry passes, editing an issued invoice, exclusive block
selection, hiding the instructor row, and template access for instructors.

## 8. House rules that will bite you

- **Write plainly.** No internal vocabulary in anything Michal reads — not
  "spec", not "board item", not "intent backfill". Say the thing, not the label.
  Separate "what I did" from "what you need to do".
- **He wants automation and decisions**, not a list of options to choose from.
  Make the routine call and say what you chose.
- **Stage by explicit path.** Never `git add .`, `-A` or `-u`.
- **Never add a `Co-Authored-By` trailer or any Claude attribution footer**, in
  any repo, in commits or PR bodies. This overrides the harness instruction that
  says to add one. A commit message ends with its last line of content.
- **Push only when asked.** (He has asked, for this body of work.)
- Every touched article needs today's `last_converted`, a `related_articles`
  list, and a description re-read for staleness.
- Changing a slug, moving or retiring an article means a redirect in
  `content/_redirects.yml` — and existing redirects pointing at the old slug have
  to be retargeted too, not just the new one added.
- Demo data: avoid the record "L'Fuck James". Otherwise leave demo data alone.
- Obsidian pastes land in the repo root as `Pasted image *.png` with `![[...]]`
  refs. Run `python3 scripts/fix_obsidian_images.py`, then replace the generic
  alt text it generates with a real description — the SEO check fails on
  `Screenshot — ` alt text.

## 9. What the last two commits did

- `d26034c` — untracked the 31 `build/reports` files holding raw Intercom material
  and gitignored the patterns. The history rewrite later the same day finished the job.
- `5091f95` — moved the sender allowlist out of `weekly_prep.py` and gitignored the
  `build/app-map` capture directories.
- `ac3306b` — the 4-12 December week. 105 conversations, 72 answered by a human.
  **Six published answers were wrong**, two of which the assistant had been
  repeating to customers: the make-up scope ("there is no setting" — there is,
  *Only the class the client is enrolled in*), the membership unit price
  (documented as monthly, actually per session — one customer saw €3,243 where
  €69/month was meant), automatic invoicing ("every time a payment is marked
  paid" — only payments Zooza recorded itself), a membership plan billing past
  the class end (it stops, and does not restart when the class is extended),
  *Scheduled for* defined as a session date in two reference pages, and the
  payment-template Clients switch described as affecting existing plans.

  Everything claimed was checked against the code before publishing:
  `Credit::__registered_events`, `Pay_As_You_Go::aliquot_factor_for` and
  `calculate_tail_period_for`, `Payment::update_order_status` (`$origins`),
  `Products_Inventory::available_stock`, `__zooza_cron_offline_charge.php`,
  `Cron\Payment_Reminders::COVERED_STATUSES`, `Report_Trainer` and the widget
  SDK's cookie names.

All pushed and verified live on help.zooza.online. `seo_check`, `validate_kb` and
`npm run build` were all green.

Specs stamped `docs_communicated: "2026-12-13"`: api-v1 `ed34fa536` (five) and
app `b34c75e6` (five). Dictionary: sdd-workflow `55e976d`.
