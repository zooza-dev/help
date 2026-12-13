---
title: "How to clear your cache"
description: "If Zooza looks different than expected or shows outdated content, a hard reload fixes it in one step — no settings needed."
slug: "how-to-clear-your-cache"
type: "troubleshooting"
product_area: "Settings"
sub_area: ""
audience: ["admin"]
tags: ["settings", "widget", "cache", "browser"]
status: "published"
source_legacy_path: "legacy/0013_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-13"
related_articles: ["login-and-account-faq", "widget-embedding", "getting-help-and-support"]
---

# How to clear your cache

If Zooza looks outdated, shows the wrong layout, or behaves unexpectedly after an update, your browser is most likely showing a cached (saved) version of the page. Here is how to fix it.

---

## Zooza now tells you when your tab is out of date

Since November 2026, a tab left open across an update notices by itself. A message appears
with a **Reload page** button, and clicking it is enough — **an ordinary reload, not a hard
reload**. That covers the common case: a tab open since yesterday showing raw text like
`global__save` where a button label should be, or a screen that will not open.

The rest of this page is for when a plain reload does not settle it.

> **A colleague who never sees that message is the clue, not the exception.** The prompt only
> exists in the newer version, so somebody who has not got it has not loaded the newer version
> — which is exactly the state that produces the errors below.

## A script error on one screen, for one colleague

A specific shape worth recognising, because it looks like something else entirely.

**What you see.** One person gets a technical-looking error on one screen — a message such as
*`params.selection_changed is not a function`* on a booking's payments table — while everyone
else is fine on the same screen. It often starts the day somebody's role changed, so the
natural conclusion is a permissions problem.

**What it actually is.** A long-open browser tab. The screen was changed in an update; their
tab still holds the version from before it, and the old and new halves of the app no longer
fit together. The screen then fails rather than rendering.

**Why it is not permissions.** Two people with identical rights get different results, and
nothing in the account changed except the tab's age. A role change happening in the same week
is a coincidence — it is the sort of week in which somebody keeps a tab open for days.

**Nothing is damaged.** The list failed to draw. No data was written, nothing saved wrongly,
and nothing needs repairing.

**The fix is the hard reload below.** Ask them to press it on the Zooza tab itself, not to
restart the browser.

---

## Step 1 — Hard reload (fastest, try this first)

A hard reload forces your browser to re-fetch the page from the server, ignoring the saved cache. You do not need to open any settings.

Click anywhere on the Zooza page, then press:

| System | Shortcut |
|---|---|
| Windows / Linux | `Ctrl` + `Shift` + `R` |
| Mac | `Cmd` + `Shift` + `R` |

This solves the problem in most cases.

---

## Step 2 — Open a private window (if hard reload didn’t help)

A private (incognito) window starts with a completely empty cache and no saved data.

| Browser | Open private window |
|---|---|
| Chrome / Edge | `Ctrl` + `Shift` + `N` (Windows) · `Cmd` + `Shift` + `N` (Mac) |
| Firefox | `Ctrl` + `Shift` + `P` (Windows) · `Cmd` + `Shift` + `P` (Mac) |
| Safari | `Cmd` + `Shift` + `N` (Mac) |

Open Zooza in the private window. If it looks correct there, the issue is your browser cache.

---

## Step 3 — Clear cache in browser settings (full reset)

If neither option above works, clear the browser cache fully.

### Google Chrome

1. Open the menu (⋮ top right) → **More tools → Clear browsing data**.
2. Set time range to **All time**.
3. Check **Cached images and files**. Uncheck everything else.
4. Click **Clear data**.

### Microsoft Edge

1. Open the menu (⋯ top right) → **Settings → Privacy, search, and services**.
2. Under **Clear browsing data**, click **Choose what to clear**.
3. Check **Cached images and files** and click **Clear now**.

### Safari (Mac)

1. In the menu bar, go to **Develop → Empty Caches**. *(If you don’t see Develop: Safari → Settings → Advanced → tick "Show features for web developers".)*

### Firefox

1. Open the menu (☰ top right) → **Settings → Privacy & Security**.
2. Under **Cookies and Site Data**, click **Clear Data**.
3. Check **Cached Web Content** and click **Clear**.

---

## On mobile

### Chrome (Android or iOS)

1. Tap the menu (⋮ or ⋯) → **History → Clear browsing data**.
2. Choose **Cached images and files** and tap **Clear data**.

### Safari (iPhone / iPad)

1. Go to **Settings** (phone settings, not Safari) → **Apps → Safari**.
2. Tap **Clear History and Website Data**.

---

After clearing your cache, reload the Zooza page. If the issue continues, contact support.
