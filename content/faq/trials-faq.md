---
title: "Trial Classes FAQ"
description: "Trials are configured per programme. Go to Programme → Settings → the **Trial** tile → **Trial settings** to enable them, and Programme → Automations → Trials to configure the rules."
slug: "trials-faq"
type: "faq"
product_area: "Bookings"
sub_area: ""
audience: ["admin"]
tags: ["registrations"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-20"
related_articles: ["trial-sessions", "trials-daily-business", "booking-form-settings", "sending-email-sms", "booking-faq"]
---

# Trial Classes FAQ


## How do I set up trial classes?

Trials are configured per programme. Go to **Programme → Settings** → the **Trial** tile → **Trial settings** to enable them, and **Programme → Automations → Trials** to configure the rules.

You can set:

1. Whether the trial is free or paid.
2. How many trial sessions are offered (usually one).
3. Whether trial dates are shown on the booking form (and how many days ahead).
4. Whether trial bookings count towards class capacity.
5. Whether a trial booking temporarily holds a spot in the class.

## What is the trial-to-enrolment flow?

The full automated flow is:

1. Client registers for a trial and receives a confirmation.
2. Client receives a reminder before the trial session.
3. The instructor marks attendance after the trial.
4. The system automatically sends a booking link offering full enrolment.
5. Follow-up messages encourage enrolment.
6. If the offer is not used, the trial is marked as **Trial Lost**.

## Trial option is not showing on my website — why?

Trial uses the same booking widget as regular enrolment. If the trial option is not visible to clients, check these four things in order:

**1. Trial is not enabled in programme settings**
Go to **Programme → Settings** → the **Trial** tile → **Trial settings** and make sure trial is turned on and fully configured — type (free/paid), length, session capacity, and which classes are included. If trial is not set up here, it will not appear anywhere regardless of other settings.

**2. Allow online booking is off**
Go to **Programme → Settings** → the **Booking** tile → **Online booking** and make sure **Allow online booking** is set to Yes. If this is off, the programme is hidden entirely.

**3. Booking Options Shown on Website excludes trials**
On the same screen, find **Booking Options Shown on Website**. If it is set to **Offer full programme booking only**, trials will not appear. Change it to one of:
- **Default – let customer choose** — shows both full enrolment and trial options
- **Trials only (if available)** — shows only the trial option
- **Trials or blocks (if available)** — shows trial and/or blocks
![Screenshot — trials faq](../../assets/images/trials-faq-01.png)

**4. No available trial dates**
If all classes are full (no free capacity for trials), there are no dates to display. Check the capacity settings in **Programme → Settings → the **Trial** tile → **Trial settings** → Session Capacity** and make sure there is either available class capacity or extra capacity reserved for trials.

---

## Clients are not receiving emails after their trial — why?

The trial follow-up emails (booking link, reminders, Trial Lost notification) are sent by the **Automation Settings** configured inside the trial settings. If nothing is being sent, work through this checklist:

**1. Automation is not set up or not activated**
Go to **Programme → Settings → the **Trial** tile → **Trial settings** → Automation Settings**. Check the **Automation status** — it must be **Set and activated**. If it shows **Not activated**, click **Edit** and switch it on.

![Screenshot — trials faq](../../assets/images/trials-faq-01.png)

**2. Attendance was not recorded**
The automation triggers only when the trial booking reaches the status **Trial Ended** — which happens when the instructor records attendance on the session. If attendance was not recorded, the automation never fires. Make sure the instructor marks each trial attendee on the session detail.

**3. Automation was set up after the booking was created**
If **The setting will only be valid for new bookings** is checked in the automation settings, bookings that were created before the automation was configured will not be affected. You need to contact those clients manually.

> **"Send booking link" is mislabelled — do not use it to stop the Trial Ended email.**
> Unticking it does **not** stop that email; it still goes out. What it actually does is
> switch off your two **follow-ups**, and because the auto-lost timer counts from the last
> notification sent, trials are then marked **Trial Lost sooner** than you intended. The
> booking's own timeline makes it worse by reporting that the booking link will not be
> sent, which is not what happens.
>
> **Until this is corrected, leave Send booking link ticked** and use **Send follow-up**
> on its own to control the follow-ups. To stop the whole chain for a programme, set
> **Automation status** to inactive — that is the switch that genuinely stops everything.
>
> *Verified in the source on 30 October 2026 and raised with the developers. We will
> rewrite this once the control is fixed.*

**What the automation sends (when active):**

| Step | What happens |
|---|---|
| Trial Ended | Sends a booking link email so the client can enrol in the full programme |
| **Send first follow-up after N days** | Sends a reminder if the client has not enrolled yet |
| **Send second follow-up N days after the first follow-up** | Sends a second reminder. Note it counts from the first follow-up, not from the trial |
| +N days after last notification | Changes status to **Trial Lost** (if Automatically transition trial to lost is on) |
| Trial Lost | Sends a notification to the client (if Send notification after trial lost is on) |

**A trial that was never resolved is tidied up separately.** The automation above follows
a trial that *ended* — attendance was recorded. A trial still sitting in **Trial started**
after the date it should have happened is a different case: nobody came, nobody marked
anything, and no follow-up will ever fire because the chain never started.

**Automatically mark abandoned trials as lost** closes those, with **Cleanup delay after
trial end (days)** deciding how long to wait first. Both are in the programme's **Trial**
tile, under **Automation settings**.

> **Set the delay generously.** An instructor who marks the register a few days late is
> normal, and a trial swept to Lost before they get to it takes a real prospect out of
> your follow-up with them none the wiser. The delay exists to cover exactly that gap.

![Screenshot — trials faq](../../assets/images/trials-faq-02.png)

**The wording of these emails is set once for the whole account, not per programme.**
**Trial Ended**, **Trial Follow-up** and **Trial Lost** are single templates in
**Communication → Templates**, where they are grouped by programme type — Full
programme, One-off event, Pay-as-you-go — rather than by individual programme. So editing
the Trial Ended text changes it for every programme of that type.

What *is* per programme is the timing and whether the automation runs at all: the
**Automation Settings** inside each programme's trial settings. Two programmes can send on
different schedules, or one can send nothing, while both use the same wording.

> **The moment you customise one of these templates, it stops translating.** Zooza's own
> default is served in the recipient's language; your edited version is one body, sent to
> everybody. If you have clients in more than one language, either leave the template
> alone or write it in a way that works for all of them.

**To make one email read differently per programme, use merge tags rather than
variants.** The trial emails carry the full set, including the programme and class name
and the session details, so a single template can name the right course for each
recipient. See [Dynamic tags](../guides/dynamic-tags.md).

> **Trial templates cannot be copied per programme, and that is deliberate.** Some
> template types — the booking confirmation, the lead email, the session notification —
> can have a variant pinned to one programme. The trial ones cannot: there is no **Make a
> copy** on them. Merge tags are the supported answer.

---

## If I manually change a trial status, does the client receive an email?

When you manually change a trial status (e.g. from **Trial ended** to **Trial won** or **Trial lost**), Zooza shows a **"Send confirmation email"** checkbox. You can choose whether to send a one-off email for that status change.

**Important:** Manually changing the status does **not** trigger the automated follow-up sequence. The automation (enrolment link + reminder emails) is only triggered when the instructor records attendance on the trial session. If attendance was not recorded and you changed the status manually, you need to send the enrolment link to the client manually via **Communication → Send message**.

---

## Why does it say "class full" when a trial client tries to enrol?

Trial bookings count towards class capacity. When the client finishes their trial and tries to enrol in the same class, the system may show "class full" because their trial seat is still counted. If you see this happening consistently, contact support — it may be a calculation issue that needs a fix on the backend.

## Can an admin manually create a trial booking?

Yes. The booking form is the usual route, but any booking can be turned into a trial from the admin:

**There is no screen that creates a trial from nothing.** A trial is always made out of a
booking that already exists, which is the thing most people are looking for and not
finding.

1. Get a booking first if there is not one — **Add booking** on the class, the booking
   form on the parent's behalf, or a lead who came in through a Lead collection class.
2. Open the booking. **If its status is already *Trial not started***, the main button on
   the header is **Choose trial date** — that is the whole job. It moves the booking into
   the class holding the trial and lets you pick the date in one go.
3. **Otherwise open More → Change status.** Below the status options there is a **Convert
   to trial** card, shown when the class supports trials. It warns that the action cannot
   be undone, and confirms with **Yes, convert to trial**.
4. Pick the session(s) the client will attend as a trial and confirm.

> **"Change status" moved on 27 October 2026.** It used to sit on the Registration card
> on the booking. The booking screen was rebuilt and every action — Enrol, Choose trial
> date, Copy, Transfer, Cancel, Delete, Change status — now lives in the header, with
> **Change status** always under **More**. If a colleague says the button has
> disappeared, that is where it went.

The session list you see as an admin is every upcoming session of that class with a free seat (up to 20). The customer-facing trial rules — "Sessions shown in form", the booking cut-off, extra-capacity-only seating — do not apply to you, because you are making a deliberate decision. Trials placed this way follow the trial automation (follow-up emails, Trial Lost) once attendance is recorded, exactly like trials booked online.

The same session picker appears when you **copy** or **transfer** a booking and set its
status to **Trial started** on the settings step — the route to use for a lead or an
already-enrolled booking.

> Until September 2026 the session picker sometimes did not appear (a fault, since fixed). Older help text saying "admins cannot create trials" was wrong.

## Can a parent cancel a trial booking, and is there a deadline?

Yes to both. A trial follows the same cancellation limit as any other session — the global one in **Settings → General → General**, on the **Settings for programmes** card — **Set a limit for cancelling a scheduled session** (see [Cancellation limit settings](../guides/cancellation-limit-settings.md)). There is no separate deadline for trials.

**Before the deadline** the parent sees a **Cancel** button in their profile and cancels normally.

**After it** the Cancel button is gone. In its place they get **Will not attend**, with the message: *"You can no longer cancel, but you can still make room for others if you let us know that you are not coming."* Using it tells you and frees the seat, but the parent gives up what a proper cancellation would have earned them: a paid trial is not refunded, and no make-up credit is created.

That is the trade deliberately: better to know in advance than to leave an instructor waiting for a no-show, but late is still late.

> **The client's profile shows only the trial session they booked**, not every upcoming session of the class. If you see the whole schedule there, you are looking at a display fault that was fixed on 25 September 2026 — reload and check again.

## A trial client who enrols ends up as a second customer record — why?

Because they were sent the **general sign-up link**. That link is a fresh sign-up: Zooza cannot tell the person is continuing from a trial, so it creates a new client, asks every question again (including "how did you hear about us"), and your trial conversion is not counted.

After a trial, the parent should use **their own enrolment link**, which they get in one of two ways:

- automatically by email, when the trial automation is switched on for that programme, or
- from their client profile — while the trial is active, the profile shows an option to enrol with a button straight to the form. (For a paid trial, this appears once the trial is paid.)

Going that way, the enrolment form opens pre-filled with the answers they gave at the trial, the new booking is linked to the trial under the same client, and the trial is marked **Trial won**.

You will still see two bookings — the trial and the enrolment — but they belong to one client, so the journey reads: original source → trial booked → trial attended → enrolled.

What to set up:

1. Switch trial automation on for every programme you offer trials in, so the link goes out without you.
2. Stop sending the general sign-up link to trial clients — it is for new people only.
3. Keep the "How did you hear about us" field in the same position on the trial programme and the programme they enrol into, so the original answer carries over.

> If the child should continue in a different class from the one they trialled in, choose that class when you resolve the trial (the summary window after you mark the last trial attendance). Their enrolment link then points at it; left empty, it points at the class where the trial took place.

## How do I contact the parents who attended a trial but did not enrol?

Every stage of a trial is a booking status, so use the **Bookings** list rather than the message composer:

1. Go to **Bookings** and filter **Status** to **Trial ended** (attended, not yet converted) and/or **Trial lost** (the automation gave up on them).
2. Optionally narrow by programme or class.
3. Use **Send email** (or SMS) at the top of the list.

**Trial ended** means the client attended and has not converted yet — these are the people worth a personal nudge. **Trial lost** is where the automation moves a booking after its reminders went unanswered. The message composer's audience options ("all clients with an active booking") do not include trial statuses, so filtering the bookings list is the way to reach exactly this group.

## Why could a parent book a trial for a session starting in a few hours?

Until September 2026 the programme's booking cut-off (**Online booking → Hide from booking form N hours before the programme begins**) applied to full enrolments only; trial sessions could be booked until an hour before they started. That is fixed — the booking form now applies the same cut-off to trial sessions. If it still seems not to, check the value of that field on the programme; it is locked while Late bookings are enabled, see [Booking form settings](../guides/booking-form-settings.md).

## How do I handle a client who wants to change their trial date?

If a parent can't make their booked trial, you can update their attendance in the system — mark the original session as absent and rebook them into a different session. This is managed through the booking detail.

## How do I close a trial that is not going to convert?

Use **Trial Lost** — do not use the Cancel button. The Cancel action is designed for standard bookings and does not make sense in the trial workflow.

To mark a trial as unsuccessful:

1. Open the trial booking.
2. Change the status to **Trial Lost** (labelled "Skúšobná hodina neúspešná" in Slovak).
3. Zooza asks whether to send the client a notification — choose based on your process.

Once set to Trial Lost, the trial is closed. No further automation runs.

## What happens when a client cancels a trial?

If a client cancels a trial, the system will follow the configured automation. You can manually change the status to **Trial Lost**, but this will not trigger automatic follow-up emails unless you explicitly choose to send one at that moment.

## Does instructor attendance tracking affect trials?

Yes. Tracking attendance is important because it triggers the trial-to-enrolment automation. When a instructor marks a trial attendee as "attended", it triggers the system to send the enrolment offer.

## Trials and blocks cause overbooking — what is happening?

This is a known limitation when a class uses both trial sessions and blocks (sub-periods within a class) at the same time.

When a client books a trial, the system can reserve a spot in the **class-wide** capacity. However, block capacity is calculated **per block**. Because the system does not know which specific block the trial client will eventually join, it cannot accurately reserve a per-block seat. In practice this means:

1. A trial booking may fill a session slot at the class level.
2. A paying client then registers for a specific block in the same class.
3. The system prioritises the paying client (confirmed revenue) over the trial (non-binding), which can push the session over its per-block capacity.

**Workaround:** Go to **Programme → Settings** → the **Trial** tile → **Trial settings** and configure trial bookings to use **extra capacity** only. This ensures that trial reservations never consume spots intended for paying clients. The trial client is added on top of the normal capacity limit instead of inside it.

If you prefer to keep the current setting, you will need to manage overbooking manually — for example, by contacting the trial client and moving them to a different session that still has available spots. <!-- REVIEW: confirm "extra capacity" setting label matches current UI -->

## Can I set a deadline for using up a multi-session trial?

**No — there is no "use your trial sessions within N days" setting.** A client who buys a
four-session trial can spread those four sessions over as long as the class runs, and nothing
expires them.

The nearest lever is **Sessions shown in Form → By number of days**, and it is worth
understanding what it actually does: it limits **how far ahead the booking form offers dates**,
counted from the moment the client is choosing. Set 10 days and someone booking on 12 January is
offered sessions up to 22 January. It stops a parent booking a trial three months out; it does
not stop them taking three months to use four sessions.

What providers do instead, in order of how often it works:

1. **Sell a shorter trial.** Most of the pressure comes from a four-session trial; one or two
   sessions rarely drifts.
2. **Use the trial automation.** It will not expire the sessions, but it moves the booking to
   **Trial lost** after a set number of days once the trial has ended, so your list stops
   showing people who quietly stopped coming.
3. **Say it in the programme description.** "Trial sessions to be used within four weeks" with
   a note on the booking form is what most people fall back on, and it is honest about being a
   rule you enforce rather than one Zooza enforces.

See [Trial sessions](../setup/trial-sessions.md#sessions-shown-in-form) for the field itself.

## Can I stop someone who already had a trial from booking another one?

**No. There is no setting for it**, and it is one of the most asked questions we get from providers starting a new term.

The one restriction that does exist is narrower than people hope: **while a trial is still in progress**, the same email cannot book again into the same class. That is a safeguard against double-booking, not a limit on repeat trials — as soon as the trial reaches **Trial Won** or **Trial Lost**, nothing prevents a fresh trial booking, including in the same class next term.

What providers do instead:

- **Charge for the trial.** A paid trial is the only thing that reliably stops trial-hopping, and it costs you nothing in conversion if the amount is small and goes towards the enrolment.
- **Watch for repeats in the bookings list.** Trial stages are booking statuses, so filter **Bookings** by **Trial ended** and **Trial lost** to see who has already been through one. A name appearing twice is easy to spot there and easy to deal with by hand.

### What did change: the second trial is no longer discounted

Since **9 October 2026**, a buyer who already has a booking in the same programme and the same billing period does **not** get the trial price again. They are charged the full per-session price instead, and the payment carries a note saying which earlier booking caused it, so you can see why the amount differs.

A few details worth knowing:

- It matches on the **buyer's email**, so a second child under the same parent counts as the same buyer. A family that trialled with one child pays full price to trial with another in that programme and period.
- **Any earlier booking counts** — enrolled, cancelled, waiting list, a previous trial. Only a deleted one does not.
- It applies to **paid trials** only. A free trial is unaffected.
- **There is no setting.** It cannot be switched off.

So the gap between "can they book another trial" and "do they get it cheap again" has closed from the pricing side, even though the booking itself is still allowed.

> Blocking the repeat booking outright is still on the table. If it matters to how you sell, say so — demand from providers is what decides what gets built.

## Can a client who finished a trial register again for a full programme in the same class?

Yes. Once the trial process reaches a final state, the client can register for a full paid programme in the same class. The exact flow depends on the trial status:

1. **Trial ended (Trial Won / Trial Lost):** Open the registration detail. You will see a **Start registration** button. Click it to convert the trial into a full paid booking. The client can also do this themselves through the enrolment link sent by the trial automation.
2. **Trial still in progress:** If the trial registration is still active (for example, in "Trial Started" state), the system will **not** allow a new registration with the same email into the same class. The trial must first reach a final state — either "Trial Won" or "Trial Lost" — before a new registration is possible.

To move a trial to a final state manually, change the registration status to **Trial Lost** (or **Trial Won** if they attended). After that, either use the **Start registration** button on the existing registration or have the client go through the booking form again.

## How do I check whether a client is currently in a trial?

Open the booking detail for that client. If the booking is a trial, you will see a **trial timeline** showing the current status and upcoming steps — for example:

- Trial started (booking creation date)
- Trial session date
- Booking link sent (date the enrolment offer was sent)
- First follow-up email sent
- Second follow-up scheduled
- Will be marked as Trial Lost (if no action)

The current step is highlighted so you can see exactly where in the process the client is.

> **Note:** If automation is not active for that programme, you will only see the trial session date and current status — no scheduled notification dates will be shown.

## How do I check whether trial automation is active for a programme?

1. Go to **Programmes** and open the programme.
2. Click the **Settings** tile → scroll to the **Trial** section. This shows whether trials are enabled and the trial type.
3. To see the automation rules, go to the programme's **Automations** tile → **Trials**. Here you can see and configure:
   - Whether an enrolment link is sent automatically after the trial session
   - The number of days before the first and second follow-up
   - Whether to automatically change status to Trial Lost after no response
   - Whether to send a notification when the status changes to Trial Lost

If the automation is not configured, no emails are sent automatically after the trial session ends.

## What happens after the last trial session?

Attendance must be recorded for the automation to trigger. Once the instructor marks the trial client as attended on the session detail, the system:

1. Sends the client a booking link to register for the full programme (if automation is active).
2. Sends follow-up emails after the configured number of days if the client has not registered.
3. Marks the trial as **Trial Lost** if no registration follows after the configured period.

If automation is not set up, nothing is sent automatically — you need to enrol the client manually.

## How do I manually enrol a client after their trial?

1. Open the trial booking detail.
2. Click **Enrol**.
3. Select the class you want to enrol them in.
4. Set the payment amount (or select a payment template — the system offers templates configured for the class).
5. Confirm. The trial status changes to **Trial Won** and a new standard booking is created.

> **Note:** When you enrol manually, the client receives a confirmation email. They then go to their **Client Profile** to complete payment — either by card, by setting up a GoCardless mandate, or by following bank transfer instructions. The payment instructions email is only sent if you trigger it manually.

## How does the client complete payment after enrolment?

After enrolment (whether self-registered or admin-enrolled), the client receives a confirmation email. To complete payment, they:

1. Open the link in the confirmation email to access their **Client Profile**.
2. Go to the **Payments** section of their profile.
3. Choose the payment method: card payment, GoCardless direct debit mandate, or bank transfer.

For bank transfer, they use the payment details (variable symbol and account number) shown in their profile. The payment is then matched automatically or manually by the admin.

If the client does not receive the confirmation email or cannot find payment instructions, you can resend the notification from the booking detail.

## Should I send trial clients the booking page link or the Client Profile link?

Send them the **booking page link** — not the Client Profile.

The Client Profile is designed for existing registered clients to manage their bookings, attendance, and payments. New parents still need to go through the booking process first. Once they have a confirmed booking, the portal becomes their place to manage everything.

For trial attendees you want to convert to full enrolments, the best options are:

- **Direct class link** — send the link to the specific class they attended. This is the most guided path and avoids them landing in the wrong class.
- **General booking page** — share your main booking URL. They select the correct class themselves and complete registration from there.

After a trial session, the system can also automatically send an **invitation link directly to the class they attended**. This link can be triggered from the attendance screen by selecting which class the follow-up notification should go to. This is the cleanest flow for converting a trial into a full booking.

## A trial client created a duplicate account — why does this happen and how do I fix it?

The most common cause is the parent using a **different email address** for the trial than the one they use when completing the full booking (e.g. a work email for the trial, personal email for the booking form, or vice versa).

**Prevention:** Use the invitation link sent after the trial session. This link is pre-connected to the parent's trial record and guides them into the correct class, reducing the chance of a new unlinked account being created.

**What it might look like:** Sometimes what appears to be a duplicate is not actually a separate account — it can be a second booking or an incomplete registration. Always check the booking history on both records before merging.

**To merge genuine duplicates:**

1. Go to **Clients** and open one of the duplicate profiles.
2. Navigate to **Family & Connections** → **Manage**.
3. Select the duplicate profiles to merge.
4. Click **Merge profiles**.

Merging combines booking history and family connections from both profiles. This cannot be undone — verify the records carefully first. See [Duplicate client accounts](../faq/client-management-faq.md#a-client-has-duplicate-accounts----how-do-i-merge-them) for full details.

## Can I resend a follow-up trial email using an edited template?

Yes. You can manually send a follow-up email to trial clients at any time, and choose which template to use — including a template you recently edited.

1. Go to **Communication** and select the target group of clients (e.g. clients with a trial in a specific programme).
2. Click **Send message**. 
3. Click **Change email template** to select a different template.
   ![Change email template button in Communication](../../assets/images/trials-faq-01.png)
4. Pick your edited template from the list, or make further edits before sending.
   ![Template selection dropdown](../../assets/images/trials-faq-02.png)
5. Send.

The email goes out using the wording from the template you selected, not the default automation template.

You can manage all templates — including editing and saving custom versions — under **Communication → Templates**.

## What is the Retention feature and how do I use it?

**Retention** is a Zooza feature that gives clients who left (Trial Lost or cancelled booking) a time-limited opportunity to return — without the admin having to follow up manually.

When retention is active for a programme, clients whose trial was lost or booking was cancelled receive a re-engagement link. They can use this link to rejoin within the configured window. The admin can also add a personalised note that appears with the link.

**How to configure:**

1. Go to **Programmes** → open the programme.
2. Click **Settings** → scroll to the **Retention** section.
3. Set the number of days the re-engagement link remains active (default: 30 days).
4. Optionally add a custom note to include with the retention communication.
5. Save.

**What the client receives:** A re-engagement link that lets them return to the booking flow or enrol directly, depending on your programme setup.

**Retention vs. trial automation:** Trial automation handles the period *during and immediately after* the trial (enrolment link, follow-up, Trial Lost). Retention handles the period *after* Trial Lost or a cancelled booking — it's the last-chance re-engagement step.

> **SK:** Retencia je nastavenie kurzu, ktoré umožňuje oslovovanie klientov, ktorí predtým odišli (Trial Lost alebo zrušená registrácia). Nastaví sa v Programme → Nastavenia → Retencia — zadáte počet dní (predvolene 30) a voliteľnú poznámku. Klient dostane odkaz na opätovné prihlásenie.

## A client cancelled a trial and now has both a session and an unused credit

This comes from fixing it by hand. The client cancels in time, Zooza creates a make-up credit for them automatically, and then an admin also books them onto another session from the attendance screen. One cancellation, two places — a booked session *and* a credit nobody spent.

Pick one route and stay on it:

- **The client moves themselves.** Leave it alone. They cancel in their profile and choose a replacement from the credit. The credit is consumed and the two are linked.
- **You move them.** Then do not cancel the session at all. Use **Book a session** on their attendance to put them on the new date, and set the original to **Hidden**. No credit is created, so nothing is left over.

Mixing the two is what produces the duplicate. If it has already happened, either delete the unused credit, or cancel the session you added and let them use the credit.


## Related

- [Retention](../setup/retention.md) — re-engage clients after Trial Lost or cancellation
- [Trial sessions setup](../setup/trial-sessions.md) — configure trials per programme
- [Trials in daily business](../guides/trials-daily-business.md) — day-to-day trial management workflow
