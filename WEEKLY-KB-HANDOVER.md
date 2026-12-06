# Handover — the weekly knowledge-base run

Written 2026-12-04 for the next session picking this up. Everything below is
true of the repo as of commit `64f604b` on `main`.

Repo: `/Users/michaldodok/help`
Live site: https://help.zooza.online — pages are `help.zooza.online/<area>/<slug>/`,
**there is no `/help/` prefix** in the public URL even though the frontmatter uses one.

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

- last run: **2026-11-20**, window **2026-11-13 → 2026-11-19**
- **13 conversations carried forward** — these are ones where no human ever
  answered, so they stay in the queue until someone decides. Oldest is
  2026-10-26. They will reappear automatically on the next prep run.

Raw Intercom conversations are on disk at
`/Users/michaldodok/help_ingest/intercom/<YYYY-MM-DD>/conversation-<id>.json`,
covering up to **2026-11-20** — and 2026-11-20 itself holds only one file, so treat
2026-11-19 as the last complete day. **The next run therefore has to backfill
2026-11-20 onwards before it prepares anything**; `window_for()` widens the window
automatically rather than skipping the gap, so the queue will ask for every one of
those days.

`scripts/fetch_intercom.py --days N` pulls them, at roughly 10 seconds per
conversation — a two-week gap is tens of minutes, a 35-day one about two hours. Run
it in the background, never in the foreground (the shell kills a foreground command
at 120 seconds), and check the day directories are all present before moving on.

`INTERCOM_TOKEN` lives in `/Users/michaldodok/help/.env`. `.env` and
`build/intake/zooza-session.json` are credentials and must never be committed. Both
are now in `.gitignore` — `.env` was *not* until 2026-12-04, so older local
checkpoint refs may still contain it (nothing on `origin`).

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

1. Should a ticket be filed for the payment-template preview? The
   *Payment created → N days → Due date* strip prints the raw setting, so an
   account left at 0 draws both dates on the same day while the instalment is
   really created 15 days earlier. Documented as a caveat for now in
   `/Users/michaldodok/help/content/guides/payment-templates-creation.md`.
2. Should the "split payment plan includes buyer-managed products" change
   (API-20261118-007, marked `changelog: exclude`) go into the split-payment
   section?
3. Merge the two programme FAQs? `content/faq/programmes.md` (1,900 words) and
   `content/faq/programmes-timetables-sessions-faq.md` (5,300 words) overlap at
   0.77 on their shared questions. This is a merge, not an edit, so it needs his
   yes.
4. Mine real customer phrasings from Intercom into `article-intents.yml`? Can be
   generated automatically; he wants to review them before they land.

Agreed work, no decision needed — just not done yet:

- Write up the nine undocumented behaviours from §4.3.
- Add the `COURSE_*` / `EVENT_*` rule to the dynamic-tags guide.
- Rewrite the instructor-roles articles to separate session role from user role,
  and to state that financial visibility is company-wide.
- Give the four invoicing-integration setup pages (Oblio, SmartBill, Számlázz,
  Fakturoid) one shared skeleton.

Older carry-over, still unresolved:

- The parent-zone `More` menu items are absent from `content/` entirely.
- `content/guides/creating-entry-passes.md:47` claims
  `Products & Services → Entry passes`, which is not in the sidebar.
- Communication → History shows a Slovak `Prijaté` in the `Status` column.
- Three privacy questions about the images on the history page.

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

- `6712906` — published the payment-template date strip screenshot with an
  explanation of why it reads 0 days, and recorded the caveat in the dictionary.
- `64f604b` — retired `content/guides/payment-tile-on-booking.md` (a strict
  subset of `edit-payment-on-booking.md`) with redirects; de-duplicated the two
  booking FAQs, which were hiding a seven-month-old contradiction about whether
  an admin can make a trial booking (the app says yes, via **Convert to trial**,
  and that action is irreversible); and corrected 126 menu paths and labels
  across 63 articles against the app map.

Both are pushed. `npm run build` was green at that commit.
