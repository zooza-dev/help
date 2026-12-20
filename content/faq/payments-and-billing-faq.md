---
title: "Payments and Billing FAQ"
description: "How debt, grace periods, deposits, instalments and invoices behave in Zooza — and what to check when the numbers on a booking do not look right."
slug: "payments-and-billing-faq"
type: "faq"
product_area: "Payments"
sub_area: ""
audience: ["admin"]
tags: ["payments", "down-payment", "invoicing"]
related_articles: ["payment-pairing", "stripe-payments-faq", "gocardless-faq", "edit-payment-on-booking", "invoice-profiles-and-bank-accounts", "invoice-profile-overrides", "e-invoicing-mandates", "e-invoicing-faq", "auto-cancel-unpaid-registrations", "price-and-payment-setup"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-20"
---

# Payments and Billing FAQ

## Where do I find invoices?

There are two different types of invoices in the Zooza context:

**Client invoices** — invoices generated for your clients (for their bookings):
Go to **Sales & Payments** → **Invoices**. You can filter by date, search by client, and download individual invoices or the full batch as a ZIP.

**Zooza subscription invoices** — invoices for your own Zooza subscription (what you pay Zooza):
Click your **name** (bottom left on desktop, top right on mobile) → **Subscription**, then scroll past the list of plans to **Manage subscription** at the bottom. That button opens the external billing portal, which is where the invoices are.

> **The page itself shows only plans, so people conclude the invoices are not there.** They are — but behind the button underneath the plan tiles, not on the page. See [Where do I find my Zooza subscription invoice?](subscription-faq.md#where-do-i-find-my-zooza-subscription-invoice)

## A client asks for a payment link — what do I send?

**For a booking, the payment link is the link to the client's profile.** There is no
separate one-off payment URL per instalment. The client opens their profile, sees what is
outstanding and pays there — and the same link keeps working for the next instalment, so
you are not issuing a new one every month.

The dynamic tag is <code>&#42;&#124;WIDGET_PROFILE_URL&#124;&#42;</code>. Drop it into any
email or message template and each recipient gets their own.

> **It signs the holder in.** The link carries a token, so anyone who opens it is inside
> that client's profile. Send it to the client, not into a group chat, and do not paste
> one client's link into a template as fixed text — use the tag, which fills in the right
> link per recipient.

**Products are the exception.** A gift voucher or entry pass sold on its own has its own
checkout link, copied from the product itself — see
[Share a course or class registration link](../guides/share-course-link.md#sharing-a-product).

## "Send them an invoice" — do you mean the document, or the money?

Worth separating, because the same sentence covers two different jobs and only one of them
involves an invoice.

| What you actually want | What to do |
|---|---|
| The client should pay what they owe | Send a message with the profile link — see above. Or let the automatic payment reminders do it: [Automatic payment reminders](../guides/automatic-payment-reminders.md). |
| The client needs the document, for their records or their employer | Generate or resend the invoice — below. |

On an outstanding booking it is nearly always the first. People say "send them an invoice"
meaning "tell them they owe us and make it easy to pay", and an invoice PDF on its own does
neither particularly well: it is a record of a charge, not a prompt, and it carries no link
to pay.

## How do I resend an invoice to a client?

When you generate an invoice, it is automatically emailed to the client. If you need to resend it (for example, after making a correction):

1. Open the booking.
2. Click the pencil icon next to the invoice.
3. Check **Send invoice to client via email**.
4. Save.

The updated invoice is sent to the client's email address on record.

## How do I export payments or refunds to Excel?

Go to **Sales & Payments → Transactions → Export**. The export includes received payments.

To export refunds specifically, use the same section and apply the refund filter before exporting. The export reflects whatever is currently visible in the list — so filter first, then export.

## How do I download all invoices at once?

Go to **Sales & Payments** → **Invoices**. Apply any filters you need (date range, etc.), then click **Download all**. This downloads all filtered invoices as a single ZIP file.

For bulk XML export or API-based access, use the Zooza API (`GET /v1/customer_invoices` and `GET /v1/customer_invoices/download`). Contact support or see the developer documentation for details.

## What does a negative balance mean on a booking?

In Zooza, the balance shows **what the client still owes** (positive) or **what they have overpaid** (negative).

- **Positive balance** (e.g. €50) — the client owes money. The outstanding amount has not been paid.
- **0** — fully paid.
- **Negative balance** (e.g. −€30) — the client has **credit**. They paid more than they owed, or a refund or manual credit was applied. You may owe them a refund, or the credit can be left on the account to offset future invoices.

> **Important:** A negative balance means the client has credit, not that they owe money. This is the opposite of what many people intuitively assume. If you see −€30, the client is €30 ahead, not €30 in arrears.

> **The figure is not always shown with a sign.** In some places the amount appears bare, so an overpayment looks identical to a debt. Before chasing a client for a number you do not recognise, open the bookings behind it — an unexplained total is often two bookings that were paid twice over, not money owed. A dance school saw "1,300 Kč" on a class overview, searched for unpaid bookings and found one for 325 Kč; the 1,300 was two bookings that had **overpaid**.
>
> Balance figures are being relabelled with a state word — **Overpaid**, **Outstanding** or **No debt** — precisely so that the direction no longer depends on reading a sign. Where you see the word, trust it over the sign. The booking detail is always the authority; list and tile figures are recalculated in the background and can lag it by minutes to half an hour.

## The booking shows more debt than this month's fee — why?

Because the next instalment already exists. A scheduled payment is **created a set number of days before its due date** — by default 15 — and is added to the booking's balance the moment it is created, not on the due day.

Example: a membership of €71 a month with a €25 registration fee in the first month. On 16 September the booking shows €167 outstanding: September's €96 (still unpaid) plus October's €71, which is due on 1 October and was therefore created on 16 September.

The number of days is the "days due" value in **Settings → Billing & Payments → Payment settings**; leaving it at 0 keeps the 15-day default. Shorten it if you would rather parents not see next month's instalment so early — bearing in mind that the "upcoming payment" and "payment created" notifications count from the same creation date (see [Automatic payment reminders](../guides/automatic-payment-reminders.md)).

## Can I make payment compulsory at booking — set the grace period to 0?

You can set the grace period to 0 (**Settings → Billing & Payments → Payment settings**, the first field; also per programme under Price and payment), and you probably should if you do not want an "Awaiting payment" window. But be clear about what it does and does not do.

**What it does:** a booking with an outstanding balance is marked **Unpaid** straight away instead of sitting in Awaiting payment.

**What it does not do:** it does not force anyone to pay. The booking is still created. Card payment happens after the booking exists — that is the order of events everywhere online — so a parent who closes the tab, has no card to hand, or whose card is declined still leaves you a booking with nothing paid. Nothing cancels it automatically unless you switch on auto-cancel of unpaid bookings, and most providers would rather talk to the parent first.

**For a subscription this matters more than it looks.** The card is only stored once the client has made the first payment themselves, so until they do, there is nothing to charge and no future instalment can be collected. In Stripe those bookings show as *incomplete*. The fix is to get that first payment made: send them to their client profile (the `WIDGET_PROFILE_URL` tag makes a personal link), and make paying as easy as possible — having Apple Pay and Google Pay switched on in **Integrations → Stripe** measurably helps.

## Why a payment is scheduled weeks before it is due

Each instalment has **three** dates, not one, and the plan preview now shows all three:

| Date | What it is | Where it comes from |
|---|---|---|
| **Advance notice** | The "upcoming payment" email, before anything is billed | The due date, minus the days-to-pay, minus your advance-notice days. Can be switched off. |
| **Payment created** | The debt appears on the booking and the client is asked to pay. On direct debit the collection starts here. | The due date **minus** `Days before booking is marked unpaid` |
| **Due date** | When you expect the money on your account | The template's `Day of the month when the payment is due` |

The due date is the one you choose. **The creation date is worked out backwards from it**, which is why a payment due on 6 October appears as created on 21 September: the days-to-pay field was 15. On a booking's payment plan the two sit in their own columns, **Scheduled for** and **Due date**, so you can read the gap directly. That field is in **Settings → Billing & Payments → Payment settings** (the guided inbound-payment setup writes the same field), and left at `0` it behaves as 15.

### To get a specific pair of dates

This is the question we get most often, usually phrased as "I want the request to go out at the start of the month and the money in by the 15th". Two fields, and they work together:

1. On the payment template, set `Day of the month when the payment is due` to **15**.
2. In **Settings → Billing & Payments → Payment settings**, set `Days before booking is marked unpaid` to **15**.

The payment is then created on the 31st or 1st and is due on the 15th. Want the request on the 1st and payment by the 10th? Due day 10, days-to-pay 10. The gap between the two dates *is* the days-to-pay number — there is no separate field for it.

> **One caveat before you shorten it.** The same number governs the Awaiting payment grace window, so a short gap means bookings flip to Unpaid sooner. And on direct debit the gap is the buffer GoCardless needs to collect and confirm before the due date — somewhere between 5 and 10 days is comfortable. Payments still work below that; more of them just confirm after the due date and look overdue in the meantime.

**To stop a payment, the creation date is the one that matters**, not the due date. Once it has passed and the payment has gone to the provider, it is on its way. A client who cancels a week before it can be stopped cleanly.

> **Changing the number affects new instalments only.** Instalments already sitting in a plan keep the dates they were given. To move those, see the next question.

## An existing client's plan shows different dates from the template preview

This is normal and it is not a fault in either one. The preview shows what the template would do **today**; a plan that is already running kept the dates it was given when it was created.

The usual case: the first row of an old plan was raised the moment the client registered, with a due date 15 days later — so it reads something like *created 27 October, due 11 November, Processed* while your template now says 1st and 15th. Registrations made before you settled the template keep that original schedule.

**To put a whole class onto the current template:**

1. Open the **class detail** → **Apply payment templates**.
2. Set the **date of the first instalment**. For `Total amount` choose **Current class price**, and set the **registration fee to 0**.
3. Click **Continue**, choose the template, and **check the preview** — confirm the number of instalments and the first and last dates are what you expect.
4. Tick the clients who should get this template and click **Run**.

The original debt, including that first stray row, is cancelled and replaced by the new instalments. Do it **before** the next billing date, or you will have raised the old plan's payment first.

> **Clients on a different template — a sibling discount, say — have to be run separately**, with their own template. Select them in their own pass rather than mixing them into the same run.

## Can I put a credit on a client's account for them to use later?

**There is no account balance to top up.** A client does not hold money with you in Zooza; money is always attached to a booking. So there is nothing to credit in the general sense, and the ad-hoc scheduled payment will not do it — that field takes a negative amount only, which is a charge.

What people mean when they ask usually falls into one of three things, and each has its own route:

| You want to | Do this |
|---|---|
| Take something off what they owe **now** | Correct the payment on the booking, or reduce the scheduled payment. See [Payment correction vs refund](../guides/payment-correction-vs-refund.md). |
| Give them something to spend on **future sessions** | Sell or grant a **prepaid credit** — a money-based pass they draw down per session. See [Creating entry passes](../guides/creating-entry-passes.md). |
| Knock an amount off their **next booking** | A discount code, or a loyalty rule if it should apply by itself. See [Discount codes](../guides/discount-code.md). |

The middle one is the closest thing to "credit on the account", and it is the right answer when a family has overpaid or you owe them sessions rather than money.


## Can I split one payment between two bookings?

Not in halves. A received payment can be **moved** to another booking, but only as a whole. When a parent pays for two children with one transfer against one child's variable symbol:

1. Open the booking that received the payment, find the transaction in the payments list and choose **Edit payment** (correction). Set the correction to the amount that belongs to the other child — half, if they split it evenly. The first booking now shows only its own share.
2. Open the second child's booking and **Add payment** for the other half, with a note saying where the money actually arrived.

Do not use **Refund** for this — nothing is being returned. See [Payment correction vs refund](../guides/payment-correction-vs-refund.md).

## A client clicks "pay" and is asked to book all over again

The parent has an unpaid balance, goes to settle it, and lands on a booking form instead of a payment. Two different things cause this and they need different fixes.

**You sent them the booking link.** A booking page is for new registrations. An existing parent opening it does not get their outstanding balance — they get a fresh booking, and now you have two. **Always send a parent with something to pay to their client portal**, not to a class booking page. The portal recognises them, lists the bookings they already have and takes them to what is owed. The `WIDGET_PROFILE_URL` tag puts a personal link to it straight into an email.

**Or the portal address configured for your widget is wrong.** If the parent reached the portal by themselves and the **pay** button there still throws them into a booking form, the profile URL stored in your widget settings is pointing at the wrong page. It is set under **Team & Settings → Publish** on the widget. If you cannot see what is wrong with it, send support the registration where it happened — this is a configuration fault, not something the parent is doing.

Dedicated booking pages for individual programmes keep working alongside the portal; they are for marketing and for new customers, and nothing needs changing about them.


## What is the difference between "Awaiting payment" and "Unpaid"?

Both statuses mean the client owes money, but they indicate different urgency:

- **Awaiting payment** — the client has an outstanding balance and is still within the allowed payment window. The deadline has not passed. This is a normal, expected state for a booking that was just created.
- **Unpaid** — the payment window has closed. The balance is overdue.

The length of the grace window is set in **Settings → Billing & Payments → Payment settings** under **Days before booking is marked unpaid** (Slovak: *Počet dní pre vystavenie splátky*). If this is set to 20, every new booking with a balance enters **Awaiting payment** for 20 days from registration, then automatically becomes **Unpaid**.

The default value is **0**, and `0` does not mean the same thing everywhere — this is the single most common source of confusion about this field:

| Where it applies | What `0` does |
|---|---|
| The **Awaiting payment** window on a booking | No grace window. A booking with a balance goes straight to **Unpaid**. |
| **When a scheduled payment is raised** ahead of its due date | Treated as **15 days**, not as "no gap". See [Why a payment is scheduled weeks before it is due](#why-a-payment-is-scheduled-weeks-before-it-is-due). |
| The **due date written on an invoice** | The invoice is due immediately. |

So a provider who sets the field to `0` expecting instalments to be raised on the day they fall due still sees them appear a fortnight early. Put an actual number in to change that.

## Why are my bookings showing "Awaiting payment" when they used to show "Unpaid" immediately?

If you have a non-zero value in **Settings → Billing & Payments → Payment settings → Days before booking is marked unpaid**, your bookings will now enter **Awaiting payment** for that number of days before becoming **Unpaid**.

Before May 2026, this setting only affected bookings with a payment schedule (instalments). From May 2026, it applies to **all** bookings with an outstanding balance.

If you want bookings to go straight to **Unpaid** (the original behaviour), set the field to **0**.

## What is the "tolerance period" (or grace period) for payments?

The tolerance period is the same as the **"Awaiting payment" window** described above. The field controlling it is called **Days before booking is marked unpaid** in **Settings → Billing & Payments → Payment settings**.

Two important clarifications:

- **It is a grace window, not a due-date shift.** Setting 14 days means a booking stays in "Awaiting payment" for 14 days before Zooza marks it as overdue ("Unpaid"). It does **not** change the scheduled due dates on a payment plan — those are set independently per instalment.
- **It does not postpone instalment collection.** If a client has a payment plan with a fixed due date, that due date is unaffected by the tolerance period setting. The tolerance period only controls when the *status* changes from "Awaiting payment" to "Unpaid".

**Since 7 September 2026 it also sets the due date on your invoices.** That is new: the
setting used to govern booking status and nothing else, while each invoicing engine
invented its own due date — Faktury Online applied its own 14 days, Fakturoid, Xero, ABRA
Flexi and Oblio used 30, SuperFaktura and SmartBill used the issue date, and Zooza's own
invoices had none at all. Nine engines, five different answers, none of them the number
you had typed into the setting.

They all read it now. If your invoices have been going out with a due date you did not
choose, this is where it came from, and this is where you change it.

Instalment due dates on a payment plan are still set per instalment and are not affected.

## Does "Awaiting payment" status automatically send reminder emails to clients?

No. The **Awaiting payment** status is for your internal tracking only — it does not trigger any emails.

To send email reminders to clients with outstanding balances, you must configure a **Payment Reminder** action on the programme under **Programme → Settings → the **Price** tile → **Price and payment** → Payment reminder settings**. Without this action, bookings will silently move from **Awaiting payment** to **Unpaid** when the deadline passes — no notification is sent.

See [Automatic payment reminders](../guides/automatic-payment-reminders-detailed.md) for full setup instructions.

## What happens when a client registers but does not pay?

The booking is created even if the payment fails or is skipped. This ensures you still capture the lead. The parent can complete the payment later via their Client Profile.

Depending on your **Days before booking is marked unpaid** setting, the booking will be in **Awaiting payment** (if a grace window is set) or immediately in **Unpaid** (if the setting is 0).

You can configure **payment reminders** per programme to automatically follow up with clients who have not paid. After a set number of reminders, the system can auto-remove the booking.

## How do payment reminders work?

Payment reminders are configured per programme under the payment settings. You set:

- How many reminders to send.
- The interval between reminders.
- Whether the system should automatically cancel the booking after all reminders expire.

Go to **Programme → Settings → the **Price** tile → **Price and payment** → Payment reminder settings** to configure this. For a full walkthrough, see [Automatic payment reminders](../guides/automatic-payment-reminders-detailed.md).

## How do I issue a refund?

Refunds are handled directly in Zooza:

1. Go to **Bookings → Detail → Payments**.
2. Select the transaction.
3. Click **Refund** (full or partial).

The refund is processed through Stripe automatically. You do not need to log into Stripe separately.

## How does monthly billing (aliquot) work?

When a parent joins mid-month, the system can calculate a prorated first payment based on the remaining sessions in that month. This is called **aliquot** billing.

- **Aliquot ON:** First payment is adjusted for the number of sessions remaining. Subsequent months are the full fixed amount.
- **Aliquot OFF:** Every payment is always the same fixed monthly amount, regardless of when the client joins.

Choose the option that fits your business model. Most clients prefer aliquot OFF for simplicity during launch, and turn it ON later.

## Can I retrospectively generate invoices?

Yes. You can disable automatic invoice generation during launch, accept bookings and payments, and then generate invoices later once your accounting settings (e.g., VAT rates in Xero) are fully configured.

## How do I handle a client who forgot to use a discount code?

**The client can usually apply it themselves.** Send them back to their profile to pay the outstanding balance — the payment screen has a discount code field. See [applying a code after booking](discounts-and-sibling-pricing-faq.md#can-a-client-add-a-discount-code-after-they-have-already-booked) for what they will see and when the field appears.

If that is not possible — the booking is already paid in full, or the code no longer applies — reduce the next instalment by the discount amount and send the client a note explaining the adjustment. That is simpler than editing past payments.

## How do I mark a booking as paid when payment was received outside the system?

If a client paid by direct bank transfer or you credited them manually, you can adjust the payment status in their booking detail. Go to **Bookings → Detail → Payments** and record the manual payment to clear the outstanding balance.

## When should I use "Edit payment" vs "Refund"?

Use **Edit payment** for corrections — for example, when the amount is wrong or a payment was assigned to the wrong booking. Use **Refund** only when you are actually returning money to the client.

Using **Refund** incorrectly (e.g., to zero out a manual entry) creates phantom transactions that appear in your financial reports and distort totals. If you need to correct or move a payment between bookings, a debt correction is the preferred approach.

<!-- REVIEW: Support tickets confirm "Edit payment" is accessed via the transaction list → More → Edit payment. Verify current UI label matches. -->

## Do I need a separate payment template for every programme?

No. This is the most common source of confusion when setting up payments.

A payment template defines **when and in how many parts** a client pays — monthly, quarterly, annually, after N sessions, or a fixed number of instalments. It does **not** contain the price. The amount comes from each programme's own price setting, and any discount on the template is calculated as a percentage or fixed sum off that price.

So if you run six programmes and want to offer monthly, quarterly and annual payment on each, you create **three templates, not eighteen**. You create them once under **Settings → Billing & Payments → Payment schedule templates**, then switch them on for each programme under **Programmes → programme → Settings** → the **Price** tile → **Price and payment** → Payment Frequency.

Each programme keeps its own price. The same "Monthly" template produces different instalments for a €300 programme and a €450 one.

You only need more templates when the **terms** differ — for example a 5% early-payment discount on one group of programmes and 10% on another, or a sibling discount variant. Different prices alone never require a new template.

See [Payment templates creation](../guides/payment-templates-creation.md) for the full setup.

## What happens to payment schedules when I copy bookings to a new term?

Payment schedules are **not** automatically carried over when you copy bookings to a new term. Because the client did not go through the booking form and select a payment template, the system does not assign one.

After copying bookings, you must manually apply the correct payment template to each booking. Without this step, the system calculates the price as the base rate multiplied by the number of sessions, which may differ from the expected instalment amount.

<!-- REVIEW: Bulk activation of payment templates after copy is requested frequently — check if a bulk-apply feature has been added. -->

## How does pro-rata (aliquot) pricing work for late bookings?

When a client registers after the term has started and aliquot pricing is enabled, the system calculates the price as:

**remaining sessions ÷ total sessions × full price**

This adjusted price is then split according to the active payment template (e.g., monthly instalments). Zooza supports four calculation methods — session-based, day-based, no value, and full price — each suited to different business models.

**"Total sessions" means the sessions in the billing period, not in your course.** This is where the number usually stops making sense. A four-week course priced at €52 sitting inside a September–October billing period is measured against every session in that period — nine of them, not four — so a parent joining for the last four sees €52 ÷ 9 × 4 = €23.11 and you see a price you never set.

If the figure on the booking form is lower than your price and you cannot see why, check the billing period on the class before anything else. Either shorten it to match the course, or switch aliquot off so everyone pays the full amount whenever they join.

For full configuration details and common scenarios, see [Late bookings (pro-rata management)](../guides/late-bookings.md).

## Why does the payments dashboard only show 10 unpaid bookings?

The **Unpaid Bookings** widget on the Payments dashboard displays only the first 10 unpaid bookings as a quick overview. It is not intended to show every outstanding balance.

To see the full list of unpaid bookings:

1. Go to **Bookings**.
2. Use the status or payment filter to show only unpaid or partially paid bookings.
3. The filtered list shows all matching bookings with full pagination.

## "Remains to be paid" is far higher than what is actually overdue — is it wrong?

Almost certainly not. The two numbers count different things, and the big one counts more.

**Remains to be paid** is every payment you have issued and not yet received. It makes no
distinction about dates: a payment due next March and a payment that was due in August
both sit in it, as does anything still in **Awaiting payment**, where the client is
inside their grace period and has done nothing wrong. It is what the term owes you.

**Overdue** is only the subset whose due date has passed.

So a figure like "3 overdue totalling P600, but P1,250 remains to be paid" is the normal
shape of a healthy term, not a sign of a problem. The gap between them is future income.

Two more things worth knowing:

- **It is worked out fresh every time the page loads.** Nothing is cached, so it always
  reflects the bookings as they are now. Change a payment and reload — the total moves.
- **Cancelled and deleted bookings do not count towards it.** Once a booking is cancelled,
  its unpaid scheduled payments stop being money owed and drop out of the total. If the
  figure fell and you did not take a payment, look for a cancellation.

To see what makes up the number, go to **Bookings** and filter by payment status, or open
a booking's **Payments** section where each scheduled payment is listed with its own
status and date.

## How do I set up a Netflix-style recurring membership?

For ongoing memberships where clients pay monthly and stay enrolled indefinitely (e.g., football club, dance studio, gym), use the **Membership** price type with automatic late booking approval.

1. Set the programme price type to **Membership**.
2. Under **Late bookings**, select **Automatically confirmed**.
3. Set `Aliquot price calculation` to **Full programme price**.
4. Uncheck `Include Initial Full Scheduled Payment` so new joiners are not charged a full instalment immediately on top of their first scheduled payment.
5. Create a monthly payment template with `Day of the month when the payment is due` set to **0** (charges on the same day each month that the client joined).

For the full step-by-step guide, see [Membership Subscription Setup](../guides/membership-subscription-setup.md).

## Why does the QR code in my payment email not work?

The QR code in payment emails pulls recipient details from your **billing profile**. If the profile name does not match the bank account holder name, some banking apps will reject or fail to process the QR code when scanned.

To fix this:

1. Go to **Settings → Billing & Payments → Invoice profiles**.
2. Open the relevant billing profile.
3. Verify that the **account holder name** and **IBAN** match your actual bank account details exactly.
4. Save and resend the payment notification to the client.

For full details on billing profiles, see [Billing and invoicing](../setup/billing-and-invoicing.md).

## Why is there no QR code at all in my payment emails?

If the QR code is completely absent from payment instruction emails (not just broken when scanned), the most likely cause is a missing IBAN or SWIFT/BIC in the billing profile.

Check these in order:

1. **Billing profile has no IBAN** — Go to **Settings → Billing & Payments → Invoice profiles**, open the active profile, and confirm that **IBAN** and **SWIFT/BIC** are filled in. Both are required for the QR code to generate.
2. **Programme uses a different billing profile** — If the programme has its own billing profile assigned (in **Programme → Settings → the **Price** tile → **Price and payment** → Invoicing**), check that profile's IBAN and SWIFT/BIC too.
3. **Template does not include the QR code tag** — Open **Communication → Templates** → the relevant payment template. Confirm the template body contains the `*|QR_CODE|*` tag. If it was removed or never added, the QR will not appear.

> QR payment codes are currently available for accounts based in SK, CZ, and other SEPA markets. If your account is in a different region, the `*|QR_CODE|*` tag may not generate an image regardless of the settings.

## How do I set up billing profiles and invoicing?

Go to **Settings** → **Billing**. There you can enable automatic invoice generation, set up your default billing profile (company name, IBAN, address), and create additional profiles for multi-entity businesses. Each programme can be assigned a specific billing profile. For the full setup guide, see [Billing and invoicing](../setup/billing-and-invoicing.md).

## Can I generate an invoice manually for a single booking?

Yes. Open the booking detail, click **Show payments**, and in the **Invoices** section click **Generate invoice**. Select the billing profile to use and confirm. The invoice is generated immediately and emailed to the client. This works regardless of whether automatic invoice generation is enabled.

> **Warning:** Clicking **Generate invoice** always creates a new invoice. If you need to change the price, discount, or other booking details, use **Edit** on the booking — do not click Generate invoice again. Clicking it a second time creates a duplicate (including a €0 invoice if the booking has no outstanding balance at that moment).

## The booking shows a payment but the invoice leaves it out

Nearly always the invoice's **date range**, not a missing payment.

An invoice collects the payments that fall inside a period, and when you open it for
editing there are **two date pickers** that set that period. A payment that arrived before
the start, or that was moved onto this booking from another one and kept its original
date, sits outside the window and is not counted — so the invoice shows a balance still
owing while the booking's payment list plainly shows the money.

**What to do:** open the invoice, widen the two dates until they cover the payment, and
save. If every payment is visible on the booking and the invoice still misses one after
that, send support the booking — at that point it is worth a look.

This comes up most after moving a client between classes, because the payment travels to
the new booking while keeping the date it was originally made.

## I accidentally generated a duplicate or €0 invoice — what do I do?

This typically happens when **Generate invoice** is clicked after a price or discount was already adjusted, or clicked more than once.

**Zooza does not delete invoices or generate credit notes.** Handle the correction in your invoicing system:

- **Fakturoid / Számlázz** — issue a cancellation (storno) invoice against the incorrect one, or delete it if it has not been sent yet.
- **Xero / Abra Flexi / Smartbill** — void or delete the incorrect invoice in that system.

Correcting it in your invoicing system has no effect on the Zooza booking — the payment record and balance stay as-is.

**To avoid duplicates:** if you need to change a price or apply a discount after a booking is created, always use **Edit** on the booking — not Generate invoice.

![Screenshot — payments and billing faq](../../assets/images/payments-and-billing-faq-01.png)

## What is the difference between automatic and manual invoice generation?

**Automatic** — Zooza issues the invoice itself, emails it to the client with the PDF
attached, and files it in their profile. **Manual** — you generate invoices one at a time from
the booking. You can use both: leave automatic generation off while you set up, and switch it
on later.

## Automatic invoices only cover payments that arrived automatically

This is the answer to "automatic invoicing works sometimes and not others", and it is not
intermittent at all — it is this rule.

An invoice is issued automatically only when Zooza itself recorded the money:

| How the payment arrived | Automatic invoice? |
|---|---|
| Card or payment gateway | **Yes** |
| Direct Debit | **Yes** |
| Matched from a bank statement, bank connection or the email parser | **Yes** |
| Imported from a CSV statement | **Yes** |
| **You ticked it as paid in the admin** | **No** |

A payment you record by hand stays outside automatic invoicing. Nothing is issued and nothing
is sent, unless you ask for the invoice at the moment you record it or generate it afterwards
from the booking.

> **So if your invoices are patchy, check how those payments got onto the bookings.** An
> account where the office marks transfers off by hand will have invoices for its card payers
> and none for everybody else — which looks like a broken feature and is a working one.
>
> The fix is usually to stop recording transfers by hand: connect the bank, or set up the
> email parser, and the payments then arrive as automatic ones and invoice themselves. See
> [Inbound payments](../guides/inbound-payments.md).

## When exactly does the automatic invoice go out?

Two moments, each its own switch under **Settings → Billing & Payments → Invoices**, in the
**Automatic invoice generation upon payment** block (which starts with **Enable automatic
invoice generation** — without that nothing below it applies):

| Switch | When it fires |
|---|---|
| **Debt is fully paid** | When the booking has nothing left outstanding |
| **Down payment is paid** | When the deposit lands, before the rest is due |

**Only the first is the normal case.** An invoice is issued when the booking owes nothing —
so on an instalment plan that is once per instalment, each time the balance returns to zero,
and a booking can therefore carry several invoices. A deposit on its own does **not** produce
an invoice unless you turn the second switch on.

That is the other half of "we paid a deposit and got no invoice". The money is there; the
trigger was not asked for.

> You can also restrict automatic invoicing to course bookings only, or to product orders
> only. See [Which paid orders to invoice automatically](../setup/billing-and-invoicing.md).

## Does Zooza support credit notes or debit notes?

- **Credit note** (reduces the original invoice — e.g. correcting an overcharge, issuing a partial refund on an invoice)
- **Debit note** (increases the original invoice — e.g. charging an additional amount not included originally)

Zooza does not have a dedicated **credit note** or **debit note** button. What is available depends entirely on which invoicing system you use:

| Invoicing system | Fix a wrong invoice | Credit note | Debit note |
|---|---|---|---|
| **Zooza built-in** | Edit the invoice (date, period, description only) — does not change the payment | Not supported | Not supported — increase the debt on the booking instead |
| **Xero** | Edit or void in Xero directly; create a credit note in Xero | Supported in Xero | Supported in Xero |
| **Abra Flexi** | Edit or delete in Abra Flexi | Supported in Abra Flexi | Supported in Abra Flexi |
| **Smartbill** | Edit or delete in Smartbill | Supported in Smartbill | Supported in Smartbill |
| **Számlázz** | Cannot modify — issue a cancellation (storno) invoice and reissue a new one | Storno invoice in Számlázz | Not applicable — issue a new invoice |

### If you are VAT-registered, decide your credit-note process before you need it

**This is the one to read if refunds are ever going to be part of your year.** The gap is
not a bug and it is not going to close: Zooza processes the refund and leaves the accounting
document to your accounting system, because what a valid credit note has to contain differs
by country.

It becomes expensive when it is dealt with late. A VAT-registered operator who refunds
through the year and raises nothing at the time ends up with months of refunds posted as
bulk entries, which then have to be unpicked into individual credit notes — a job an
accountant charges for, and one you cannot safely do yourself afterwards because it
double-counts the refund and the VAT.

So, on the day you process your first refund:

1. **Ask your accountant who raises the credit note** — you, in the invoicing system, or them.
2. **Agree how they get told.** Zooza will not tell them. The refunds export from
   **Settings → Billing & Payments → Invoices** is the practical handover.
3. **Raise it per refund**, at the time, not in a batch at the quarter end.

> **A read-only Xero connection cannot create credit notes.** If your plan is to automate
> this against Xero — with an AI assistant or anything else — check that the connection has
> write access first, or the plan will not work.

### The client cancelled and wants their money back — in what order?

A refund usually needs three separate things doing, and only one of them happens in Zooza.

1. **The credit note is raised outside Zooza** and sent to the client, per the table above.
2. **Record the refund on the booking in Zooza.** For anything not taken through a payment
   gateway this is an administrative entry only — **no money moves**. Put a note on it
   saying you sent the money back by hand, so the next person reading the booking knows
   the transfer already happened.
3. **Then cancel the booking.** That frees the seat and stops the automatic emails — the
   reminders and notifications that would otherwise keep arriving for a client who has
   left. A cancelled booking still exists and can be reactivated.

> **Cancel rather than delete.** Deleting takes the payment history with it out of your
> reports, and that history is the record of a refund you have just issued. Deleting is
> for bookings created in error or duplicated — never for one that carried money. See
> [What does "Cancelled" mean — and is it the same as deleted?](registration-status-faq.md#what-does-cancelled-mean--and-is-it-the-same-as-deleted).

> **Important:** Changes made to invoices in external systems (Xero, Abra Flexi, Smartbill, Fakturoid, Oblio) do **not sync back to Zooza automatically**. Use the manual refresh button on the invoice in Zooza to pull the latest state. Zooza always keeps the original invoice reference it generated.

### To fix a wrong invoice — general process

1. Identify which invoicing system you use (**Settings → Billing & Payments → Invoices**).
2. If using **Zooza built-in**: click the pencil icon next to the invoice on the booking detail. You can correct the period, date, payment method, and description. This does not change the payment amount.
3. If using an **external system**: open the invoice in that system and apply the correction there (edit, void, credit note, or storno — depending on the system). The corrected version will not appear in Zooza.
4. If the payment amount itself needs to change, adjust the debt on the booking in Zooza separately — see [Edit payment on booking](../guides/edit-payment-on-booking.md).

### To increase the amount owed (debit note equivalent)

Zooza does not issue debit notes. To charge a client an additional amount:

1. Open the booking detail.
2. Adjust the outstanding debt manually — see [Edit payment on booking](../guides/edit-payment-on-booking.md).
3. If an invoice is required for the additional amount, generate a new invoice for that booking once the additional payment is recorded.

## Does Zooza support e-invoicing (e-faktúra)?

Not in the legal sense used by the new government mandates. Zooza generates **PDF invoices** — through a built-in engine or through your connected accounting system. It does not generate structured `EN 16931` / Peppol XML invoices, send them over the Peppol network, or report invoice data to a tax authority. A PDF emailed to a client does not satisfy a structured e-invoicing mandate.

If you do need structured e-invoices, they have to be issued by an **invoicing service that supports e-invoicing**, connected to Zooza as your invoice engine. Tell us which service you use — if it is not on our list yet, we can look at adding it as an integration.

See [Government e-invoicing mandates and Zooza](../setup/e-invoicing-mandates.md) for who the mandates actually cover. Short answers: [E-invoicing FAQ](e-invoicing-faq.md).

## Slovakia's 2027 e-invoicing mandate — do I need to do anything?

Probably not. From 1 January 2027 the Slovak mandate applies to **VAT-registered businesses invoicing other businesses (B2B) or public bodies (B2G)**. Invoices issued to a parent or participant as a private individual are B2C, which is **explicitly excluded**. If all your Zooza invoices go to individuals, nothing changes for you.

You do need to plan if you are VAT-registered in Slovakia and invoice companies — corporate training, an employer paying for a place — or invoice schools and municipalities. Those invoices must be issued through a service that supports e-invoicing (an accredited Peppol provider), not through Zooza's built-in invoicing. Tell us which service that is and we can look at connecting it as an invoice engine. Note that from 2027 every Slovak business, including non-VAT payers, must be able to **receive** an e-invoice.

Full country-by-country breakdown: [Government e-invoicing mandates and Zooza](../setup/e-invoicing-mandates.md). This is general information, not tax advice — confirm your obligations with your accountant.

## What happens to a client's scheduled payment when I cancel a session?

It depends on the payment type:

- **Pay-as-you-go** — the system automatically removes the payment obligation for that session. The client's next scheduled payment is reduced by the session unit price. No action is needed from you.
- **Fixed monthly / instalment plan** — cancelling a session does not automatically reduce the client's payment. Use **Adjust session payments** from the Calendar bulk edit to manually credit the affected clients. See [Session payment adjustments](../guides/session-payment-adjustments.md).

In both cases, the client is **not notified automatically** when their payment amount changes due to an adjustment.

## Can I manually credit or debit a client's scheduled payment?

Yes. Open the booking, go to **Payment plan**, and click on the specific scheduled payment. In the **Adjustments** section, enter a positive amount (credit — reduces what they owe) or a negative amount (debit — increases what they owe), add a description, and click **Save**.

For the full walkthrough, see [Session payment adjustments](../guides/session-payment-adjustments.md).

## Can I credit multiple clients at once after cancelling a session?

Yes, using bulk edit in the Calendar:

1. Go to **Calendar** and select the cancelled sessions.
2. Click **Bulk edit** → check **Adjust session payments**.
3. Select **Credit sessions**, set the amount, and confirm.

Zooza applies the credit to the next scheduled payment for each affected client. See [Session payment adjustments](../guides/session-payment-adjustments.md).

## What if a client has no upcoming scheduled payment when I apply a bulk credit?

If a client's payment plan has already ended or all their scheduled payments have been processed, the adjustment cannot be applied and is skipped for that client. You will need to handle any compensation for those clients manually (e.g. by recording a manual payment or issuing a refund).

## Can I reverse a manual payment adjustment?

Yes. In the **Adjustments** list on the payment detail, click **Reverse** next to the adjustment. A new entry with the opposite amount is created. The original adjustment remains visible in the list for the audit trail.

You can only reverse manual adjustments. Automatic adjustments (generated by session bookings or cancellations in Pay-as-you-go) are managed by the system.

## Why are payment reminder emails arriving in the middle of the night?

Payment reminder emails (unpaid debt, upcoming payment, missed payment) are sent as part of a **nightly batch process**. This means they can arrive at any time between midnight and approximately 6:00 AM — depending on the volume of emails being processed that night.

The sending time is **not configurable**. You cannot set a specific hour for when these emails go out.

**What you can do:**

- Add a note to the email template acknowledging it was sent automatically overnight, so clients are not alarmed by the timestamp. Go to **Communication → Templates**, find the relevant payment notification template, and add a line such as *"This reminder was generated automatically and sent during off-hours. Please do not reply to this email."*
- If the late-night delivery is causing significant client complaints, consider disabling the reminder type entirely and using a different follow-up workflow.

## Why is my client receiving a payment reminder before the due date?

Zooza can send an **"upcoming payment"** notification a set number of days *before* a scheduled payment becomes due. This is separate from the overdue reminder sent *after* the due date.

If clients are receiving reminders 1–3 weeks before they need to pay, this is likely the "upcoming payment" notification being triggered.

**To turn it off or adjust it:**

- **Globally:** Go to **Settings → Billing & Payments → Payment settings** and disable or adjust **Notify before a scheduled payment is issued**. Set the number of days to a smaller value, or turn it off entirely.
- **Per programme:** Go to **Programme → Settings → the **Price** tile → **Price and payment** → Payment Reminders** and adjust the reminder schedule for that programme.

> **Note:** This setting controls notification at the programme level. You cannot turn off reminders for a single client — only globally or per programme.

## Can I change the invoice buyer (orderer) on an existing invoice?

Yes. Zooza stores buyer (orderer) details per client and lets you update them and regenerate invoices without creating duplicates.

**To correct the buyer on an existing invoice:**

1. Open the client's profile in **Clients** and find the **Invoice Buyer Data** section.
2. Edit the existing buyer profile or add a new one (e.g. to switch from personal name to company name).
3. Go to the booking → **Invoices**, click the edit icon next to the invoice, and select the updated buyer profile.
4. Click **Regenerate invoices** to apply the change.

> **Supported engines:** Invoice regeneration is available for **Faktury Online** and **Xero** only. For other engines, update the invoice manually in your accounting software.

A client can have multiple buyer profiles — useful when the same person registers on behalf of different companies. Each registration tracks which buyer profile was used.

For the full workflow, see [Invoice buyer data](../guides/invoice-buyer-data.md).

## The price on the booking page is higher than expected — why?

The most common cause is a misconfigured **sessions per month** setting in the payment plan. Zooza uses the sessions-per-month count to calculate the monthly fee displayed to the parent. If this number is set too high (for example, 15 instead of 4), the displayed price will be a multiple of your intended monthly amount.

**To fix it:**

1. Go to **Settings → Billing & Payments → Payment schedule templates** and open the relevant payment plan.
2. Check the **Sessions per month** (or billing sessions) field.
3. Correct it to the actual number of sessions per billing period (e.g. 4 for a weekly class).
4. Save and verify the price on the booking page.

> **Note:** Changing this setting does not affect existing bookings or payment plans already assigned to clients — only new bookings will reflect the corrected price.

## How do I forecast income for the next term?

Use the **Payment Insights → Forecast** view, not the Scheduled Payments report:

- **Scheduled Payments Overview** (`Sales & Payments → Scheduled payments overview`) — shows payments that are already scheduled and their current status (Scheduled / Processed). This is useful for tracking what has been charged, not for projecting future income.
- **Payment Insights → Forecast** (`Sales & Payments → Payments → Reports → Insights and Trends`) — shows a monthly forecast based on active payment templates. This reflects expected income assuming current bookings and payment plans remain unchanged.

> **Note:** The forecast is based on active payment plans only. Trial bookings, pay-as-you-go sessions without a payment plan, and any bookings with no payment template assigned are excluded. The forecast also doesn't account for future cancellations or new enrolments.

## Can I use multiple invoice profiles for different programmes?

Yes. Go to **Settings** → **Billing** → **Invoice profiles** and click **Add**. Each profile is a legal entity with its own company details, bank accounts and invoice numbering. Set a profile on a programme, class or booking in its **Invoicing** card. If nothing is set, the level above applies, and ultimately the default invoice profile.

## How do I download a large number of invoices (e.g. for Pohoda)?

For accounting software imports (such as Pohoda), you need invoices as individual files, not a single combined PDF.

**Option 1 — ZIP download from the UI:**

1. Go to **Sales & Payments → Invoices**.
2. Apply a date filter to limit the batch (e.g. one month at a time).
3. Click **Download all** — this downloads all filtered invoices as a ZIP archive containing individual PDF files.
4. Import the PDFs into Pohoda (or your other accounting software) from the ZIP.

> **Tip:** If you have hundreds of invoices, split into monthly batches. Very large single downloads (several hundred invoices at once) can time out in the browser.

**Option 2 — API export:**

If you regularly need bulk exports, use the Zooza API:
- `GET /v1/customer_invoices` — list invoices with date/status filters
- `GET /v1/customer_invoices/download` — download invoice files

Contact Zooza support or your account manager to get API credentials and documentation.

> **SK:** Na hromadné stiahnutie faktúr (napr. pre import do Pohody) choďte na **Predaj a platby → Faktúry**, nastavte filter dátumu a kliknite **Stiahnuť všetky**. Stiahne sa ZIP so samostatnými PDF súbormi. Pri veľkom počte odporúčame stiahnuť po mesiacoch — väčšie dávky môžu vypršať.

## Does Zooza support in-person (POS) card payment terminals?

No. Zooza is an online management and payments platform — it does not provide, integrate with, or manage physical card payment terminals (POS devices).

**What Zooza handles:**
- Online card payments via Stripe (client pays through the booking form or client profile)
- Bank transfer via QR code or reference number (variabilný symbol)
- Manual payment recording (cash, bank transfer, etc. — you record it in the booking, Zooza does not process it)

**What Zooza does not handle:**
- In-person card terminals (mPOS, standard POS)
- Apple Pay / Google Pay at a physical location
- Cash register software

**For SK businesses subject to the cashless payment acceptance requirement (zákon o povinnej bezhotovostnej platbe — effective 1.3.2026):**

The obligation to accept cashless payments at a physical location applies to in-person transactions. Zooza's online payment infrastructure (Stripe, bank transfer) fulfils the cashless requirement for **online bookings and transactions**. However, if you accept in-person payments at a venue (e.g. at the door, at the reception), you need a separate POS solution.

Zooza does not provide or recommend a specific POS provider. Contact your bank or a payment provider (e.g. GP Webpay, Tatra banka mPOS, SumUp, iZettle) for in-person card acceptance.

> **SK:** Zooza nespravuje POS terminály. Pre fyzické platby na mieste (zákonná povinnosť od 1.3.2026) je potrebný samostatný POS terminál cez vašu banku alebo platobného poskytovateľa. Zooza pokrýva len online platby (Stripe, bankový prevod, QR kód).

## How do I set up a down payment (deposit) together with a payment plan?

A down payment (deposit) and a payment plan can be used together. The down payment is collected immediately at booking; the remaining balance is then split according to the payment plan you configure.

**Setup:**

1. Go to **Programme → Settings** → the **Price** tile → **Price and payment**.
2. Under **Price**, set your total price and select a payment plan (e.g. monthly instalments).
3. Under **Down payment**, choose **Fixed amount** or **Percentage** and enter the value.
4. Save.

**How it works:**
- The down payment becomes due on its own date — see *When the deposit has to be paid* below. It is not always "immediately".
- The remaining balance is split into instalments according to the payment plan schedule.
- The total charged = down payment + all instalments. Make sure these add up to the full price.

## When does the deposit have to be paid?

You choose. The deadline is not fixed to the moment of booking, which is the assumption behind most "why is the deposit already overdue" questions.

In **Programme → Settings** → the **Price** tile → **Price and payment**, under the down payment fields:

| Field | What it does |
|---|---|
| **Down payment due date type** | Either **After booking was created** or **Before the programme starts**. |
| **Due days** | The number of days. It is counted from whichever of the two you picked. |

So *After booking was created* + `5` means the deposit is due five days after the parent books. *Before the programme starts* + `14` means it is due a fortnight before the first session, no matter when they booked — which is usually what you want for a camp or a course people book months ahead.

**What the deadline actually controls:** until it passes, a booking whose deposit is paid shows **Down payment paid**. Once it passes with the deposit unpaid, the booking switches to **Unpaid**.

> **If you set the deposit as a percentage**, the **Cap down payment at** field puts a ceiling on it in absolute terms. Leave it at `0` for no limit — otherwise an expensive programme can produce a deposit larger than you intended.

Unpaid deposits are not cleared up by themselves. If you want bookings that never pay to disappear, that is a separate setting — see [Automatically cancel unpaid registrations](../guides/auto-cancel-unpaid-registrations.md).


**Common problem — double charge on the first instalment:**

If the down payment and the first scheduled instalment fall on the same day, the client may appear to owe both at once. To avoid this:

- Set the first instalment start date to a date *after* the down payment is due.
- Or use a **Fixed amount** down payment equal to the first instalment, and start the payment plan from the second month.

**Common problem — down payment not appearing in email templates:**

Use the `*|DOWNPAYMENT|*` dynamic tag in your booking confirmation template to show the deposit amount. See [Dynamic tags](../guides/dynamic-tags.md).

## Can a client pay only the deposit when they book?

Yes, since 22 November 2026, as long as they are paying online.

Under the payment method the booking form shows two options with their amounts: **Pay the full amount**
(preselected) and **Pay deposit**. If the client picks the deposit, that is the only amount charged at
booking, and the summary shows the rest as due later.

You do not have to switch this on. It appears by itself whenever the programme has a down payment, the
client picked card, online transfer or direct debit, and the deposit comes out above zero. It is hidden
for cash and for bank transfer with instructions, because nothing is charged online there anyway.

The remainder is collected exactly as before: the booking sits at **Down payment paid**, and your
payment reminders and payment links chase the balance. See
[Price and payment setup](../guides/price-and-payment-setup.md).

## Can I delete or edit a row in the payment transaction log?

No. The transaction log on a booking (the list of debt and payment movements) is an append-only record. Individual rows cannot be deleted or edited.

The log is visible only to admins — clients see only the final balance, not individual log entries.

If you added a manual correction by mistake and want to bring the balance back to zero, add a second corrective entry (e.g. a refund of the same amount). This is the only way to reverse a manual correction. The original entry stays in the log as an audit trail.

## A client has a credit on their booking — what does it mean and what should I do?

A **credit** on a booking means the client has paid more than the total amount owed (overpayment). The excess amount is stored as a credit on that booking.

**Where to see it:** Open the booking → **Payments** → the credit is shown on the payment tile.

**What you can do:**

1. **Apply to a future invoice** — if the client has upcoming scheduled payments, the credit is automatically offset against them. No action needed.
2. **Refund manually** — if there are no future payments, you can refund the excess amount to the client. Go to **Bookings → Payments → Refund** and enter the credit amount. For bank transfer clients, process the transfer in your bank separately and record it in Zooza.
3. **Keep it on account** — if the client will have future bookings, you can leave the credit and apply it to the next registration manually.

> **Note:** A booking credit (from overpayment) is different from an **Entry pass credit** (prepaid session bundle). Do not confuse the two — they are managed in different places.

> **SK:** Preplatok na registrácii znamená, že klient zaplatil viac, ako mal. Kredit sa zobrazuje na platobnej dlaždici v registrácii. Ak nemá ďalšie plánované platby, vráťte preplatok ručne (bankový prevod) a zaznamenajte ho ako platbu v Zooza.

## Can I cancel a payment plan outright?

Yes, since the end of October 2026. Before that the only ways out were deleting instalments one at a time or applying a different plan on top, and entry-pass renewals could not be stopped at all.

On the booking's payment plan screen, use **Cancel payment plan**. The confirmation spells out what happens, and it is worth reading rather than clicking past:

![A booking's payment plan: the template used and total, Change, Pause plan and Cancel payment plan, and the instalment table with separate Scheduled for and Due date columns](../../assets/images/payment-plan-cancel-and-dates.png)

- **All future instalments are cancelled** and nothing more is billed under this plan.
- **The amount not yet billed is not charged** and does not become debt.
- **Debt already billed and still unpaid stays owed.** Cancelling the plan is not a write-off.
- **Payments received, card charges already in progress, and entry passes already issued are not affected.**

It cannot be undone — to start again you apply a plan, you do not resume the cancelled one. The cancelled plan stays visible in the plan history.

**On a booking there is also an optional "Also reset the charged amount".** That sets what this booking has been charged to zero so you can enter the correct debt by hand in **Payments** afterwards. Payments already received stay where they are and show as credit until you add the new debt. The registration fee and any discounts are *not* reset.

Use the reset when the plan was applied by mistake and the figure it produced is wrong. Leave it off when the plan was right and the client is simply leaving — then the billed debt should stand.

> **This is not the same as pausing.** A paused plan collects nothing but is still there and resumes; a cancelled one is finished.

## What does pausing a payment plan do?

**Nothing is collected, and the instalments move — they are not skipped and not collected in a
lump on resume.** Use **Pause plan** on the booking's payment plan tab; **Resume plan** starts it
again.

| While paused | |
|---|---|
| Collection | Nothing is charged, including any card or Direct Debit collection |
| An instalment that comes due | Moves one slot forward — to the plan's next billing date |
| Reminders | None go out. They resume with the plan |
| The parent's total | Unchanged. The schedule stretches, the amount does not shrink |

So a month's pause on a monthly plan pushes every remaining instalment a month later. When you
resume, collection continues from the next instalment, and the parent is never billed twice for
the pause.

> **Pausing past the end of the class loses the money.** Instalments that get shifted beyond the
> class's last session are **cancelled**, not kept. On a class that ends in March, a pause long
> enough to push February's instalment past March means that instalment is never collected. If
> the class is ending soon, reschedule the individual payment instead of pausing the plan.

**Zooza also pauses plans by itself** when the booking has an unpaid balance. That one says *the
client has an unpaid balance* as its reason and **resumes on its own** once the balance is
cleared — there is nothing to press. A pause you applied says *someone paused it by hand* and
waits for you.

> **There is no scheduled pause.** You cannot say "pause until 6 January"; you pause now and
> resume when you want it running again. For a known break — a holiday shutdown — it is often
> simpler to move the affected scheduled payments to the date you want them collected.

## Every instalment after the first says Cancelled and nobody cancelled them

Zooza stopped the plan, and since November 2026 it tells you why rather than leaving you
with a row of cancelled instalments and no explanation.

A payment plan only runs while the booking and the class can carry one. If that stops being
true, the overnight job cancels the instalments that have not been billed yet. The plan now
carries a status, shown on the plan:

| Status | What it means |
|---|---|
| **Active** | Running normally. |
| **Paused** | Collecting nothing, still there, will resume. |
| **Finished** | Every instalment was billed. The plan ran its course. |
| **Replaced** | A different plan was applied over it. |
| **Cancelled** | Stopped before the end — either by somebody, or by the rule below. |

When Zooza stopped it, the reason is written out beside the status:

- **Stopped because the booking is no longer enrolled**
- **Stopped because the class is no longer active**
- **Stopped because the class has ended**

> **The usual cause is applying the plan at the wrong moment.** A plan put on a booking that
> is not yet properly enrolled is cancelled by the overnight job hours later — and moving the
> booking to Enrolled afterwards does not bring the instalments back. Zooza now refuses to
> create a plan in that situation instead of accepting one it is about to kill: a booking
> that is not enrolled, a class that is archived, inactive or already over, a lead-collection
> class, or an archived programme.

A stopped plan's instalments can no longer be edited, and Zooza says so on the payment
itself rather than letting you change something that will not take.

**To start again, apply a plan.** A stopped plan is not resumed — same as a cancelled one.

## Does editing a payment template change plans that are already running?

**No — not since late October 2026.** When a plan is applied to a booking it takes a copy of the terms it was created with: the schedule type, the frequency, the due day, the amount, and whether it was priced by block. Editing the template afterwards changes what *new* bookings get, and leaves running plans alone.

This matters in two places where it used to bite:

- A running membership's future billing periods no longer change under the customer when somebody tidies up a template.
- A booking's order summary keeps saying what the client actually agreed to, even after an admin edits the class's period amount or number of units.

Plans created before this change read their terms live, as they always did. If you need an older plan on the current terms, apply the template again — see [An existing client's plan shows different dates from the template preview](#an-existing-clients-plan-shows-different-dates-from-the-template-preview).

> **The other side of the same change:** because a plan now carries its own terms, an admin can apply a template the class does not offer — the **Show all plans** switch on the New payment plan screen. Applying one that way does not add it to the class or put it on the parent booking form; the booking form is still held to the templates you have deliberately offered to clients.

## Why does my payment plan only show 3 upcoming instalments?

This is expected behaviour. When Zooza generates a payment plan, it creates a maximum of **3 months of instalments at a time**. Each night, the system checks existing payment plans and adds the next instalment when the current one is approaching its due date.

**Example:** A 7-instalment plan (e.g. 7 × P500) will initially show only 3 instalments. The next instalment is added automatically overnight, so the plan gradually fills in over time. You do not need to do anything — the remaining instalments will appear as the schedule progresses.

If you need to review the full schedule for a specific booking, open the registration detail and click **Show payments → Payment plan** to see all planned instalments, including those not yet generated.

## One client pays a different monthly amount — do I have to set it every month?

No. You set it once on that booking and it then runs on its own, exactly like everybody
else's plan. There is no monthly admin.

Open the booking → **Payment plan** → **New payment plan**.

![The New payment plan screen: a payment set-up strip, the first-payment date choice, the list of plans, the amount choice, and a live preview with the dated instalments](../../assets/images/new-payment-plan-screen.png)

The strip across the top tells you what you are working with — the class, the **unit
price**, the **sessions total** and the **booking balance** — and the **Preview** panel
on the right recalculates as you change anything, showing the **first payment**, how many
**sessions** it covers, the **recurring** amount, and then every instalment with its date.
Read the preview before you commit; it is the whole point of the screen.

**First scheduled payment date** — three buttons: **Today**, **Next session** (it names
the date), or a **Custom date**. **Include full start date** decides whether the first
period is charged whole or pro-rated.

**Payment plan** — the plans this class offers, one marked **★ Preferred**, each showing
its terms underneath (*on day 1*, *at next anniversary · 10% discount*) and its family.
**Show all plans** is the switch that matters here: turn it on and you can apply a
template the class does not offer. Doing that does not add it to the class and does not
put it on the parent booking form.

**Amount** — **As per plan** takes the figure from the template; **Installment amount**
lets you type what this family actually pays each time. Use the second when the agreement
was a monthly figure rather than a total. There is a **Registration fee** field beside it.

Then **Create payment plan**, and it generates its own instalments from there on.

> **A typed instalment amount ignores template discounts.** You are stating the final
> figure, so no discount is applied on top. If the discount is the point, put it in the
> template or in the [loyalty programme](../guides/loyalty-program.md).

> **Expect a rounding notice.** Where the split does not divide cleanly, Zooza warns that
> instalments were rounded to two decimal places and tells you the resulting total — so
> you can check it is the number you meant before creating the plan.

**Changing one instalment later** is a separate thing: use **Modify scheduled payment** on
the instalment itself. Once a plan is active, **Modify debt** only adjusts the *current*
scheduled payment — it does not re-spread the change across the whole plan.

**If you cannot create a plan at all** and the booking says no templates are assigned to
the class, that is the cause: a booking can only use a payment plan when its class has at
least one payment template on it. See [Payment templates](../guides/payment-templates-creation.md).

## Where do I create payment plan templates — is it on the programme or on the class?

Payment plan templates (payment schedules with instalments) are created and managed at the **programme level**, not at the class level.

**To create or manage a payment template:**
1. Open the programme.
2. Go to **Settings** → the **Price** tile → **Price and payment**.
3. Under **Payment templates**, create or edit the templates you want to offer.

**At the class level**, you can only enable or disable which of the programme's payment templates are available to clients booking that specific class. You cannot create a new template from within a class.

> **Note:** Selecting a template on a class ("class → Price & Payments → apply template") only works when the programme already has templates configured. If no template appears to select, go to the programme first and create the template there.

## Can I change or cancel the "Awaiting payment" deadline on a specific booking?

Yes. The "Awaiting payment" period (default: 15 days) can be changed or cancelled per booking:

1. Open the registration (booking) detail.
2. Go to the **Payments** section.
3. Click the **Awaiting payment** deadline date.
4. Change the date or remove it entirely.

The global default (15 days) is set in **Settings → Billing & Payments → Payment settings**. Changing it per booking only affects that one booking — other bookings are not affected.

![Screenshot — payments and billing faq](../../assets/images/payments-and-billing-faq-02.png)

## Some of my courses run 5 months and others 8 — how do I set that up?

Make the length part of the **programme**, not of the template, and the problem goes away.

Payment templates live on the programme and are shared by every class in it. So two courses with genuinely different commitments belong in **two programmes**:

1. Create a programme for the 5-month courses and one for the 8-month courses.
2. On each, build the template it needs — a periodic plan with a fixed number of instalments is usually the honest shape here: **5 instalments** on one, **8** on the other.
3. Put the classes under whichever programme matches their commitment.

The template then divides the course price into that many instalments and stops by itself at the end. You can still offer more than one option inside a programme — pay in full with a discount, pay monthly — because that is a choice about *how* to pay the same total, not a different commitment.

**What does not work** is one programme with both lengths and a template per class. A class can only switch on or off the templates its programme already defines; it cannot define its own. See the next question.

> **Check what the client is actually agreeing to.** Where the commitment is a contract term rather than just a payment rhythm, keep them in separate programmes even if the price per session is identical — the number of instalments is what the parent sees and remembers.

## Can different classes within the same programme have different payment plans?

Not independently. Payment plan templates are defined at the **programme level** and shared across all classes in that programme.

**What you can control per class:**
Enable or disable which of the programme's templates are available for that specific class. For example, Class A can offer "monthly instalment" while Class B offers "full payment" — as long as both templates are already defined at the programme level.

**What you cannot do:**
Define a completely separate payment schedule, amount, or billing cycle per class within the same programme. The template pool is shared.

If two classes genuinely need different payment structures (different price, different billing frequency, or different instalment logic), they should be placed in **separate programmes**.

> **Note:** Applying a payment template at the class level ("class → Price & Payments → apply template") only selects from existing programme templates. It does not create a new template.

## Can I apply a payment plan template to an open course or one-time event?

No. Payment plan templates with scheduled instalments are designed for **Fixed Period** and **Membership** course types. They cannot be applied to **Open courses** or **one-time events** — these course types expect a single full payment at the time of booking, not an ongoing instalment schedule.

When viewing a payment plan template in **Settings → Billing & Payments → Payment schedule templates**, the template detail shows a preview of which course types it is compatible with. If your programme is set to an incompatible type, the template cannot be selected.

**To offer instalment payments:** make sure the programme type is **Fixed Period** or **Membership**, not Open course.

## What is the "outstanding amount" on a booking?

When a booking is created, an amount owed (debt) is set at that moment based on the programme price. This amount tracks whether the booking is paid or not.

If the programme is free, the outstanding amount is zero. Importantly, the outstanding amount does **not** change automatically if you later adjust the programme or class price. Changing the price only affects future bookings — existing bookings keep their original outstanding amount. This is intentional: if the amount changed retroactively, historically settled bookings would appear as unpaid even though the client already paid the correct amount at the time.

As a result, the outstanding amount on a booking does not always match the current programme price.

## Why does my invoice show a different company than before?

Two things changed when your account moved to the new billing model, and both make previously disagreeing screens agree:

- **A booking paid by another booking now invoices under the payer's entity.** If a booking's payments are managed by a sibling booking, invoicing and payment instructions follow the booking that actually pays.
- **A product's invoice profile is now used for invoicing too.** Before, the booking widget honoured the profile set on a product while the invoice quietly used the company default. Now the product's profile wins in both places.

Neither changes anything about payments already received. If the resulting entity is not what you want, set the profile you need on the product, or on the managing booking.

## Why did the IBAN in a payment email change?

The IBAN in payment instructions, on the QR code, on the invoice and in bank matching all come from the same place now — the bank account resolved for that booking. Previously these were worked out separately and could disagree, so one of them was showing an account you did not intend.

Check which account applies in the **Invoicing** card on the booking: it names both the invoice profile and the bank account, and which level each came from.

## Why can't I use the same IBAN on two invoice profiles?

Because incoming money has to be attributable to one legal entity. If two entities shared an IBAN, Zooza could not tell which of them received a transfer.

Add the account to the profile that really owns it. If both entities genuinely collect to one account, invoice both under the profile that owns it, or open a second account.

## A booking has no invoice profile picker — why?

That booking's payments are managed by another booking, so it does not choose its own entity — the whole group invoices under the profile of the booking that pays. Open the managing booking to change it.

## Can I move a booking to another class without changing its invoice profile?

Yes — an explicit invoice profile set on a booking is sticky. Moving the booking to another class or programme does not clear it. If a moved booking invoices under an unexpected entity, check whether it holds its own override in the **Invoicing** card and reset it to inherit.

## Why does my client's payment plan start from their original registration date instead of today?

Payment plans in Zooza are tied to the date the client first registered, not the date the plan was manually created or modified. This is intentional: the plan reflects the client's full payment history for the booking.

If the start date is incorrect for your purposes, you can adjust individual payments manually. Go to the booking detail, open the **Payment plan** tab, and edit the due dates on the relevant scheduled payments.

## What does "Ignored" mean on an inbound payment?

An **Ignored** inbound payment is one that Zooza received from the bank but deliberately did not process. This happens in two situations:

1. **Duplicate detection (deduplication)** — The payment notification arrived more than once (for example, the bank resent the same notification). Zooza's deduplication agent recognises that it has already processed an identical payment (same amount, same reference, same date) and marks subsequent copies as Ignored to avoid double-matching.
2. **Manual ignore** — An admin explicitly marked the payment as Ignored. This is typically done for payments that arrived in error, need to be handled outside Zooza, or belong to a different system.

An Ignored payment is not lost — it stays in **Sales & Payments → Payment reconciliation** with an Ignored status and is visible to admins. If an inbound payment was incorrectly marked as Ignored (for example, by a misconfigured AI rule), you can review and reprocess it.

To investigate why a payment was ignored: go to **Sales & Payments → Payment reconciliation**, find the payment, and check its status details. Also review **Sales & Payments → Payment reconciliation → AI rules & filters** to confirm no rule is excluding this payment type.

## Does the "X days after registration" due date setting apply to payment plan instalments?

Yes, from July 2026. Previously, the **"due X days after registration"** setting (configured under **Programme → Settings → the **Price** tile → **Price and payment** → Payment reminder settings**, mode: after registration) only applied to single-payment programmes. For instalment plans, the first payment's due date was set to the class start date regardless of this setting.

Now the first instalment's **due date** is set to `registration date + X days`, matching how single payments already worked. Subsequent instalments follow the payment plan schedule as normal — their due dates are unaffected.

**Note:** The first payment debt is still created immediately at booking time. Only the **due date** displayed on the payment plan and used for overdue calculations is affected.

## Related

- [Stripe payments FAQ](stripe-payments-faq.md) — card payment setup, disputes, and Stripe-specific questions
- [GoCardless FAQ](gocardless-faq.md) — direct debit setup and mandate management
- [Billing periods](../setup/billing-periods.md) — how billing periods work and how to configure them
- Payment labels and drawers — organise payments with labels
- [Edit payment on booking](../guides/edit-payment-on-booking.md) — reading and managing the payment card
- [Billing and invoicing setup](../setup/billing-and-invoicing.md) — invoice generation, numbering, VAT
- [Set up invoice profiles and bank accounts](../setup/invoice-profiles-and-bank-accounts.md) — legal entities and the accounts that collect payments
- [Choose which invoice profile applies](../guides/invoice-profile-overrides.md) — inherit and override per programme, class or booking
- [Government e-invoicing mandates and Zooza](../setup/e-invoicing-mandates.md) — the Slovak 2027 rule, B2C exclusion, and what to do if it applies to you
