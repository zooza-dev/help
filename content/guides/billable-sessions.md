---
title: Billable sessions — what a class charges for
description: Every session is charged for unless you mark it non-billable. How the per-session switch works, and what the planned number of sessions does now.
slug: billable-sessions
type: guides
product_area: Classes
sub_area: ""
audience:
  - admin
tags:
  - billing
  - payments
  - sessions
  - pricing
status: published
source_legacy_path: legacy/0044_Welcome to Zooza.html
source_language: en
needs_screenshot_replacement: false
last_converted: "2026-12-20"
related_articles: ["tracking-billable-sessions","payment-templates-creation","outstanding-amount","price-and-payment-setup","programmes-timetables-sessions-faq"]
---

# Billable sessions — what a class charges for

**A session is charged for unless you mark it non-billable.** That one switch, on the session itself,
is the whole feature. Sessions you create are billable, so most classes need nothing set up at all.

This is a billing setting and has nothing to do with attendance. A non-billable session still runs,
clients still book it and attend it — it simply does not enter the class price.

> **This changed on 1 December 2026.** Until then, typing a number into a class's *Billable sessions*
> field quietly switched the class into a mode where only flagged sessions counted — and because new
> sessions were created unflagged, classes regularly ended up pricing at **0**. The number no longer
> touches the price. It has been renamed **Planned number of sessions** and is now only a plan you can
> check your classes against. See [If your class still shows a price of 0](#if-your-class-still-shows-a-price-of-0)
> if you set a class up the old way.

## Which sessions count

- Sessions you add to a class are **billable**.
- A copied class keeps whatever each session had in the original.
- Marking a session non-billable takes it out of the price. The first time you do it Zooza explains
  what it means: *"As long as a session is not billable, Zooza does not count it in the class price."*
  Tick **Don't show this again** and it stops appearing.
- A **coin icon** next to a session means it is charged for. No coin, no charge.

## Make a session free

Three ways in, same result:

**Several sessions at once — the fastest route.** Open the **Sessions** list, filter down to the ones
you want and tick them. In **Choose actions → Bulk edit**, tick **Billable Sessions**; a **Billable
session** switch appears underneath. Leave it on **Yes** to charge for them, or clear it to make them
free. Then **Continue**. This works across classes, so a whole term's worth can be done in one pass.

![Bulk edit on the Sessions list with Billable Sessions ticked and the Billable session switch set to Yes](../../assets/images/sessions-bulk-edit-billable.png)

**One session in a list.** Click the coin icon on the session.

**One session, from its detail.** Open the session → **Session Settings** → **Billable session**. The
field says it plainly: *"A billable session counts in the class price. Switch it off for a session
clients don't pay for."*

![The Billable session switch at the bottom of a session's settings, with its explanation](../../assets/images/session-settings-billable.png)

You can also ask your [Zooza AI connection](../setup/claude-plugin.md) to make named sessions
non-billable.

Whichever route you take, check one booking's amount afterwards to confirm it came out as you expected.

### When you would want a free session

- A **bonus session** added as compensation for one that was cancelled. Without marking it, the class
  price would be spread across one more session than the client agreed to pay for.
- A **make-up session** added into a class for someone from another group, which should not change what
  the existing clients pay.

## Non-billable does not mean unpaid for your instructors

**It only changes what clients are charged.** Instructor pay is worked out exactly as it is
for any other session: if an instructor is on the session with a rate, that session counts
towards their payout.

That is almost always what you want. A December show, an open lesson, a bonus date — the
instructor is there and working whether or not the parents are billed for it, so they are paid
for it.

**And it is worth checking before you make a batch of sessions free.** Thirty non-billable
sessions across a term earn nothing from clients and still cost you the instructor's rate on
each one.

The instructor report lists each session on its own line with a column saying whether it was
billable, so you can see which free sessions are in a payout and what they came to.

## Cancelled sessions and replacements

Cancelling a session does not change whether it is charged for.

- A session you cancel **without** a replacement stays in the price. If you do not want to charge for
  it, mark it non-billable as well — cancelling alone is not enough.
- When you cancel **with a replacement date**, the replacement takes the charge over and the cancelled
  session stops counting, so the pair is never counted twice.

Before 1 December 2026 a cancelled session and its replacement were both counted. New bookings on
classes that have one now come out slightly lower, which is the correct figure. Bookings already made
are untouched.

## Planned number of sessions

This is the field that used to be called *Billable sessions*. It is now a plan, not a price input:

> Optional. How many sessions this class should deliver, for example a package of 12 lessons. Leave
> empty to use the programme's number. **It does not change the price.**

You will find it in:

- **Classes → class → Price and payment**, under the class price and registration fee. The link
  **When to use the planned number** next to it opens the programme's own explanation.

  ![The Price and payment card on a class, with the planned number of sessions below the programme price and registration fee](../../assets/images/planned-number-of-sessions-class.png)

- **Programmes → programme → Settings → Price and payment** — the default for every class in the
  programme. Leave the class's own number empty and this one is used.

  ![The programme's Price and payment drawer with the planned number of sessions at the bottom](../../assets/images/planned-number-of-sessions-programme.png)

- The new-class wizard, and **Classes → Bulk edit** for many classes at once.

It appears only on programmes where the client pays for the whole term up front.

### What Zooza does with it

It compares the number you planned with the sessions the class actually has — all of them, billable
or not:

- **Class progress** on the class list and class detail shows sessions held out of sessions scheduled,
  with the planned number in brackets.
- A notice on the class says *"This class has 2 more sessions than planned"* or *"...2 fewer sessions
  than planned"*.
- The class list filters **More sessions than planned** and **Fewer sessions than planned** find them
  in bulk.

Cancelled sessions are not counted as delivered.

See [Tracking billable sessions](viewing-billable-sessions.md) for where each of those appears.

## I created a class today, the price is set, and it still shows 0

Open the class's sessions and look at the **Billable** switch on each one. **If none of them is
billable, the class price is 0** — whatever number sits in the price field. The price field is
not the price; it is the amount spread across the billable sessions, and nothing spread across
nothing is nothing.

When you change it, the price field does not need touching. Turn the sessions billable and the
class shows the figure you already entered.

> **New sessions are billable on their own.** You never have to switch it on — only off, and
> only when a session genuinely should not be paid for. The commonest way to land here is
> unticking Billable during setup, on the assumption it had to be set deliberately.

This catches people out most often on a short class with two or three sessions, where one wrong
tick wipes the whole price rather than a fraction of it.

## If your class still shows a price of 0

Classes set up the old way — a number typed in and no session marked billable — were deliberately left
exactly as they were on 1 December, so that no price moved overnight. They still calculate as **0**.

To fix one yourself: open the class's **Sessions**, select them all and bulk-edit them to Billable.
Then check a booking's amount. If you have many such classes, write to
[support@zooza.online](mailto:support@zooza.online) and we will repair them company-wide and show you
what changes before anything is written.

Either way, only future calculations change. Amounts already charged on existing bookings stay as they
are, so if a booking should now owe more, you adjust that booking yourself.

## Price per session

On programmes where you enter one total price for the class and use no payment plan, Zooza works out
the price per session by dividing the class price by the number of **billable** sessions.

**Example:** a class costs 120 EUR and has 15 sessions, 3 of them marked non-billable. The price per
session is 120 ÷ 12 = 10 EUR, not 120 ÷ 15 = 8 EUR.

Pay-as-you-go programmes already carry a fixed price per session, so nothing is derived.

If you change which sessions are billable while a programme is running, check the class price too —
the two are worked out from each other.

## Adding sessions to a class

When a class has a planned number set, the session creator pre-fills how many sessions to add with the
difference: planned, minus the sessions already scheduled. A class planned for 12 that has 9 suggests 3.

## "The first session should be a free trial and the rest paid"

Do not build this by marking the first session non-billable. It takes that session out of the price,
but the client still books the **whole class** and still owes for the rest up front — so the "free"
first session is bundled into a bill they have to settle before they have decided whether to continue.

A trial is a separate setting on the programme:

1. Go to **Programmes → programme → Settings** and switch the trial on, limited to **1** free session.
2. Clients register for the trial first and pay nothing.
3. After the trial they are invited to join the full class, and that is where payment starts.
4. Switch the trial off on the programme once you no longer want trial bookings.

The two settings do different jobs: the trial controls **how a client gets in**, the billable switch
controls **what they are charged for**. See [Trial sessions](../setup/trial-sessions.md).

## Related

- [Tracking billable sessions](viewing-billable-sessions.md) — where the coin icon, the progress bar and the planned-number filters appear.
- [Outstanding amount](outstanding-amount.md) — the other reasons a booking comes out at zero.
