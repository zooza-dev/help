---
title: "Programmes, Timetables and Sessions FAQ"
description: "Changes made at the timetable level (e.g., assigning an instructor) do not always cascade to existing individual sessions."
slug: "programmes-timetables-sessions-faq"
type: "faq"
product_area: "Programmes"
sub_area: ""
audience: ["admin"]
tags: ["attendance", "booking", "cancellation", "class", "client", "communication", "holiday", "import", "instructor", "invoice", "location", "make-up", "payment", "programme", "role", "session", "subscription", "transfer", "trial", "waitlist", "widget"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-20"
related_articles: ["classes-list", "payments-and-billing-faq", "creating-a-class", "programme-settings", "billable-sessions"]
---


# Programmes, Timetables and Sessions FAQ

## I cannot find "Programmes" in my Zooza menu — I only see "Courses". Am I on the right screen?

Yes. In some market versions of Zooza (including the Czech and Romanian market), the UI label **"Courses"** is used instead of **"Programmes"**. They refer to the same feature:

| Help docs term | Zooza CZ/RON UI label |
|---|---|
| **Programmes** | Courses |
| **Classes** (Groups) | Groups |
| **Sessions** | Lessons |

All instructions that say "go to Programmes" apply equally if your menu says "Courses." The settings, options, and flow are identical — only the label differs.

## What is the difference between programmes, timetables, and sessions?

- **Programme (Programme)** — the top-level entity (e.g., "Beginners Swimming"). It holds pricing, settings, and automation rules.
- **Timetable (Class/Class)** — a specific scheduled class within a programme (e.g., "Monday 9:00 AM at Main Hall"). It defines the recurring pattern, location, and instructor.
- **Sessions** — individual occurrences of a class (e.g., "Monday 6 January 9:00 AM"). Sessions are generated from the timetable and can be edited individually.

Changes made at the **timetable** level (e.g., assigning an instructor) do not always cascade to existing individual sessions. You may need to update sessions separately using bulk edit.

## How do I assign an instructor to sessions?

Assigning an instructor at the timetable level applies to future sessions. For existing sessions, use the **bulk edit** feature:

1. Go to the class detail.
2. Select the sessions you want to change.
3. Use bulk edit to assign the instructor.

You can do the same from the **Sessions** screen or the calendar, which is the easier route for a one-day substitution: filter by date, tick the sessions, and change the instructor on the selection.

**Nothing else needs doing afterwards.** The new instructor appears in their own calendar, in reports, and on session reminders and notifications automatically.

## I changed the class time but the class still shows the old one

A class does not store a time of its own — **it takes its time from its first session.** If the class still reads 12:15 after you moved everything to 11:00, the first session in it is still at 12:15.

Change that session, or move it out of the class, and the heading follows. It is not a caching problem and clearing your browser cache will not help, which is the usual next thing people try.

## I changed the venue (or instructor) on a class but it still shows the old value on sessions — why?

When you save a change to a class setting (venue, instructor, etc.), Zooza asks how to apply the change:

- **Change for a class only (sessions will not change)** — the class record updates, but existing sessions are not affected.
- **Change for all sessions** — applies the update to every session in the class.
- **Change only for upcoming sessions** — applies the update to sessions that have not yet taken place.

If you chose **Change for a class only**, your sessions keep the old value. This is the most common reason a setting appears unchanged on individual sessions.

**To fix it:** Go back to the class settings, make the change again, and this time select **Change for all sessions** or **Change only for upcoming sessions**.

## I cancelled a session by mistake — can I get it back?

**Yes.** A cancelled session is not deleted; its status has changed, and you can change it back.

1. Open the **calendar** or the **sessions list**.
2. Tick the session, or several of them.
3. Use **Bulk edit** and set the status back to active.

That works for one session or a whole week in the same step.

> **If you were told this cannot be undone, that was wrong.** Recreating the session from scratch is not the fix and loses whatever was already attached to it. Change the status instead.

A session you *deleted* rather than cancelled is a different matter — look in **Settings → Tools → Trash**, where deleted items can be restored. See [Trash and restore](../guides/trash-and-restore.md).

## How do I change the time of a class?

You cannot change the time directly in the timetable settings for existing sessions. Instead:

1. Open the class detail.
2. Select the sessions that need the time change.
3. Use **bulk edit** to update the time.

You can choose whether to send a notification to parents about the change.

## How do I move a class to a different programme?

Open the class detail, go to **Settings / Edit → Other settings**, and change the programme from the dropdown — it is the last field on that card. Save and refresh.

**Nothing is lost, and you do not need to touch the bookings.** The existing bookings keep
their sessions and their payment templates; only where the class sits in your programme
list changes. So a class that ended up under the wrong programme — the wrong commitment
length, say — is a two-minute fix, not a reason to delete bookings and ask parents to
re-register.

## How do I copy a class?

You can duplicate a class to create a similar one at a different time or location. When copying, double-check that all settings (price, payment methods, extra fields) have carried over correctly — some settings may need to be re-applied.

## Can I merge two classes into one?

No. Zooza does not have a merge function. Sessions cannot be shared between classes, and there is no built-in way to combine two classes into a single entity.

**Workaround — reschedule sessions to the same time:**

If you want clients from both classes to attend together (e.g., two small classes you want to run at the same time), reschedule the sessions of one class to match the time of the other:

1. Open the class you want to align.
2. Select all sessions.
3. Use **bulk edit** to change the time to match the other class.

Both classes now appear at the same time in the calendar and the admin app. Each class still has its own bookings, attendance, and payments — the system keeps them fully separate. Clients, reports, and invoices are unaffected.

> **Note:** This does not actually merge the classes — it only makes them overlap in time. If you later need to split them again, simply reschedule sessions back to a different time.

If one class has no bookings (e.g., it was set up to advertise a future slot), you can keep it in the system for future use without rescheduling — just archive it or leave it visible on the booking form as a separate option.

## How do I add a new class to an existing programme?

Go to the programme overview and click **New Class**. Fill in the class name, billing period, location, instructor, capacity, and session schedule. If the class should have a different price than the programme, enter it in the price step — otherwise the programme price applies automatically. For a full walkthrough, see [Creating a class](../guides/creating-a-class.md).

## Do I need to create a session manually every week?

No. When you create a class, you define the recurring schedule (day of week, time, start date, end date) and Zooza automatically generates all sessions for the entire period at once.

For example: if your class runs every Monday from 1 September to 30 June, Zooza creates all Monday sessions in one step — you do not touch them again unless something changes (holiday, substitute, etc.).

To set up the schedule when creating a class:

1. Go to **Programmes** → open the programme → **New Class**.
2. In the session schedule step, set the **day**, **time**, **start date**, and **end date**.
3. Zooza generates all sessions automatically. Review the list and confirm.

If you need to adjust individual sessions later (e.g. cancel one, change a time), you can edit them one by one or use bulk edit. See [Creating a class](../guides/creating-a-class.md) for the full walkthrough.

## What is the difference between a Fixed Period class and a Lead Collection class?

A **Fixed Period** class has scheduled sessions with specific dates and times — this is the standard class type for programmes, terms, and camps. A **Lead Collection** class has no sessions initially — it is used to collect interest from potential clients before you finalise the schedule. Once you add sessions to a lead collection class, it becomes a regular fixed period class. See [Lead collection](../guides/lead-collection.md) for details.

## Can I set a different price for each class in the same programme?

Yes. When creating or editing a class, you can enter a class-level price that overrides the programme price. This is useful when different levels, locations, or time slots have different pricing. If you leave the class price empty, the programme price applies. See [Creating a class](../guides/creating-a-class.md).

## What do the financial numbers on the class tile mean?

Each class tile shows three financial figures (recalculated every 30 minutes):

- **Paid debt** — total amount already paid across all bookings.
- **Issued debt** — total debt created from all booking types (including late bookings and waiting list).
- **Balance** — the net position: paid minus issued. A **positive** balance means the bookings in this class have paid **more** than was issued — an overpayment, typically two bookings settled twice — not money still to collect. Negative means outstanding. The figure is being relabelled with a state word (**Overpaid** / **Outstanding** / **No debt**); where you see the word, go by it rather than by the sign.

The three figures are recalculated in the background, so they can lag the booking detail by up to half an hour. If a tile shows a balance you cannot explain, filter the class's bookings by payment status — the booking detail is the authority, the tile is a summary.

## How do I hide a class from online registration?

In the class settings, you can toggle visibility for the online booking form. This keeps the class in the system for internal management but hides it from the public booking page.

**To hide a single class:**

1. Open the class detail.
2. Go to **Settings** → **Edit**.
3. Uncheck **Allow online booking** (or find the online registration toggle).
4. Save.

**To disable online booking for all classes in a programme at once:**

Go to **Programme → Settings** → the **Booking** tile → **Online booking** and set **Allow online booking** to **No**. This hides the entire programme from the booking widget. Individual classes do not need to be updated separately — the programme-level setting overrides them.

## How do I change the billing period on an existing class?

Billing period is a class-level setting — you can update it at any time:

1. Open the class detail.
2. Go to **Settings** → **Edit**.
3. Change the **Billing period** field to the correct period.
4. Save.

The change takes effect immediately. Existing bookings are not affected — billing period is a reporting and organisational label, not a financial setting. It groups the class in filters, exports, and the make-up session rules. If the billing period you need does not appear in the list, create it first under **Settings → Billing & Payments → Billing periods**.

## Why do changes I make not appear immediately?

Zooza uses browser caching to speed up page loading. When you create or edit something (like a location or class), the change may take a moment to appear. A quick browser refresh (Cmd+R on Mac, Ctrl+R on Windows) usually resolves this.

## The session count in a class shows more sessions than expected — why?

Cancelled (unplanned) sessions are counted in the total session count even after cancellation. If you cancelled a few sessions during the term, the displayed count includes them.

To remove cancelled sessions from the count, you need to **delete** them (not just cancel). Deleting a session removes it from the count entirely. Cancelling a session marks it as "unplanned" but keeps it in the list.

> **Note:** Cancelling a session keeps the attendance record and any make-up credits generated. Deleting a session removes it from the schedule completely. Use delete only for sessions that were created by mistake or are no longer needed.

## Clients say they cannot see a payment option after registering to a class — why?

The most common cause is that the class is set to **Lead Collection** type instead of **Fixed Period**.

A Lead Collection class has no scheduled sessions — it is used to gather interest before the schedule is finalised. Because there is no billing period or session schedule yet, clients who register to a Lead Collection class do not see a payment option.

**To fix:** Add sessions to the class (which converts it to a Fixed Period class), or go to the class settings and change the class type to **Fixed Period**. Once the class has sessions and a billing period, clients will see the payment options configured on the programme.

See [Lead collection](../guides/lead-collection.md) for when to use Lead Collection intentionally.

## How do I archive all classes in a programme at once?

Archiving a programme does **not** automatically archive its classes — the two are independent by design (classes may still be running when the programme is retired).

To bulk-archive all classes in a programme:

1. Go to **Activities → Classes**.
2. Filter by the programme using the **Programme** filter.
3. Set **Status** = **Active** to show only the non-archived classes.
4. Check the header checkbox to select all visible classes.
5. Use the bulk action **Archive** to archive them all at once.

## Where can I find an archived class?

Go to **Activities** → **Classes** and set the **Status** filter to **Archived**. This shows all classes that have been archived, across all programmes.

Archived classes are hidden from the active list but not deleted — all their sessions, bookings, and payment history remain intact.

## I accidentally deleted a class — can I recover it?

It depends on what happened:

- **If the class was archived** → it can be found and is fully recoverable. Go to **Activities** → **Classes** → set **Status** = **Archived**. Open the class and change its status back to active.
- **If the class was deleted** → it cannot be recovered. Deleted classes are permanently removed. Contact Zooza support if you believe there has been a data error.

To avoid accidental loss, prefer **archiving** over deleting when you want to keep history or plan to reuse the class.

## Can I delete a programme?

Yes. Admins with the **edit_course** permission can delete a programme directly from **Programme → Settings → the **Programme details** tile → **Basic informations** → Delete programme** (next to the Save button).

Deletion is a **soft delete** — the programme and its data move to **Settings → Tools → Trash** and can be restored within 30 days. After 30 days the data is permanently removed.

If you want to hide a programme without removing it, use **Archive** instead — it keeps all data and bookings intact and can be reversed at any time.

See [Archive or delete a programme](../guides/archive-or-delete-programme.md) for the full walkthrough including screenshots.

## Is there an undo button in Zooza?

No. Zooza does not have a general undo or revision history feature. Changes take effect immediately and cannot be automatically reversed.

To fix a mistake, you need to manually redo the correct action (e.g., bulk edit sessions back to the correct time, restore an archived item, re-enter a payment adjustment).

> **Deleting is the exception.** Deleted bookings, classes and several other records go to the
> **Trash** and can be restored from there — so a deletion is not the one-way door an edit is.
> See [Trash and restore](../guides/trash-and-restore.md) before you redo anything by hand.

## I changed the time on one session but it changed on many (or all) sessions — how do I fix it?

This happens when the edit was applied using **Bulk Edit** — which updates all selected sessions at once — rather than editing a single session inline.

There is no undo button in Zooza. To fix it:

1. Go to **Activities → Sessions** and use the filters (Programme, Day, from/to date) to find the affected sessions.
2. Check **Choose all** or select individual sessions, then click **Bulk edit**.
3. Tick **Edit date and time**.
4. Under **Time adjusting options**, choose **Set new time for all selected sessions** and enter the correct time.
5. Optionally tick **Notify clients about changes** to send them a session-change email.
6. Click **Continue**, then confirm.

Clients will only be notified if you tick the notification checkbox in step 5.

For full bulk edit instructions, see [Editing sessions in a class](../guides/edit-sessions-in-programmes.md).

## How do I bulk-delete programmes that have no bookings or classes?

Admins cannot bulk-delete programmes directly from the application interface. To delete programmes that have no registrations or classes (classes), you must send a list of programme IDs to Zooza support, who will remove them from the database on your behalf.

Before requesting deletion:

1. Verify that each programme has **no active registrations** and **no classes** attached.
2. If a programme still contains classes with historical registrations you want to preserve, move those classes to an archive programme first (via class settings — change the programme).
3. Compile the programme IDs (visible in the URL when viewing a programme, e.g., `#courses/6455`) and send them to support.

Programmes that still contain registrations or classes cannot be deleted — they must be archived instead. <!-- REVIEW: confirm whether self-service course deletion is planned -->

## The calendar is not showing all my classes — why?

Check these things in order:

**1. Are you viewing the right date range?**
The calendar shows sessions for the currently selected date. If you created sessions for a future period (e.g., summer or next term), navigate the calendar to that date range first — sessions will not appear until you scroll or jump to the correct period.

**2. Is it a browser caching issue?**
If the date is correct but sessions are still missing, this is almost always a temporary caching problem, not lost data. Do a hard browser refresh:

- **Mac:** Cmd+R or Cmd+Shift+R
- **Windows/Linux:** Ctrl+R, Ctrl+F5, or F5

**3. Does your role have calendar access?**
If you only see a Calendar link in the menu (no Classes list), you are in an instructor role with limited navigation. You can only see sessions assigned to you in the calendar. Contact an admin to check whether you are assigned to the relevant sessions.

If the calendar still shows incorrect data after a hard refresh and you have confirmed the correct date, contact support.

## After rescheduling sessions, holiday-skip rules no longer apply — why?

When you create a class, Zooza generates sessions that respect your holiday and public-holiday skip settings. However, if you later **bulk-reschedule** those sessions to a different weekday or time, the system treats this as a manual override and **does not re-apply** the holiday-skip rules to the new dates.

This means sessions may land on public holidays or school vacation days after rescheduling.

**What to do after rescheduling:**

1. Open the class detail and review all rescheduled sessions.
2. Manually cancel or remove any sessions that fall on holidays or vacation days.
3. Add make-up session on valid dates if needed to maintain the correct total count.

The system displays a warning when you perform a bulk reschedule, reminding you to check the resulting dates. The admin who performs the change is responsible for verifying that the new session dates are correct.

<!-- REVIEW: Zooza support has acknowledged this as a known limitation and is evaluating whether holiday rules can be re-applied automatically after rescheduling. -->

## What is the colour used for on a programme?

The colour you assign to a programme appears in two places:

- In the **admin app** — on the programme tile and in the calendar view.
- In the **online booking widget and web calendar** — clients see the colour to visually distinguish between different programmes.

Each colour in the picker has a label and a short description. The label is also displayed next to the programme name in the web calendar. You can change the colour at any time in the programme settings without affecting bookings or classes.

## What programme type should I choose?

| Type | Use when |
|---|---|
| **One-off event** | The programme consists of a single session on a specific date (workshop, lecture, open day). |
| **Booking for full programme duration** | Clients sign up for a set of sessions and attend the full term or programme. |
| **Pay-as-you-go** | Clients enrol once and then choose which individual sessions to attend, paying per session. |

If you are unsure, most ongoing class programmes (weekly classes, term programmes) use **Booking for full programme duration**.

## Can I change the programme type after creating it?

Yes. Go to the programme settings and change the type. Be aware that changing the type may affect how existing classes and bookings behave — for example, switching to pay-as-you-go on a programme with existing full-duration bookings is not recommended. If in doubt, create a new programme with the correct type and migrate clients manually.

## What is the difference between Group classes and 1-to-1?

- **Group classes** — multiple clients attend the same session together. Capacity applies per session.
- **1-to-1** — each session is with one client only (private sessions, personal training, individual consultations). Capacity is automatically set to 1 per session.

## What does the "For children" toggle do?

When enabled, the booking form includes a **child profile** section where the parent fills in the child's name, date of birth, and notes. Attendance management and reporting also use child-relevant labels. Leave the toggle off for adult programmes where the participant and the paying client are the same person.

## What is the booking fee?

The booking fee is an optional one-time charge collected at the moment of registration, separate from the programme price. For example, you might charge a 5 EUR registration fee on top of the term price. Leave it at 0 if you do not charge a separate booking fee.

## How do I change the price for new bookings without affecting existing ones?

Price changes on a programme or class apply **only to new registrations**. Existing registrations keep the price that was set at the time the client registered.

To update the price for future bookings:

1. Go to the programme or class settings.
2. Change the price to the new amount.
3. Save.

All new registrations (including clients who convert from a trial) will use the updated price. Clients who registered before the change retain their original price — their payment schedule is not recalculated.

If you need to adjust the price for an existing registration, you must edit the payment on that registration manually. See [Edit payment on booking](../guides/edit-payment-on-booking.md) for details.

## How do I set up auto-enrollment so existing clients get invited to re-enroll for the next term?

Auto-enrollment (retention) sends existing clients a pre-filled booking invitation before the new term opens to the public. Clients receive a link they can use to complete the enrolment with one click — no need to fill in all their details again.

**Setup steps:**

1. Make sure the next term's programme and classes already exist before activating auto-enrollment.
2. Open the **current** programme (the one clients are enrolled in now).
3. Go to **Settings → the **When a class ends** tile.
4. Choose the offer type:
   - **Suggest classes** — for group classes. Clients are shown a list of available classes for the next term that match their age range and location preferences.
   - **Duplicate current class** — for individual or 1-to-1 sessions. The system offers to create a copy of the client's current class at a time they choose.
5. Set how many days before the current term ends clients should receive the invitation.
6. Define which billing period and programmes to include in the offer (you can offer a different programme than the one they are currently in).
7. At the **class level**, go to the class → **Settings** tile → enable **Include in auto-enrolment** for each class you want available in the offer. This must be done for each class individually.

**Tracking responses:**

After invitations go out, monitor who accepted, declined, or has not yet responded in the **Auto-enrolment responses** page or by filtering the Bookings list.

> **Note:** If a class you added after enabling auto-enrollment does not appear in the offer, check that its "Include in auto-enrolment" checkbox is enabled — this is the most common reason a class is missing.

See [Auto-enrollment](../setup/auto-enrollment.md) for the full setup guide and [Auto-enrolment responses](../guides/auto-enrolment-responses.md) for tracking and follow-up.

## I need an extra lesson for the whole class — not a make-up

Three different things get called "an extra session", and they live in different places.
This one — the class has fallen behind and everybody needs one more lesson — is the
simplest of the three:

Open the class, go to the **Sessions** tab and click **Add sessions**. Everyone with a
booking in the class gets the new date; attendance, reminders and the register treat it
like any other session. See [Edit sessions in programmes](../guides/edit-sessions-in-programmes.md).

| What you mean | Where to do it |
|---|---|
| **One more lesson for the whole class** — you are behind, a week was lost | **Add sessions** on the class, as above |
| **A make-up for one client who missed a session** | The client's own make-up flow — see [Make-up sessions FAQ](make-up-sessions-faq.md). Do not add a session to the class for this |
| **An extra session for one client, outside their schedule** | The next question below |

> **Add sessions is not a make-up, and a make-up is not Add sessions.** Adding a session
> to the class gives the lesson to everyone and changes nothing about anybody's credits.
> A make-up moves one client into an existing session and draws down a credit. Reaching
> for the wrong one is the usual reason this takes several attempts.

## How do I add a one-off extra session for a specific client?

If you need to give a single client an extra session that is not part of their regular schedule, there are two approaches depending on your setup:

**Option A — Add a session to an existing class (simplest)**
If the client already has a booking in the class, you can add a one-off session and mark the client as attending via the session's attendance view. This is the most straightforward option if you do not need separate pricing for this extra session.

1. Go to the class and open the **Sessions** list.
2. Find or create the session for the extra date (add a one-off session if needed — use the "Add session" option on the class detail).
3. Open the session's attendance view and mark the client as attending.

**Option B — Create a private hidden class**
If you need a separate class for billing or tracking purposes:

1. Create a new class in the programme (or in a dedicated "individual sessions" programme).
2. Disable online registration on the class so it does not appear publicly.
3. Add the client as a booking manually.
4. Add the session date.

Option A is the recommended approach for one-off exceptions. Option B is better when you regularly run private sessions with separate pricing per client.

## What does the € symbol next to a session in the calendar mean?

That session is **charged for** — it counts towards the class price.

Since 1 December 2026 every session Zooza creates is charged for, so on most classes every
session carries the symbol. A session without one is free: it still runs, clients still book
it and attend it, it simply does not enter the price.

If one class shows the symbol on only some of its sessions, it was set up before that date,
when new sessions were created unmarked. Check that class's price before you change anything —
it may be calculating from fewer sessions than you think. See
[Billable sessions](../guides/billable-sessions.md).

**Do not clear the flag just to make the symbols go away.** Clearing it takes those sessions
out of the price. To make a session genuinely free that is exactly what you want: go to
**Activities → Sessions**, filter down to the class, select the sessions and use the bulk
action toolbar. Otherwise leave it on.

## How do I bulk-mark sessions as paid?

If you have sessions that are set up as paid sessions and need to update their paid status in bulk:

1. Go to **Calendar** or the **Sessions list** for the relevant class.
2. Select the sessions you want to update (use the checkboxes).
3. Click the **bulk action** button (the action toolbar at the top of the list).
4. Choose **Mark as paid** from the available actions.

This is useful when you have configured sessions with a per-session fee and need to confirm payment for a batch at once, rather than opening each session individually.

## Why does my class show more sessions than I can see (e.g. 44 sessions but only 40 appear)?

Cancelled and unplanned sessions remain in the total session count even when they are not displayed in the default view. The total counter includes all session records — active and inactive.

To find and clean up the extras:
1. Go to the class → **Sessions** tab.
2. Filter by status **Unplanned** (or **Cancelled**) to see only the sessions not being delivered.
3. Select them and use **Bulk edit → Delete** to remove them permanently if they are not needed.

After deletion, the total count will match the sessions you can see.

## How do I cancel sessions on specific dates (as an instructor or admin)?

To cancel individual sessions or a series of sessions:

1. Go to the class → **Sessions** tab.
2. Find the session(s) you want to cancel.
3. For a single session: open the session detail → click **Cancel session**. Select whether to notify clients.
4. For multiple sessions: use the checkboxes to select them → **Bulk edit** → **Cancel**.

Cancelled sessions are removed from the client-facing calendar and no longer count toward attendance. Clients who were registered receive a notification if you choose to send one.

If you need to block an instructor's availability for a period (e.g. holiday, illness), the most reliable approach is to cancel the affected sessions and optionally assign a substitute instructor for any sessions that should still run.

## Why can I no longer find a class from an archived programme in the class picker?

Zooza now **excludes classes from archived programmes** from admin list views and pickers by default. This keeps working views clean — archived programmes are not part of your active schedule.

If you cannot find a class and suspect it belongs to an archived programme:

1. Go to **Programmes** and switch the filter to show **Archived** programmes.
2. Open the archived programme to view its classes directly.

This change only affects admin pickers and list views (e.g. when assigning classes for make-up sessions or scheduling). The widget already excluded archived programme classes and is not affected.

## How far ahead can a parent move a session? (New in December 2026)

**You decide now, per programme.** Until December 2026 two 30-day rules were fixed in the code;
they are now settings under the programme's **Attendance** tile, and they still default to 30
days, so nothing moved for anyone who leaves them alone.

Two separate questions, two separate fields:

| The question | The field |
|---|---|
| **How far** may they move it? | *Limit rescheduling in* — `days` or `months` — plus the number |
| **How soon** may they start? | *Clients can reschedule a session that is no more than N days from today* |

The second one catches people out. It is not about the new date — it is about how far in the
future the *original* session is. Set it to 7 and a parent can only rearrange next week's
classes, not the whole term in January. Leave it empty for no limit, or set `0` to allow it only
on the day itself.

**Days counts both ways.** A 30-day window on a 15 March session allows anything from
13 February to 14 April — not just the month after. If you want a strictly forward-looking rule,
there is no setting for it; use **months** instead, which is anchored to whole calendar months.

Past dates are never offered, whatever you set.

> **Your instructors are not limited by default.** Switch on *Instructors must follow the same
> limits* if staff have been moving sessions outside the rules you set for parents. It covers
> approving a client's request, changing a session's date, and cancelling a session with a
> replacement date. Owners, assistants and main instructors are always exempt, so you can still
> fix anything by hand.

See [Programme settings → Allow Session Reschedule](../reference/programme-settings.md#allow-session-reschedule)
for the full field list and worked examples.

## Related

- [Creating a programme](../guides/creating-a-programme.md) — set up a new programme step by step
- [Archive or delete a programme](../guides/archive-or-delete-programme.md) — end or remove programmes
- [Summer camps creation](../guides/summer-camps-creation.md) — set up seasonal or multi-day camps
- [Programmes FAQ (quick reference)](programmes.md)
- [Individual sessions guide](../guides/individual-sessions.md) — set up 1-to-1 and private session programmes
- [Business model: Children's group activities — block/term](../business-models/children-group-activities-block.md)
- [Business model: Children's group activities — subscription](../business-models/children-group-activities-subscription.md)
