---
title: Payment templates creation
slug: payment-templates-creation
type: guides
product_area: Payments
sub_area: ""
audience:
  - admin
tags: ["attendance", "billing", "booking", "client", "communication", "discount", "import", "instructor", "invoice", "location", "payment", "programme", "role", "session", "subscription", "transfer", "widget"]
status: published
source_legacy_path: legacy/0086_Welcome to Zooza.html
source_language: en
needs_screenshot_replacement: true
last_converted: "2026-12-20"
related_articles: ["price-and-payment-setup","membership-fee-setup","automatic-payment-reminders","session-payment-adjustments","billable-sessions","payments-and-billing-faq"]
---
<!-- REVIEW: add all types of prepaid payment frequencies -->
# Payment templates creation

Within the payment templates, you have several options on how to use them for your programmes and clients. Please refer to [the instructions for](http://zooza.online/sk/support/druhy-platieb-za-kurz/) more information.

## Usage

For a practical application of the different payment types, here are some examples.

## Language programmes

I am an organizer of language programmes that last the whole school year, i.e. from September to June of the following year. I want to allow clients to pay for the programme monthly, semi-annually, or in one lump sum for the entire year, as it suits them according to their means. I want to provide an incentive discount for paying in advance for the entire programme. For such a programme I will set up the following templates:

1. Periodic payment in advance with no discount – monthly. It will be used for regular monthly payments for the programme, which will go out to the client on the day of the month that you can choose.
2. Periodic payment in advance with a smaller discount – semi-annually. It will be used to pay for the programme in two scheduled payments. If the client chooses this payment, he will have a discount of, for example, 5% on the programme, which will be automatically calculated from the price of the programme.
3. One-off payment in advance with a larger discount. It will be used to pay for the programme for its entire duration, i.e. the whole year. If the client chooses this payment, he will have a discount of, for example, 10% on the programme, which will be automatically calculated from the price of the programme.

## Children programmes

I am an organizer of exercises for children, which have a duration of one semester. I want to allow parents to pay for the programme in 3 scheduled payments or in one lump sum for the whole duration of the programme, as it suits whom. I want to provide an incentive discount for paying in advance for the entire programme. I also want them to have the option of a discount if they have and enrol more children. For such a programme I will set up the following templates:

1. One-off payment with discount. It will be used to pay for the entire duration of the programme if the parent registers only one child. I will set a smaller incentive discount, for example 3%.
2. One-off payment Siblings with a discount of, for example, 20%. It will be used to pay for the entire duration of the programme, in case a parent registers more than one child. The discount is automatically calculated from the price for 2x programme price You need to set up the option to add a person at the programme level – online booking.
3. Periodic payment for a fixed number of scheduled payments without discount. It will be used for payment divided into 3 equal parts, in case the parent enrols only one child. Here I have no reason to give a discount.
4. Periodic payment for a fixed number of scheduled payments, Siblings with a discount of, for example, 10%. It will be used for payment divided into 3 equal parts, in case a parent enrols more than one of his/her children. The discount is automatically calculated from the price for 2x programme price and divided into 3 parts. You need to set up the option to add a person at the programme level – online booking.

## Set up payment templates

In order to set up payments on a programme, you need to create payment templates first. To set them up, proceed as follows:

- Click on the Settings tab in the left menu and then click on the Payments

![Screenshot](../../assets/images/payment-templates-creation-02.jpg)
- To add a new payment template, click the Add button at the top of the screen and fill in the required parameters for the template

![Screenshot](../../assets/images/payment-templates-creation-03.png)
- Select one of the options as required:
- One-off payment – you have the option to set up a one-off payment for the programme. For example, if a client chooses a programme that lasts half a year, but
does not want to pay monthly, they choose to pay for the entire programme
at once. For such a payment you can give a discount either none, in EUR or as a percentage.

![Screenshot](../../assets/images/payment-templates-creation-04.png)
- Periodic pre-paid payment – you have the option to set whether the programme can be paid gradually, i.e. in frequency. Here you select from the options – Monthly, Quarterly, Semi-annually, Annually, **By block** (a payment is created at the start of each [block](blocks-creation.md) — use this when your blocks *are* the billing periods), After N sessions (the number of sessions after which the next scheduled payment for the programme will be issued), Fixed number of scheduled payments (the number of scheduled payment into which the price for the programme will be divided).

> **When your modules do not line up with calendar months**, these last three are the
> ones to reach for. A course sold in fixed modules bills cleanly **By block**. A
> client attending four sessions a month billed **After N sessions** with N=8 gets a
> payment roughly every two months, without you working out dates. **Fixed number of
> scheduled payments** divides a known total — but be careful with it once people
> start joining mid-course, because the count was fixed for a full-length enrolment.The programme provider has the option to grant a discount for this type of payment either none, in EUR or as a percentage.
![Screenshot — payment templates creation](../../assets/images/payment-templates-creation-01.png)
![Screenshot — payment templates creation](../../assets/images/payment-templates-creation-02.png)

- Periodic payment paid in arrears according to attendance
	- This option allows you to charge clients based on their actual attendance. The system creates and sends scheduled payments only after the client has attended the required number of sessions, depending on the frequency you set. There are two possible modes:

	1) Periodic frequency (e.g., monthly)
		When using a time-based frequency:
			- When attendance is recorded, the system creates a scheduled payment for the next anniversary date of the frequency (e.g., next month).
			- Each time attendance is marked as *“attended”*, the amount on that scheduled payment increases.
			- When the scheduled payment's date arrives, it is processed during the nightly job and the client receives the payment request. At this moment, the booking receives the corresponding outstanding balance.
			- If the client does not attend any session within the chosen frequency period (e.g., no attendance in a whole month), no scheduled payment is generated.

	2) After N sessions (e.g., payment after every 2 sessions)
		When using a frequency based on a number of attended sessions:

		- When attendance is recorded, the system creates an scheduled payment one year ahead.*(This is only a placeholder date — it will be adjusted once the required number of attendances is reached.)*

		- Each time an attendance is marked as *“attended”*, the amount on that scheduled payment increases.

		- When the required number of attended sessions (N) is reached, the scheduled payment is rescheduled to “today” and will be processed during the nightly job. At this moment, the booking receives the outstanding balance.

		- If the required number of attendances is reached multiple times on the same day(example: frequency = every 2 sessions, and 4 sessions are recorded in one day),then multiple scheduled payment will be created on that same day.

		![Screenshot](../../assets/images/payment-templates-creation-06.png)

Save the template by clicking the *Save button.*


Note: If you use discounted payment templates, you can find a clear list of them in the Payments - Discounts section.

![Screenshot](../../assets/images/payment-templates-creation-08.png)

## The day it is due and the day it is created are not the same day

This is the single most asked question about payment templates, and the behaviour is
correct — it just is not obvious.

**You set the due day.** *Day of the month when the payment is due* on the template. Say
you set the 15th.

**Zooza creates the instalment earlier than that.** The template shows you both dates:

> **Payment created** → *N days* → **Due date**

`N` comes from **Settings → Billing & Payments → Payment settings → Payment acceptance
policy → `Days before booking is marked unpaid`**. The template links straight to it with
**Change notification & due-date settings**.

**Left at 0 — which is how most accounts are set up — instalments are created 15 days
before they are due.** So a payment due on 15 November is created on 31 October. That is
what you are seeing, and it is not a mistake in your template.

![Payment created and Due date shown side by side on a payment template, with the gap between them in days](../../assets/images/payment-created-due-date-strip.png)

> **The two dates in that picture are the same, and that is the confusing part.** The strip
> repeats the number in your settings exactly as it stands, so an account left at 0 is drawn
> as *Payment created → 0 days → Due date*. The instalment is still created 15 days earlier
> than the due date — the picture is the one place that does not say so. If you want the
> strip to match what actually happens, type **15** into the field instead of leaving it at
> 0; nothing about the dates changes, only the drawing.

What happens on each of the two dates:

| Date | What happens |
|---|---|
| **Payment created** | The debt appears on the booking. The client is asked to pay — the payment request email goes out, their profile shows the amount, the QR code works. A stored card or direct debit starts collecting from here. |
| **Due date** | The last day for the money to arrive. After it the booking moves from *Awaiting payment* to *Unpaid* and the overdue warning goes out. |

So the gap between the two is **how long the parent has to pay**. There is no separate
"how many days to pay" field — that number is the gap.

### "I want the request at the start of the month, due by the 15th"

That is the default, and you very likely already have it:

- *Day of the month when the payment is due* = **15**
- days before the booking is marked unpaid = **15** (or 0, which means 15)

The request then goes out on the 31st or the 1st and the money is due on the 15th. If you
want a different pair — say asked on the 20th, due on the 1st — set the due day to 1 and
the days to 11.

> **Changing the number afterwards does not touch instalments that already exist.** The
> Payment settings screen has an **Update planned instalments** action that brings upcoming
> ones in line with the current setting. It is safe: due dates do not change — only the
> date the payment is created and the date of the advance notice move.

## Split payment before the class start — selling months ahead

A fourth template type, added in November 2026, for businesses that open bookings long
before the class runs. Instead of tying payment to attendance, it spreads the fee over the
months **leading up to** the class, so a family booking a September course in January pays
monthly and is fully paid by the time it starts.

Until now the only up-front option was the whole amount in one payment, which puts people
off booking early.

**Select `Split payment before the class start`** as the template type. It has two settings
of its own, on top of the payment day of the month:

| Field | What it does |
|---|---|
| `Deadline for the last installment (days)` | How many days **before** or **after** the class start the final installment may fall due. Pick **Before the class start** or **After the class start** beside it. The same deadline applies to every class using this template. |
| `Minimum number of installments` | How many monthly installments must still fit before the deadline for the plan to be offered at all. |

### How the instalments come out

The first is due at booking. The rest land on your chosen day of each following month, up
to the deadline. **The later somebody books, the fewer instalments they get** — and the
larger each one is, because the total does not change. The amounts are equal, always
monthly, and the total is the price of the sessions that client is booked into, priced
exactly as a normal course fee.

### What your clients see, and when

While enough instalments still fit before the deadline, this plan **replaces** the class's
other instalment plans for clients — they see the split payment rather than the monthly or
quarterly options. Once too few fit, the ordinary plans come back.

**A one-off payment plan is always shown**, alongside it, at every point. Somebody who just
wants to pay the lot can always do so.

> **You can always apply any plan yourself.** The swap above governs what clients are
> offered in the booking form. As an admin you can put a booking on any of the class's
> plans at any time, deadline or no deadline.

### Three limits worth knowing before you build it

- **One per company.** There can be only one split payment template in the whole account,
  which means at most one per class.
- **Course-fee programmes only.** It does not apply to pay-as-you-go or membership
  programmes — "pay it all up front" has no meaning when the total is not known yet.
- **The per-class override resets on save.** You can change `Minimum number of installments`
  for an individual class on its Price tab, but saving the template pushes the template's
  value back into every class. Set the template first, adjust classes afterwards.

Nothing here changes what happens if somebody cancels partway through. Refunding prepaid
instalments is the same decision, with the same tools, as it has always been.

## Monthly gave me nine instalments with odd amounts, not eight round ones

This catches people out every autumn, and it is not a fault.

**Monthly divides the term payment by the number of months in which the class has sessions** — not by the number of months you think of the course as running. A school-year course that finishes in the first week of June touches nine months, October to June, so a fee of €344 comes out as nine payments of €38.22 instead of the eight round amounts you had in mind.

Two ways to get the instalments you wanted:

1. **Use a fixed number of scheduled payments instead.** Set the count to 8 and the fee is split evenly into eight, whatever the calendar does. This is the simpler fix and it is what most providers want when they say "monthly" — they mean "eight payments", not "one per month that contains a lesson".
2. **Keep Monthly, and stop June counting.** Mark the June sessions as not billable. They stay in the timetable and attendance and reminders work for them as normal — they simply do not count towards the payment schedule, so the fee spreads across October to May. See [Billable sessions](billable-sessions.md).

> Pick the second one only if the June sessions genuinely are not being paid for. If they are part of what the parent is buying, the first option is the honest one — the money is the same either way, but the booking then says so.

### The other cause: the first session falls before the first billing period

Same symptom, different mechanism, and this one has nothing to do with how many months
contain sessions.

A prepaid template billing on the **15th** divides the course into periods running from
one 15th to the next. Each instalment pays for the lessons in its own period, in advance.
So a course whose first lesson is on **7 November** has a paid session sitting *before*
the first period even starts. Zooza will not leave a paid session uncovered, so it
creates **one extra payment** for it — and eight instalments become nine.

**To stop it happening on new bookings**, set the template so that:

- the payment is created on the **1st** of the month,
- it covers the **whole calendar month**,
- it is **due in 15 days**.

Every calendar month is then paid in advance on its own, from its first day. The lesson on
7 November falls inside the November payment, no extra payment appears, and nothing needs
touching by hand.

**Bookings you have already corrected by hand are fine as they are.** If you set a custom
date and a total that covers the whole course, leave them alone — with one warning below.

#### "29 of 30 sessions covered" is not money going missing

On a hand-adjusted plan you may see fewer covered sessions than the class has. It means
only that the first lesson falls before the first instalment. Attendance still holds every
session, and the total you set still pays for all of them.

> **Do not click "Restore to …" on a plan you have adjusted by hand.** It recalculates the
> amount down to the sessions the instalments cover — so a plan deliberately set to cover
> 30 sessions gets rewritten to the 29 it technically spans, and the client is short a
> lesson's worth of fee.

### Changing a plan without deleting the booking

A payment plan can be edited at any point while the booking is active, so a client who
changes their mind about a 5-month or 8-month commitment does **not** need their booking
deleted and re-made.

Open the plan on the booking and turn on the **Show all plans** toggle. The dialog opens
showing only some of the options; the toggle reveals the rest of the plans available for
that programme. Pick one, enter the amount and the date from which it should recalculate,
and Zooza works out the schedule from there.

### Re-applying a plan clears what was already charged

Applying a payment plan to a booking does not add to what is there. It **replaces
everything currently charged on that booking** with the new plan — including the
registration fee.

That is why a booking you re-planned suddenly grows entries nobody created by hand:

| Entry you see | Where it came from |
|---|---|
| **Correction payment** for the amount already charged | Zooza taking the old charges off |
| **Registration fee correction** | the same, for the fee |
| Two or three fresh instalments | the new plan |

The money is not lost and nothing was double-charged — the corrections cancel the old
charges, the new instalments take their place. But the booking's history is longer and
harder to read afterwards, so re-apply a plan when you mean to, not to nudge one
instalment.

Payments that have already been processed are not affected. Changing a plan only moves
what is still upcoming.

**And that is the half people get caught by.** The charges are reset; the **money already
received stays**. So a booking that was square before you re-applied a plan can come out the
other side reading **overpaid** — by exactly what the parent had paid so far.

Nothing is wrong with the payments. What is missing is the charge they were paying against.

So after re-applying a plan on a booking that has already had money on it:

1. Look at the balance. If it reads overpaid, the charge needs setting.
2. Edit the **total charge** on the booking's **Payments** tab to what the parent should have
   been charged to date.
3. The balance goes to zero, and from there each instalment the new plan runs adds to the
   ledger normally.

> **The warning Zooza shows you when you edit the total charge on a booking with an active
> plan does not block anything** and does not change the plan. It is a reminder that a plan is
> running, so you take it into account. Carry on.

### What gets collected is the balance, not the instalment

**Zooza never charges the instalment amount on its own.** When an instalment runs, it charges
**whatever the booking owes at that moment.**

Most of the time the two are the same number, which is why this goes unnoticed for months.
They come apart whenever anything else has happened on the booking:

| Situation | What is actually taken |
|---|---|
| Last month's instalment was never paid | This month's instalment **plus** last month's arrears |
| You lowered the total charge by hand | Less than the instalment, or nothing |
| You refunded without lowering the charge | The instalment **plus** the amount you refunded |
| A credit or discount was applied | The instalment less the credit |

This is almost always the answer to "why did Zooza take £120 when the plan says £60". Open
the booking and look at its balance on the day the payment ran, not at the plan.

It also means you can clear arrears by doing nothing: leave the unpaid amount where it is and
the next instalment collects both. Tell the parent first — a double-size Direct Debit arriving
unannounced is how a chargeback starts.

### An instalment cannot be set to zero, and a plan that reaches zero ends

New in December 2026, and it comes from the behaviour above.

**Editing or adding an instalment that would charge 0 or less is refused.** Zooza says the
amount has to be above zero and tells you that the way to stop charging is to cancel the plan.

**And because each month copies the last, a plan that reaches zero cancels itself.** On the
night the next instalment would have been created for nothing, Zooza creates no instalment and
ends the plan instead, recording that it ended because the charge had reached zero.

That is deliberate. A plan sitting at zero was generating an endless row of nothing-instalments
every month, which cluttered every booking it touched and occasionally produced a €0 invoice.

| What you want | What to do |
|---|---|
| Stop charging this family | **Cancel the payment plan**. The instalments stop; debt already billed stays owed |
| Skip one month | Keep the amount above zero, or cancel the single instalment rather than zeroing it |
| They pay nothing this period by design | Use the programme's aliquot setting **No value**, not a zero instalment |

> **A zero instalment that already exists is left alone** and processed as before. Nothing was
> cleaned up retrospectively, so you may still have some on older bookings.

### Each instalment copies the amount of the one before it

On a membership plan, the next month's instalment is written from the previous month's. It
takes its amount from there.

So **a single manual edit becomes permanent.** Change December from £34 to £25.50 because a
family missed two sessions, and January, February and every month after it is £25.50 as well.
Nothing shows you that this happened — the plan simply reads £25.50 from then on, and it looks
deliberate.

> **If a parent's amount is "wrong" and nobody can say why, look for one edited instalment
> some months back.** That is the usual cause, and it is far more common than a credit or a
> cancelled session.

To put it back, edit the **upcoming** instalment to the correct figure. From there the months
after it copy the corrected amount.

#### How do I change a membership price from now on?

**Edit the next instalment to the new amount. That is the whole job.** Every month after it
copies the figure, so one edit changes the price for good without touching the plan or the
template.

A worked example, because this is asked in exactly this shape: a client pays 545 a month, and
from December they should pay 450. Open the plan, set the **December** instalment to 450, save.
January 2027 and every month after it will be 450. Months already processed keep what they were
charged — they are history, and changing them would not take money back anyway.

| You want | Do this |
|---|---|
| A new price from a given month | Edit that month's instalment. Later months follow |
| One month cheaper, then back to normal | Edit that month, **then edit the month after it back** — otherwise the discount sticks |
| A different plan entirely | Apply a different payment template, rather than editing figures |

> **The second row is the one that goes wrong.** A one-off reduction looks finished when you
> save it, and it quietly becomes the new price.

### A plan starts on the day the booking was made

Not on the day the class starts. A parent who books three weeks before the first session
is three weeks into their plan on day one, so the first instalment is taken straight away
and the second can follow before the child has been to a single lesson.

Nothing is wrong when that happens — but if you would rather the instalments followed the
lessons, re-apply the plan from the date you want, and read the section above first so the
correction entries do not surprise you.

## Block pricing — a different price per number of blocks

On a **membership** template, each payment frequency carries a **Block pricing** button. It answers one question: what should somebody pay when they take more than one block?

Open it and you get a row per block count — *1 Block/s*, *2 Block/s* — and you set the membership price for each. A row left at **0** charges the full price for that count, and the template shows how many you have actually set, for example *"0 of 2 set"*.

Use it for a multi-day discount: Tuesday alone at one price, Tuesday plus Saturday at less than double. The customer picks their days on the booking form and the right figure applies by itself — no second programme, no discount code.

> **It lives on the template, not the class.** One template can carry this pricing for every class that uses it, which is the point — you set it once for a term rather than per group.

### How the first payment is worked out when you use block pricing

This is worth knowing, because the obvious guess is wrong. The first payment is **not** the
number of sessions multiplied by a per-session price.

Zooza takes the **monthly fee for the number of blocks the customer chose** and charges a
share of it. The share is:

> sessions the customer still has in the part month **÷** sessions in the **next full month**

The denominator is the *following* month, not the one they are joining. That is the part
nobody guesses, and it is where the odd amounts come from.

**A worked example.** A £80 monthly membership, one block, four sessions a month. A parent
books on 23 November with one session left in November (the 28th). December has a Christmas
closure, so it holds three sessions instead of four.

| | |
|---|---|
| First payment | £80 × 1 ÷ 3 = **£26.67** |
| Had December been a normal month | £80 × 1 ÷ 4 = **£20.00** |

The same single November session is worth £26.67 in one case and £20.00 in the other, purely
because of how many sessions December has. Nothing is misconfigured; the short month made
each remaining session a bigger share of it.

Doing it as a share rather than per session is deliberate — it keeps your multi-block
discount in the first payment too. If two blocks cost less than double one block, that saving
applies to the part month as well. And a part period is never charged more than a full one, so
a late joiner cannot end up paying more than someone who was there from the start.

> If you are explaining an amount to a parent and it does not match sessions times a price,
> this is almost always why. Open the booking's payment plan and compare the figure with the
> monthly fee for their block count.

### A plain membership is prorated differently from a block-priced one

Both are memberships, and they do not use the same arithmetic. This is the reason two
accounts can get different answers to the same question.

| Your template | First payment |
|---|---|
| **With block pricing** | The block price × (part-month sessions ÷ next-full-month sessions) |
| **Without block pricing** | Part-month sessions × the unit price, straightforwardly |

So "sessions times the price" *is* the right explanation — but only when you are not using
block pricing. The moment you set a price per block count, the share method above takes over.

### My plan has one more instalment than I expected

A class running February to June, billed on the 1st, and the preview shows **six** instalments
rather than five. Nothing is wrong, and the reason is worth knowing before you set up a term.

**If the billing day does not fall exactly on the day the plan starts, the first period is a
part period — and a part period is an instalment in its own right.** A plan that begins on
25 January with billing on the 1st runs 25 January → 1 February as its first period, and then
1 February, 1 March, 1 April, 1 May and 1 June. Six.

| Plan starts | Billing day | Instalments Feb–Jun |
|---|---|---|
| **1 February** | 1st | 5 — the start lands on the billing day, so no part period |
| 25 January, or any other date | 1st | 6 — the stub from the start to 1 February is the first one |

So the lever is the **plan's start date**, not the template. Start it on the billing day and the
extra instalment disappears; start it anywhere else and you get a part period whose price
depends on your proration setting (below).

> **Always read the preview before you apply a plan to a whole term.** It shows the number of
> instalments and the first and last dates. Checking one booking there takes a minute; finding
> out from a parent in March that everyone has an extra payment does not.

Note that this is a different thing from **Include Initial Full Scheduled Payment**, which adds
a *full* period to the first charge rather than creating an extra instalment.

### The four ways a part period can be priced

The method is a per-programme choice, not something the template decides. Open the programme
→ **Settings** → the **Price** tile → **Price and payment** → **Advanced settings**:

| Option | What the part period costs |
|---|---|
| **Automatically calculated** | By sessions, as described above. The usual choice. |
| **Calculated automatically by the number of days** | By days: a 15-day stub of a 30-day month is half the period's price |
| **Full programme price** | The full period, whenever they join — even on the last day |
| **No value** | Nothing. For an instalment plan, nothing is charged until the next period begins |

Alongside it sits **Include Initial Full Scheduled Payment**. With it on — and it is on by
default — the parent's first charge is the part period **plus** one full period. Switch it off
and only the part period is taken at booking, with the first full instalment following soon
after on its normal date.

Leaving it on is the safer default for cash flow; switching it off gives a lower, friendlier
first charge. Either way the total over the term is the same.

![Advanced settings on a programme's Price and payment screen: Late bookings, the four Aliquot price calculation options each with its explanation, the Include Initial Full Scheduled Payment switch and Payments are managed by registrant](../../assets/images/payment-templates-creation-36.png)

> This article previously sent you to an **Online registration** tile for these settings.
> They live under **Price and payment → Advanced settings**. Corrected 2026-12-14.


## Other template settings, template activation in programmes

In the payment settings, you can edit individual templates, set their visibility to clients/instructors or delete a template. You can also quickly and easily activate the template on the programmes of your choice. To change and modify the template or activate it on the programme, please follow these steps:

- Go to **Settings → Billing & Payments → Payment schedule templates** and click **Edit** on the template you want to change.

![The Payment schedule templates list: each template with its billing day and who it is visible to, and an Edit button](../../assets/images/payment-templates-creation-09.png)

Each row shows the template's name and type, when it bills — *Payment on the 1. of the month*, or *Scheduled payment at the time of the next anniversary* — and **Visible to**, with anyone it is hidden from struck through.

- In template editing you have the option to set the visibility of the template, i.e. what class of people will be able to use this template – Clients, Instructors or both.1. Clients – you choose the option to have the template visible to clients directly when they register on your site. 2. Instructors – visibility for instructors means that the instructor will also be able to assign bookings to a given template

![Screenshot](../../assets/images/payment-templates-creation-10.png)

- Below in the programmes section you have a list of your programmes and for each of them you can activate or deactivate the template

![Programmes card on a payment template: which programmes have the template active](../../assets/images/payment-templates-creation-11.png)

- When you make changes to the template, we recommend that you *Sync Settings.* This will ensure that any changes made to the template will also be reflected in programmes and classes where it has already been activated.


Note: If you have changed template settings, these will not automatically be transferred to the programmes where the template is applied. If you want all programmes to have their scheduled payment calendars set according to this version of the template, synchronize their settings. The system also keeps alerting you.

![Programmes card on a payment template with Activate and Change price type actions](../../assets/images/payment-templates-creation-13.png)

- Then *Save* the changes. Alternatively, you also have the option of using the *Delete* template

These payment templates created can then be used and inserted into your new or existing programmes/classes.

## Parents are not offered the payment option you set up

Two things decide whether a template appears on the booking form, and it is almost always
one of them. Check in this order before looking any further:

1. **Is the template activated for this programme — and does the class have it?**
   Activating a template lists it against the programmes it applies to, and a class
   created before that has to pick it up. If the class was set up first, activate the
   template and then **Sync settings** so existing programmes and classes take the change.
2. **Is it the right kind of template for how the programme collects money?** A programme
   charging a **term payment** needs a prepaid-style template; one running on **membership**
   needs a membership template. The two are not interchangeable, and a template of the
   wrong kind simply never appears — nothing warns you.

Only then check that the template's visibility includes **Clients** — a template visible
to instructors alone will not show on the booking form either.

If all three are right and it is still missing, send support the class and the template
you expect to see, rather than the booking form; those two are what we look at.

## Insert payment templates into a programme/class

The created payment templates need to be inserted into newly created or already existing programmes. The templates created in this way can be combined in the programmes according to your wishes and needs. This means that you can use multiple payment templates for one programme.

> **Three-step flow — required order:**
> 1. **Create templates** in **Settings → Billing & Payments → Payment schedule templates** (global library).
> 2. **Activate on the Programme** — go to the programme → **Price and payment** tile → enable the templates you want to offer. This step is mandatory and cannot be skipped.
> 3. **Optionally disable at the class level** — individual classes within the programme can disable specific templates if you do not want them offered for that particular class.
>
> There is no standalone "Apply payment template" shortcut at the class level that bypasses programme-level activation. If a template is not enabled on the programme, it will not appear as an option on any class within that programme.

## Insert templates into programmes

To insert templates into programmes, do the following:
- In the list of programmes, click on the name of the programme in which you want to add a template or check the activation of the selected templates
- In the *Price and payment* section, click the *Edit* button

![Screenshot](../../assets/images/payment-templates-creation-14.png)
- Below in the *Payment Frequency* section you can see which payment templates you have *Active* and which *Inactive*. *Active* payment templates are the ones highlighted in colour (yellow background under the text, blue knob)

![Screenshot](../../assets/images/payment-templates-creation-15.png)

1. If you wish to activate the template, click on the white *Active* button
2. If you wish to deactivate the template, click on the white *Inactive* button

## Within creating a new class

This selection of templates will appear in the menu when you create a class for the programme, where you again have the option to decide whether or not to enable this payment option. To activate the template on the class, click on the white *Active* button.

![Screenshot](../../assets/images/payment-templates-creation-16.png)

Then save your selection by clicking *Create*.

## When inserting into an existing class. Edit payment templates in existing classes

1. Select a class. In the *Payment Frequency* section, click the *Add Template* button. You will only see the ones that are activated on the programme.
 ![Screenshot](../../assets/images/payment-templates-creation-17.png)

2. When you click on the *pen icon*, you will be presented with the option to activate/deactivate the template. Then click on the pipe icon and the *Save* button at the end of the screen to confirm the changes you have made.
 ![Screenshot](../../assets/images/payment-templates-creation-18.png)

3. To delete a template from the class, click on the trash icon.

4. You can use the arrow keys to change the order of the templates and set them as you want them to appear in the booking form.
 ![Screenshot](../../assets/images/payment-templates-creation-19.png)

5. This selection of payment templates will then be displayed in the booking form on your website as follows:
 ![Screenshot](../../assets/images/payment-templates-creation-20.png)

The client has to choose one of the offered options and the final price for the programme is recalculated according to the client’s choice, if it is affected by this choice (if a discount has been set in the template).


Note: If a client registers for a programme that has already started and you have set up manual approval for late bookings in the programme settings, the payment type will not appear on their
booking. Such bookings are marked as late by the application and require manual editing.

1. Adjust the amount owed as needed or add a compliant payment template to your booking.
2. Manually change the booking status to **Registered** on the same day.

> **Important:** At midnight, the system runs an automatic check on payment schedules. Only payment schedules linked to bookings with **Registered** status are confirmed. If the booking remains in **Late registration** status, any manually applied payment schedule is automatically removed. Always change the status to **Registered** before the end of the day.

## Payment templates on booking

- Select the booking you want to edit.
- Under *Payments*, click *View Payments*

![Screenshot](../../assets/images/payment-templates-creation-22.jpg)

- In the *Payment Plan* section, click *Create* (if no scheduled payment plan has been set up on the booking) or *Change* (if a payment schedule has already been set up on the booking).

![Screenshot](../../assets/images/payment-templates-creation-23.png)

- This will open the settings for creating a payment plan. Select the options that suit you and click continue. If you enter a value in the **Booking Fee** field, it will be applied as part of the first scheduled payment – so the first scheduled payment will be increased by the value of the booking fee.

![Screenshot](../../assets/images/payment-templates-creation-24.png)

- Click the *Select* button next to the template you want to apply. Zooza will show you what the repayment amount is, how many repayments will be incurred, what the discount is and what the final amount paid by the client is after all repayments have been made. Then click *Continue*

![Screenshot](../../assets/images/payment-templates-creation-25.png)

- In the next step, check your settings and click *Continue*

![Screenshot](../../assets/images/payment-templates-creation-26.png)

- To apply the payment plan to a given booking, confirm your selection by clicking on the *Finish* button.

![Screenshot](../../assets/images/payment-templates-creation-27.png)


The payment schedule entered in this way will be automatically reflected in the client's profile and invoices for payments will be issued and notifications for payments will also be sent to the client based on this schedule.

### How to delete payment template on booking?

1. You can delete the set payment plan on the booking by clicking on the *Scheduled payments overview* button.
   <!-- screenshot outdated -->
 ![Screenshot](../../assets/images/payment-templates-creation-29.png)

2. Then click the *Delete* button. The booking reverts to a no-payment status.

![Screenshot](../../assets/images/payment-templates-creation-30.png)

## Payment Plan Preview

If you have multiple bookings with active payment templates, use the *Payments - Scheduled payments Overview* section for a better overview of the next scheduled payments issued.


This way you can quickly and easily track all active payments from the date you have selected.


For a quick search, you can use the filter that allows you to enter:

1. Client - to search for a specific client,
2. Status - you select whether the scheduled payments are scheduled or processed,
3. Scheduled Date - search for scheduled payments by date.


This way you can quickly and easily keep track of all active payments.

![Screenshot](../../assets/images/payment-templates-creation-32.png)

## Apply a payment template to the whole class

For each class, you can apply the payment template in one go:

1. Open the Class
 ![Screenshot](../../assets/images/payment-templates-creation-33.png)

2. Go to Price & Payments
3. Click Apply payment template
4. Set the amount (based on that class pricing)
5. Choose the start date (example: 1 January 2026)
 ![Screenshot](../../assets/images/payment-templates-creation-34.png)
6. Select which bookings/bookings it applies to (usually All)
 ![Screenshot](../../assets/images/payment-templates-creation-35.png)
7. Confirm and continue

## Payment templates and booking copy

When you copy a booking from one class to another (e.g., moving clients to a new semester), the payment template from the original booking does **not** carry over. The new booking receives the default payment template configured on the target class.

This means you must re-apply payment templates after copying bookings. You can do this either:

1. One by one — open each copied booking and assign the payment template manually (see [Payment templates on booking](#payment-templates-on-booking) above).
2. In bulk — use the **Apply payment template** action on the target class (see [Apply a payment template to the whole class](#apply-a-payment-template-to-the-whole-class) above).

<!-- REVIEW: Confirm whether "no template carries over" applies equally to both the Copy and Transfer registration workflows, or only to Copy. -->

## Visibility — who is allowed to use a template

Each template has a **Visibility** section, headed *Indicate who will be able to use this
template*, with a switch per role:

| Switch | What it allows |
|---|---|
| **Clients** | The template is offered as a choice in the online registration form |
| **Instructors** | An instructor can apply the template from the booking detail |

If clients report they cannot see a payment option during booking, that is this switch. Go to
**Settings → Payments**, click the pen icon next to the template, and check **Clients**.

### Turning Clients off does not touch anybody's existing plan

This is worth saying plainly, because the fear of it stops people hiding templates they ought
to hide.

**Clients = No removes the template from the registration form, and nothing else.**

- You can still assign it to a booking yourself, by hand.
- Bookings already on it keep their payment plan, their amounts and their scheduled payments,
  exactly as they are.
- Nothing is recalculated and no client is notified.

So a negotiated price, a sibling rate or a reduced monthly fee can safely be kept off the
public form while the families already on it carry on undisturbed. That is what the switch is
for.

> **Correcting an earlier version of this page** (2026-12-13), which also said this switch
> controls whether a client can see their plan's instalments and due dates in their profile.
> It does not — the switch governs who may *choose* the template, not what a client sees once
> they are on it.

## "Include the whole start date"

A checkbox you meet when applying a payment template, and one nobody can guess from
its label. It decides whether sessions falling **on** the date you chose are counted
into the price.

| Setting | What it counts |
|---|---|
| **Unticked** | Sessions on that date are **excluded**. Pick this when the client will not attend that day — a session at 17:00 on a date they join in the evening. |
| **Ticked** | Everything on that date **counts**, whatever time it is. |

So for a client starting on 1 January where a session also falls on 1 January: leave
it unticked and they are not charged for a session they will not attend; tick it and
they are.

## A membership stops when the class does — and does not start again

**Payments follow the class.** A membership plan keeps billing month after month while the
class still has sessions ahead of it, and the night it would create an instalment for a
period that starts after the class's end date, it creates nothing at all.

So a course running October to June bills through June and then stops by itself. It does not
keep charging in July.

> **This corrected an earlier version of this page**, which said a membership keeps billing
> until somebody stops it. It does not. Corrected 2026-12-13.

The final month is handled too. If the class ends partway through a billing period, that last
instalment is **prorated automatically** by the same rule as the first one — unless the
programme's aliquot setting is *Full programme price*, which charges the whole period.

### Extending the class afterwards does not restart the plan

This is the trap, and it is worth reading twice.

Once a plan has stopped because the class ended, **extending the class does not bring it
back.** Each instalment is written when the previous one runs; with no next instalment left,
there is nothing to run, and nothing starts the chain again. The booking stays active, the
plan still reads active, and no money is collected.

**How to tell.** Open the booking's payment plan. If it shows no upcoming payment, that
booking is not billing — whatever the class dates now say. A plan with nothing scheduled is
the symptom, and it looks exactly like a plan that has ended on purpose.

**How to fix it.** Re-apply the plan from the date you want billing to resume, then read
*Re-applying a plan clears what was already charged* above and check the total charge
afterwards.

**Where it bites hardest** is a summer break or a year rollover: you extend the classes in
September, the children come back, and a handful of families are never charged. Check the
plans, not the classes.

### Ending a membership deliberately

- **Cancel the booking** — future scheduled payments are removed; payments already received stay.
- **Edit the last instalment** in the booking's payment plan if you want a different final amount than the automatic part-month.

If the course has a clear start and end and you know the total, a **programme fee** template fits better: the total is divided into instalments and stops by itself.

> Related: with the anniversary date set to **0**, each client is billed on the day of the month they registered, so the payments are spread across the month. A fixed day (say the 1st) puts everyone on the same date, which is easier to reconcile and easier to explain. Neither has any bearing on tax or invoicing — it is an operational choice.

## Anniversary date on payment templates

For periodic (recurring) payment templates, the `anniversary date` determines the day of the month when scheduled payments are generated and sent to clients.

- If you set the anniversary date to the **1st**, scheduled payments are created on the 1st of each billing period.
- If you set it to the **15th**, scheduled payments are created on the 15th, and so on.

The anniversary date affects the entire payment schedule. For example, if a monthly template has an anniversary date of the 10th:

1. The first scheduled payment is scheduled for the 10th of the current (or next) month.
2. Each subsequent scheduled payment falls on the 10th of the following months.
3. The period covered by each scheduled payment runs from one anniversary date to the next (e.g., 10 January to 9 February).

If you accidentally set the wrong anniversary date (e.g., 10th instead of 1st), you need to update the template and then use **Sync Settings** to propagate the change to all programmes and classes where the template is active. Existing bookings that already have an payment plan may need to have their plan deleted and re-created to reflect the corrected date.

<!-- REVIEW: Confirm whether changing the anniversary date and syncing automatically updates existing installment plans, or whether each registration's plan must be manually re-created. -->
