---
title: "Automatic payment reminders"
description: "How the awaiting payment status and company-wide payment due window work, and how to configure per-programme email reminders for outstanding bookings."
slug: automatic-payment-reminders-detailed
type: guides
product_area: Payments
sub_area: ""
audience:
  - admin
tags: ["billing", "booking", "cancellation", "client", "communication", "location", "onboarding", "payment", "programme", "session", "awaiting-payment", "grace-period", "manual-override"]
related_articles: ["automatic-payment-reminders", "ad-hoc-scheduled-payment", "edit-payment-on-booking", "auto-cancel-unpaid-registrations"]
status: published
source_legacy_path: legacy/0093_Welcome to Zooza.html
source_language: en
needs_screenshot_replacement: true
last_converted: "2026-12-13"
---

# Automatic payment reminders

This guide covers two related but independent concepts:

1. **Awaiting payment status and the company-wide payment due window** — controls how long a booking stays in "awaiting payment" before becoming "unpaid".
2. **Per-programme reminder emails** — the optional action that sends email reminders to clients with outstanding balances.

These two things work independently. Understanding the distinction prevents common setup mistakes.

---

## Awaiting payment vs. Unpaid — what is the difference?

Every booking with an outstanding balance has one of two payment statuses:

| Status | Meaning |
|---|---|
| **Awaiting payment** | The client has an outstanding balance but is still within the allowed payment window. The debt exists, but the deadline has not passed yet. |
| **Unpaid** | The payment window has closed. The balance is overdue. |

Zooza distinguishes these statuses so you can tell at a glance which clients owe money and still have time to pay, versus which ones are genuinely overdue.

---

## Company-wide payment due window

The **Days before booking is marked unpaid** field (go to **Settings → Billing & Payments → Payment settings**) sets a company-wide grace window for every new booking with an outstanding balance.

> **SK:** Pole sa nazýva *Počet dní pre vystavenie splátky* v **Nastavenia → Platby**.

### How it works

When a client registers and owes money, Zooza immediately checks this setting:

- **Field is 0 (default)** — no grace window. The booking goes straight to **Unpaid** from the moment it is created.
- **Field is set to N days (e.g. 20)** — the booking enters **Awaiting payment** for 20 days from the registration date. After 20 days, it automatically transitions to **Unpaid** overnight.

The calculation is always based on the registration date, not the programme start date.

> **What the grace period does NOT do:** It does not change the invoice due date, and it does not affect when invoices are generated. The grace period only controls when the booking status transitions from **Awaiting payment** to **Unpaid** in Zooza's internal tracking. The invoice due date shown on the client's invoice is set separately in your billing profile.

### Setting to 0 — always unpaid immediately

If you do not want any grace window — you want every booking with a balance to show as **Unpaid** immediately — set this field to **0**. This is the default and matches how the system worked before this feature was introduced.

### When the per-programme reminder action overrides this

If a programme has a **Payment Reminder** action configured (see below), the due date from that action takes precedence over the company-wide setting for bookings on that programme. The company-wide setting acts as the fallback for programmes with no reminder action attached.

---

## Important: breaking change for existing setups

> **If your account already had a non-zero value in the Days before booking is marked unpaid field before May 2026**, the behaviour of this field has changed.

**Before:** The field only affected bookings that had a payment schedule (scheduled instalments). All other bookings were unaffected and went directly to **Unpaid**.

**After:** The field now applies to **all** bookings with an outstanding balance — whether or not they have a payment schedule.

This means bookings that previously went straight to **Unpaid** will now enter **Awaiting payment** for the configured number of days before becoming **Unpaid**.

**What to do:** Review the current value of this field in **Settings → Billing & Payments → Payment settings**. If you want the original behaviour (all bookings go straight to **Unpaid**), set the field to **0**.

---

## Email reminders: a separate configuration

The **Awaiting payment** status and email reminder delivery are two independent things.

Setting the payment due window does **not** automatically send any emails to clients. A booking can sit in **Awaiting payment** for the entire grace window without any notification being sent — the status is for your internal tracking only.

To send email reminders to clients with outstanding balances, you must configure a **Payment Reminder** action on the programme (see below). This action is the per-programme opt-in for email communication. A course without a Payment Reminder action attached will produce correct **Awaiting payment** status for your records, but will send no emails at all.

---

## Setting up per-programme reminder emails

Automatic email reminders are configured at the programme level. You can set different rules for each programme.

1. At the level of the selected programme, click *Edit* in the *Price and payment* tile.
 ![Screenshot](../../assets/images/automatic-payment-reminders-detailed-02.png)
2. Scroll down the screen to *Payment reminder settings* and click *Change.*
 ![Screenshot](../../assets/images/automatic-payment-reminders-detailed-03.png)
3. This will open a number of settings from which you can choose according to your requirements. The setup is done in several steps:
	1. Start sending reminders
	2. Conditions under which reminders will be sent
	3. Setting up dates, when reminders will be sent
	4. Automatic deletion of bookings
	5. Saving

![Screenshot — automatic payment reminders detailed](../../assets/images/automatic-payment-reminders-detailed-01.png)

### 1. Start sending reminders

To start sending reminders, change the status of scenarios to *Set and Activated*.

### 2. Conditions under which reminders will be sent

You have the option to select the condition under which the reminders will be sent.

#### Before the start of the programme

With this option, you send reminders for bookings before the programme starts — before the first programme date. A reminder will be sent to all valid bookings that do not have a paired payment. The sending of the 1st and 2nd reminder will take place at an interval you set, which you specify by the number of days. The number of days for reminders is counted as the number of days before the 1st session of the programme takes place.

#### After the booking

With this option, you send reminders for bookings as they occur — after the booking has occurred, regardless of the progress of the programme. A reminder will be sent to all valid bookings that do not have a recorded payment. The sending of the 1st and 2nd reminders will occur at an interval set by you, which you specify by the number of days. The number of days for reminders is counted as the number of days after the booking was created.

**Tip:** If clients can register after the programme has already started, use **After the booking** mode. This mode continues to send reminders even when the course is underway — **Before the start of the programme** stops working once the first session has passed.

### 3. Setting up reminder dates

Set the number of days for the 1st, 2nd and 3rd reminder. Reminders are only sent if the
client has not paid by that point. The third is off until you fill it in — see
[There is now a third reminder](automatic-payment-reminders.md#there-is-now-a-third-reminder)
for the ordering rules and its template.

#### After your last reminder, nothing more happens

This is the gap that lets parents attend unpaid for weeks, and it is the most common thing
behind "the reminders are not working".

**The reminders you configured are all there are.** First reminder, second, third if you set
one — and then silence. Zooza does not keep chasing. A typical setup of *1 day after booking*
and *4 days after booking* has finished all its chasing inside a week of the booking, and
after that the parent hears nothing ever again.

Combine that with the unpaid-booking action set to **never** and you get exactly what
operators describe: people in classes for a month or more having paid nothing, and no
reminder in sight.

**Two things to check together** when an unpaid booking has gone quiet:

1. **How far out the last reminder is.** Something at 7 to 10 days after booking gives you a
   chase after the first session has happened, which is when a parent actually notices.
2. **What happens to a booking that is still unpaid at the end.** If it is *never*, the
   booking stays active and the child keeps attending. See
   [Handling unpaid bookings automatically](automatic-payment-reminders.md#handling-unpaid-bookings-automatically).

> **Before you decide the reminders are broken, check whether they were sent.** Open an
> offending booking's communication history. Reminders that went out on the days you
> configured and then stopped are working exactly as set up — the setup is what needs
> changing, not the feature.

**Chasing the stragglers by hand** is a two-minute job and does not need the reminder system
at all: filter bookings by **Awaiting payment** and **Unpaid**, select them and send one
email containing the <code>&#42;&#124;WIDGET_PROFILE_URL&#124;&#42;</code> tag. Each parent
gets a personal link that signs them in and lands on what they owe, with no login code to
fetch. See [Dynamic tags](dynamic-tags.md).

#### Do reminders cover a deposit, or only the full amount?

Both — because **Zooza does not distinguish between them**. The reminder logic asks one question: is this registration paid? A registration with an unpaid deposit is not paid, so it is reminded exactly like one with nothing paid at all. There is no separate deposit reminder to configure and no way to remind about a deposit but not the balance.

A worked example, since this is where camps trip people up. Camp starts 1 July with a 50% deposit due 14 days before:

1. A parent registers on 1 May and is told the deposit is due by 17 June. Until then the registration sits as awaiting payment.
2. **If you have not configured a reminder, nothing is sent.** The due date on its own does not generate a message — it is information for the client and for the system.
3. With reminders set to 14 days and 4 days before the start, Zooza checks on 17 June whether the registration is paid. If not, it sends. Four days later it checks and sends again.
4. If a booking-removal automation is configured, it can then drop the unpaid registration.

The consequence worth planning around: pick the mode to match how people sign up. On a camp where registrations arrive months ahead, **Before the start of the programme** keeps the reminders close to the deadline. On a rolling programme, **After the booking** is the one that keeps working — otherwise someone who registers a week after the first session never gets reminded at all.

### 4. Automatic deletion of bookings

You can optionally choose to automatically delete outstanding bookings after all reminders have been sent.

> **Note:** Only enable automatic deletion if you also have automatic payment pairing active. The system checks payment status at the moment deletion runs. If a payment has been received but not yet matched (e.g. GoCardless syncs once daily), the booking could be deleted even though the client has paid.

- If using **Before the start of the programme** mode: all valid unpaid bookings are checked one hour before the first session and those without a recorded payment are deleted.
- If using **After the booking** mode: bookings are deleted 10 days after the 2nd reminder is sent.

## What does a reminder look like?

This email is a system notification. It uses dynamic tags to pull in the correct data:

![Screenshot](../../assets/images/automatic-payment-reminders-detailed-06.png)

<!-- REVIEW: need to add a section (faq) about the difference between change the status of scenarios and deleting the setting of payment reminders - because of how it looks at the activation date for reminders-->

---

## Manual grace period override per registration

Alongside the company-wide payment due window, admins can set or extend a grace period on a **single registration** — useful when a client has called ahead or has a custom arrangement.

> **Permission required:** `manage_attendance`

The registration's **Payments** tab → **Payments Status** card shows:

- **Deadline** — days remaining + absolute date ("3 days remaining · due 16 May 2026")
- **Source** — `Default` (company setting), `Scheduled payment` (active payment plan), or `Manual` (admin override)
- **Note** — free-text note visible only to admins (manual overrides only)

### Set or extend a grace period

1. Go to **Bookings** → open the registration → **Payments** tab.
2. In the **Payments Status** card, click **Set / extend grace period**.
3. Pick a future date and optionally add a note (e.g. "Customer called — will pay by Friday").
4. Click **Save**.

### Clear a manual override

If the manual grace period is no longer needed, click **Clear manual override** in the same card and confirm. The registration reverts to its natural status — typically `Unpaid` if debt remains.

> Clearing only works for **Manual** overrides. Default and scheduled-payment grace periods are managed via company settings or the payment plan.

---

## Related

- [Automatic reminders for payment schedule](automatic-payment-reminders.md) — reminders for clients on instalment payment plans (upcoming, created, overdue notifications).
- [Payment templates creation](payment-templates-creation.md) — how to set up instalment payment templates.
- [Bookings list](../reference/bookings-list.md) — payment status reference including Awaiting payment and Unpaid.