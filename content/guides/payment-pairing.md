---
title: "Payment Pairing for Bank Transfers & Direct Debit"
description: "How Zooza matches incoming bank transfers and direct debits to bookings, what to do when a payment does not pair, and how to pair one by hand."
slug: "payment-pairing"
type: "guides"
product_area: "Payments"
sub_area: ""
audience: ["admin"]
tags: ["payment-matching", "bank-transfer", "pairing", "variable-symbol", "direct-debit", "inbound-payments", "unpaired-payment", "reconciliation"]
related_articles: ["email-payment-notifications", "csv-payment-import", "gocardless-direct-debit-mandates", "invoice-profiles-and-bank-accounts", "outstanding-amount"]
status: "published"
source_legacy_path: "legacy/0084_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-14"
---

# Payment Pairing for Bank Transfers & Direct Debit

Every booking in Zooza automatically creates an expected amount to pay based on your programme or class settings. Payments can then be paired with that booking in one of four ways:


- Manually (cash or bank transfer)
- Automatically via bank integrations
- Bulk import via CSV file
- Automatically via GoCardless (recommended)

## Where pairing is set up

Automatic pairing is not configured on a programme. It is configured once, on your
company, and it takes two things:

1. **The IBAN goes on your billing profile.** **Settings → Billing & Payments →
   Invoice profiles**, on the bank account inside the profile that will receive the
   money. See [Invoice profiles and bank accounts](../setup/invoice-profiles-and-bank-accounts.md).
2. **How Zooza reads that account is chosen in Payment collection setup.**
   **Settings → Billing & Payments → Payment collection setup** — either a
   **GoCardless bank connection**, or **bank email notifications** if your bank can
   send them. Full steps: [Set up how Zooza collects money from clients](../setup/inbound-payments-setup.md).

Get those two right and incoming transfers pair themselves. Nothing else needs
switching on.

> **The IBAN field on a programme is not this.** A programme can carry its own bank
> account, and it is a genuinely narrow feature — for when one or two programmes must
> be paid into a different account from everything else. It is not where you set up
> pairing, and filling it in hoping that pairing will start is the wrong lever. Set the
> company up first; reach for the programme field only when you actually need a
> different account for that one programme.

## Manual payment pairing

Manual pairing is useful if you accept cash, occasional bank transfers, or need to correct a payment.

1. The amount due is created automatically when the booking is created.
2. If you receive a payment (cash or bank transfer), open the booking and click Add payment.
3. Enter the payment details (amount, date, method).
4. Alternatively, use *View Payments* to apply discounts, correct amounts, create instalment plans (payment templates), or issue refunds.

## Automatic payment pairing (bank transfers)

Zooza can automatically match incoming bank transfers to bookings, so you do not need to pair them manually.

Important: Automatic pairing depends on how your bank provides transaction data. The exact method may vary by country.

## How automatic pairing works

1. **Bank account identification (IBAN)** - Zooza identifies which account received the payment using the IBAN. The IBAN must be set either in General Settings or directly on the programme.
2. **Booking identification (Payment Reference)** - Zooza matches the payment to a booking using the payment reference. In some countries this is called a *Variable Symbol*; internationally, it is simply the *Payment Reference* sent with the bank transfer.
3. **Amount and status check**
 Payments are automatically applied only if:
 - The booking is in Unpaid status
 - The payment amount matches the expected amount due

![The payment amount matches the expected amount due](../../assets/images/blocks-creation-07.png)

If all conditions are met, the payment is automatically paired with the booking. If not, the payment remains unassigned and can be paired manually in **Sales & Payments → Payment reconciliation**, where *Unpaired* is the first filter.

> **Multi-level pairing (linked bookings):** When you use [linked bookings](linked-bookings.md) with the **Manage parent/main booking** option, one registration collects payments on behalf of others. Zooza's automatic pairing follows this chain — a payment matched to any booking in the group is correctly attributed to the managing registration, even across multiple levels (e.g., order → registration A → registration B). The full resolution path is visible in the **Pairing process summary** on the payment detail. You do not need to do anything extra; this happens automatically.

### Bulk upload via CSV file

If your bank does not support live integrations, or you need to catch up after an outage, you can import payments in bulk from a bank statement export.

- Export a transaction list from your online banking as a **CSV file** (not PDF, not Excel).
- Go to **Sales & Payments → Payments → Import**, select your bank, and upload the file.
- Zooza matches transactions to bookings using the payment reference number.
- Unmatched transactions can be paired manually or ignored.
- After review, confirm the import — you can generate invoices for all payments in the same step.

> **Important:** Never import the same file twice. Duplicate imports record payments twice and cannot be automatically reversed.

For the full step-by-step process, see [Importing bank payments via CSV](csv-payment-import.md).

### Automatic pairing via bank email notifications

Some banks can send transaction notifications by email. In this setup, your bank emails Zooza about account movements, and Zooza processes those emails automatically.

- The notification must contain the correct bank account (IBAN)
- The payment reference must match a booking

Only payments that meet these conditions are stored and processed. All other notifications are ignored.


> Not all banks support reliable email notifications. Contact support to check if your bank is supported.

Setup instructions are available in [Email payment notifications](../setup/email-payment-notifications.md).

### Automatic pairing via GoCardless (recommended)

GoCardless is the recommended way to automate payment pairing internationally.

- Connect one or more bank accounts via GoCardless
- Supported banks depend on your country
- No CSV files or email parsing required

Zooza syncs payments from GoCardless automatically twice per day. This means there may be a short delay between the client paying and the booking being marked as Paid.

This method is ideal for franchises and international businesses using Direct Debit as their primary payment method.

See [GoCardless Direct Debit](gocardless-direct-debit-mandates.md) for setup instructions.

## AI evaluation of incoming payments

All automated payments (bank email, GoCardless, CSV import) pass through an AI evaluation step before being committed to a booking. The AI decides whether to:

- **Auto-pair** — high confidence match, paired immediately.
- **Ignore** — identified as a duplicate of an existing payment.
- **Flag for manual review** — ambiguous match or low confidence.

![Screenshot — payment pairing](../../assets/images/payment-pairing-01.png)

### Inbound payment statuses

| Status | Meaning | What to do |
|---|---|---|
| **Processing** | AI is evaluating the payment. | Wait — resolves automatically within seconds. |
| **New** | AI flagged for manual review, or AI evaluation failed. | Review and action (see below). |
| **Paired** | Matched to a booking (by AI or manually). | Nothing needed. |
| **Ignored** | Dismissed as duplicate or manually ignored by AI. | Review periodically — see below. |
| **Error** | AI service unavailable. | Treat as **New** — pair or ignore manually. |

> **Pending review badge:** The payments toolbar shows a count of **New** + **Error** payments so you can see at a glance if there is work to review.

### AI reasoning card

![Screenshot — payment pairing](../../assets/images/payment-pairing-02.png)

When an AI evaluation exists, the payment detail shows an **AI reasoning** card with:

- **Reasoning** — plain-language explanation of the AI's decision, in your company language.
- **Decision badge** — what the AI decided: **Pair**, **Ignore**, or **Manual review**.
- **Confidence** — green (≥ 85%), yellow (60–84%), red (< 60%).
- **Duplicate reference** — if the payment may be a duplicate, a link to the matching existing payment.
- **Alternative suggestions** — "Did you mean...?" links to other bookings the AI considered.

The reasoning card is visible on all statuses — including already **Paired** and **Ignored** payments — as a full audit trail.

### Reviewing a payment manually

The pairing queue groups rows into buckets rather than showing the raw status:

| Bucket in the queue | What it means |
|---|---|
| **Unpaired** | Arrived, not matched to anything yet — this is your work list |
| **Processing** | Being evaluated right now |
| **Paired** | Matched to a booking or order; the money is on the ledger |
| **Ignored** | Dismissed as not belonging to Zooza |
| **Error** | Something went wrong reading or matching the row |

When a payment sits in **Unpaired**:

1. Open the row from **Sales & Payments → Payment reconciliation**.
2. Read the AI reasoning and check the suggested booking.
3. Choose an action:

| Action | When to use |
|---|---|
| **Approve** | AI's suggested booking is correct — confirm the pairing. |
| **Reassign** | AI matched the wrong booking — select the correct one. |
| **Ignore** | Payment is a duplicate or should not be recorded. |

Add an optional **note** when acting. Notes are stored and improve future AI evaluations for the same client.

### Duplicate detection

The AI compares each incoming payment against existing recorded payments, other unmatched inbound payments, and manually entered payments. If a match is found, the reasoning card links directly to the suspected duplicate.

> **Two children, same payer:** When a parent pays for two children using the same payment reference, the AI cannot automatically distinguish the transactions. It flags both for review and suggests the sibling registrations as alternatives — review each payment and assign to the correct booking.

### AI pairing rules

You can configure company-specific rules that influence AI decisions via **Sales & Payments → Payment reconciliation → AI rules & filters**. Examples: ignore payments from a specific IBAN, prefer a specific programme when the variable symbol is ambiguous, or require manual review above a certain amount. Company rules override system defaults.

### AI Analytics

Go to **Sales & Payments → Payment reconciliation → AI analytics** to see how the AI is performing for your company.

![The AI Analytics tab of Payment reconciliation, showing evaluated totals, auto-pair success, admin overrides and processing time](../../assets/images/payment-reconciliation-ai-analytics.png)

![Screenshot — payment pairing](../../assets/images/payment-pairing-03.png)

| Metric | Description |
|---|---|
| **Total evaluated** | Number of payments the AI has processed. |
| **Decision distribution** | Breakdown of Paired vs Manual review decisions, with average confidence per category. |
| **Auto-pair success rate** | Percentage of auto-paired payments that completed successfully. |
| **Admin overrides** | Number of times an admin disagreed with the AI's decision. |
| **Processing time** | Average time from payment arrival to AI decision. |

Filter by **Last 7 days**, **Last 30 days**, **Last 90 days**, or **All time**.

## Reading the received-payments export

**Sales & Payments → Transactions → Export** exports exactly what the current filter shows.

The screen is split into tabs — **Cash & Transfer**, **Card**, **Direct Debit** and **Import payments** — so pick the tab before you filter. Each entry spans three rows: amount, `Payment reference`, `Date of receipt` and `Source` on top; then `Transaction type`, `Client` and `Programme/Product`; then `Created by`, `Payment category` and `Note`.

Two columns cause most of the confusion, and they answer different questions.

**`Source` — where the record came from:**

| Value | Meaning |
|---|---|
| `Manual input` | Somebody typed it into Zooza |
| `Bank import` | It came off a bank statement |
| `Automatic pairing` | Zooza matched it to a booking by itself |
| `Zooza` | Zooza created it |
| `ZOOZA (attendance)` | Created by marking attendance on a pay-as-you-go session |

**`Transaction type` — what kind of money movement it is.** The two you will see most are `Credit` and `Payment by bank transfer`. Others name the gateway or the kind of charge: `Payment by card`, `Direct Debit`, `Stripe Connect`, `Registration fee`, `Discount`, `Refund`, `Correction payment`.

> **Internal codes are not column values.** You may see `CREDIT_VIA_TRANSFER` in an export or an API response. On screen that is `Payment by bank transfer` — the same thing under its real name.

Once your bank account is linked, Zooza stores **every** transaction that reaches the account, including ones with nothing to do with Zooza. They mean nothing until you act on them.

For those, open **Sales & Payments → Payment reconciliation** and filter the queue to **Unpaired**. Search for the client by name, pick the booking, and pair the payment — the result is identical to automatic pairing. Transactions unrelated to Zooza are dismissed with **Ignore**, after which they show as `Ignored`.

> Cash versus non-cash cannot be read from `Transaction type` alone, because the column describes the kind of movement rather than how the client handed the money over. Use the **Cash & Transfer** and **Card** tabs for that split.

## Frequently Asked Questions

### Does Zooza pair incoming bank payments automatically, or do I have to enter them by hand?

Automatically, once the account is connected. There are three ways to get bank transactions into Zooza — [email notifications](../setup/email-payment-notifications.md) from your bank, [GoCardless](gocardless-direct-debit-mandates.md), or [CSV import](csv-payment-import.md) — and all three pair against the payment reference without manual entry. Manual pairing is only the fallback for payments that fail to match.

If pairing worked before and has stopped, start with [Payments stopped pairing, or land in the wrong Zooza account](../setup/email-payment-notifications.md#payments-stopped-pairing-or-land-in-the-wrong-zooza-account).

### What is a payment reference?

A payment reference is the text or number sent with a bank transfer to identify what the payment is for. In some countries this is called a variable symbol.

### How is the variable symbol generated?

It is not generated, and there is nothing to configure. **The variable symbol of a booking
is the booking's own number**, and the variable symbol of a product order is the order
number. That is the whole rule.

So when a parent asks what to put on the transfer, the answer is the number on their
booking — which is what their profile, their payment request email and their payment QR
code already carry.

Two consequences worth knowing:

- **Bookings and product orders are numbered from separate series**, and Zooza checks
  bookings first and then orders. The same number can therefore exist as both, which is why
  clicking a matched payment occasionally takes you to a booking when you expected an
  order.
- **Enrolling after a trial produces a new number.** The enrolment is a new booking, so it
  has a new variable symbol. The trial and the enrolment stay linked so you can still see
  both. See [Trial sessions](../setup/trial-sessions.md).

### Can a client pay with their own customer number instead?

Yes. If the reference does not match any booking or order, Zooza tries it as the client's
**Custom customer ID** — the identifier you can set on a client profile — and then looks
through that client's active bookings for one the payment fits.

This is useful for a parent who pays the same reference every month rather than tracking a
number per child. Two limits:

- The customer ID must be **at least three characters**.
- Matching this way is **less certain**, so Zooza is stricter about which bookings it will
  accept the money against. A payment that matches a customer ID but no plausible booking
  stays unpaired for you to place by hand.

The format of these IDs is set in **Settings**, and they can be regenerated in bulk if you
change the format. See [Client management](../faq/client-management-faq.md).

### What happens if a client forgets the payment reference?

The payment is not paired on the reference. Assign it by hand from **Sales & Payments →
Payment reconciliation** — and that is the last time you will have to, for that parent.

### Do I have to pair the same parent by hand every month?

**No. Pairing one payment by hand teaches Zooza the parent's bank account.**

New in December 2026. When you pair a payment to a booking, Zooza records that payments from
that account belong to that customer. The next payment from the same account with no usable
reference is paired to them automatically, and it picks the booking the same way a payment
carrying their customer number would.

One manual pair is enough — there is nothing to switch on and no rule to write.

| | |
|---|---|
| **When it is used** | The reference matches nothing, or there is no reference at all |
| **What creates a rule** | Pairing a payment by hand, or pairing one during a CSV import |
| **Where to see them** | **Payments → Payment reconciliation → AI Rules & Filters**, in its own searchable section |
| **What it does not cover** | Product orders. Course bookings only. |

> **An account two families pay from stops pairing itself.** Pair the same account to a second
> customer and Zooza blocks that rule rather than guessing — the screen then lists every
> customer it has been paired to, and those payments go back to being paired by hand. Shared
> family accounts, employers and school-fee aggregators are the usual reason.

A rule with no match for 18 months switches itself off, so an old parent's account does not
sit there waiting to catch a stranger's payment. Viewing the list needs the company-settings
permission.

**There is a second place to look, and it is the faster one day to day.** Every client's own
page carries a **Bank accounts we recognise** card showing the accounts tied to that client,
with a link through to the full list. If a parent asks why their transfer landed on the wrong
child, or why it did not pair at all, open their client page first — the card either names the
account or tells you plainly that none is recognised yet.

![A client page in Zooza with the "Bank accounts we recognise" card, reading that no bank account is recognised for this client yet and that one is added when you pair a payment from it by hand or import it](../../assets/images/payment-pairing-05.png)

### Can I still rely on the payment reference?

Yes, and you should — it remains the fastest and least ambiguous route. The learned accounts
are a safety net for the parents who will never type a reference, not a replacement:

- **A reference in the payment note** pairs immediately. For a standing order, ask the parent
  to put their booking number in the note once and every monthly payment pairs itself.
- **The QR code in the payment email** carries the reference, so there is nothing to type.

> **The QR code has to be opened from inside the banking app**, with the app's own scanner —
> not the phone's camera app. A camera-app scan commonly loses the reference, and you are back
> to pairing by hand. Worth saying in so many words when you tell parents about QR payments.

### Do I need GoCardless if I already use bank transfers?

No, but GoCardless provides the most reliable and low-maintenance automation, especially for international and multi-account setups.

### Can I use multiple bank accounts?

Yes. An invoice profile can hold several bank accounts and marks one as its default — that part does not depend on which method reads your statements.

You can then choose which account a booking collects to, at whatever level makes sense: **Default profile → Programme → Class → Booking**. The lowest level that sets something wins, everything above it is inherited. See [Choose which invoice profile applies](invoice-profile-overrides.md).

Where the method does matter is **reading** those accounts:

- **GoCardless** supports several IBANs on one profile.
- **The bank email parser** handles one IBAN per profile.

So a profile with three accounts that all need automatic matching wants GoCardless. See [Inbound payments](inbound-payments.md#which-method-should-i-use).

### Why was a payment not paired even though automatic pairing is enabled?

This situation usually occurs when you have enabled the setting **Only reconcile payments to outstanding bookings** (in **Settings → Billing & Payments → Payment collection setup → Payment reconciliation rules**).

![Payment reconciliation rules card with the Only reconcile payments to outstanding bookings switch](../../assets/images/payment-pairing-04.png)

In this mode, Zooza pairs payments only if a booking already has an outstanding balance at the moment the payment is received.

Typical scenarios include:

- Early payment: The client pays *before* any amount is due (for example, after receiving a notification about an upcoming instalment). The payment is imported into Zooza, but it is not paired because no debt existed at that time.
- Overpayment: The client pays a higher amount than the current outstanding balance. In this case, the payment is also not paired automatically.

In these situations, Zooza does not attempt to re-pair the payment automatically later — even if a debt is created afterwards or the amount due changes.

You can always check the exact reason why a payment was not paired directly in the payment detail, in the field “Pairing process summary”.

Solution: Such payments can be safely paired manually to the correct booking, typically using the *payment reference*.

### My reconciliation queue has hundreds of unpaired payments. Is that a problem?

**No, and you can leave them.** A payment that was not paired when it arrived stays **New**
and is never paired later on its own. So if you have already recorded those payments on the
bookings by hand, there is no risk of them being double-counted — the queue is a list of
transactions Zooza saw and did not act on, not work waiting to happen.

Clear them only if you want a tidy queue. Marking them **Ignore** is one at a time; there is
no bulk action for it today.

### Where did payments I never imported come from?

Usually from a **bank connection**, not from a statement import. Connecting your bank account
to Zooza through open banking lets Zooza read that account's incoming transactions from then
on — **and roughly a week backwards from the day you connected it**, which is why a queue can
have entries older than the connection.

Check **Settings → Payment collection** to see whether an account is connected and when. If
the transactions pre-date everything you recognise, that backfill is the explanation.

## Troubleshooting payment pairing failures

### Linked booking payment not paired to the managing registration

If you use linked bookings with **Manage parent/main booking** and an automatic payment was not paired — or was paired to the wrong booking — check the **Pairing process summary** in the payment detail. It shows the full chain resolution path and, if resolution failed, the reason (e.g., a broken link, a misconfigured chain).

Common causes:
- The linked booking chain was set up incorrectly (the managing registration ID is invalid or belongs to a different company).
- The chain has more than 10 levels (extremely rare in practice).

**Solution:** Review the linked bookings setup. Go to the booking → open the registration detail → check the **Linked to** field. Repair the link if needed, then pair the payment manually.

### Payments from Revolut or foreign banks

Some banks (notably Revolut) place the variable symbol in the "Reference" or "Note" field rather than the standard variable symbol field. Zooza's pairing algorithm checks the note/reference field as a fallback, but matching may fail if the format is unexpected.

**Solution:** If Revolut payments are not auto-matching, check the payment detail in **Sales & Payments → Payment reconciliation**. Look at the "Pairing process summary" field to see why pairing failed. You can always pair manually using the booking number.

### Payment arrives before debt is created

When a client pays in advance (e.g., semi-annual payment before the next instalment is posted), auto-pairing may fail because no matching debt exists at the time the payment is received. Zooza does **not** retry pairing later when the debt is created.

**Solution:** Pair the payment manually from **Sales & Payments → Payment reconciliation**. Match it using the payment reference / variable symbol.

### A payment is missing — check Ignored payments first

Before contacting your bank or Zooza support, check whether the AI marked the payment as **Ignored**:

1. Go to **Sales & Payments → Payment reconciliation**.
2. Filter by status **Ignored**.
3. Find the payment and open it — the AI reasoning card explains why it was ignored.
4. If the payment is legitimate, click **Pair** or **Reassign** to link it to the correct booking.

The AI occasionally marks a real payment as a suspected duplicate — especially when a client sends two similar amounts in quick succession. Reviewing Ignored payments periodically prevents these from going unnoticed.

### Bank notification service outages

If your bank's notification service (email or GoCardless) has an outage, payments made during that period will not appear in Zooza until the service resumes. GoCardless syncs once daily, so a brief outage may delay pairing by 24-48 hours.

**Solution:** After the outage resolves, check **Sales & Payments → Payment reconciliation** for any unmatched transactions. You can also use the CSV bulk upload as a fallback during extended outages.

### Email-notification pairing as an alternative to GoCardless

If GoCardless connections are unreliable for your bank, consider switching to email-notification-based pairing. In this method, your bank sends transaction notifications to a special Zooza email address, and Zooza processes them in near real-time.

**Advantages over GoCardless:**
- Near real-time processing (vs. once daily with GoCardless)
- No 90-day connection renewal required
- Works with any bank that supports email transaction alerts

**Setup:** Go to **Settings → Billing & Payments → Invoice profiles** and configure the notification email address. See the [GoCardless lifecycle guide](gocardless-connection-lifecycle.md) for details on switching.

<!-- REVIEW: Confirm the exact setup steps for email-notification pairing — the legacy documentation link points to a Slovak-only page. -->
