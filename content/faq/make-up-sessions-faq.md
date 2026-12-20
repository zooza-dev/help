---
title: "Make-up Sessions FAQ"
description: "When a child misses a session and the absence is properly recorded, the system generates a make-up credit on the booking."
slug: "make-up-sessions-faq"
type: "faq"
product_area: "Calendar"
sub_area: ""
audience: ["admin"]
tags: ["attendance", "booking", "calendar", "cancellation", "client", "communication", "holiday", "instructor", "location", "make-up", "onboarding", "payment", "programme", "role", "session", "subscription", "transfer", "waitlist"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-20"
related_articles: ["matko-replacement-diagnostic","cancellation-log","replacement-hours-complete","capacity-and-extra-capacity"]
---

# Make-up Sessions FAQ

## How do make-up sessions work?

When a child misses a session and the absence is properly recorded, the system generates a make-up credit on the booking. The parent can then use this credit to book a make-up session in another compatible class (same programme, matching age range) through their Client Profile.

Make-up sessions must be enabled per programme. Go to **Programmes** → select the programme → **Settings** → the **Make-ups** tile → **Make-up sessions options** to configure them.

## A client wants an extra session, not a make-up — what do I use?

Make-up credits replace a session the client already paid for and missed. If they simply want to attend **more** than their booking covers, that is an [additional session](../guides/additional-sessions.md) — which you can charge for, unlike a make-up.

Worth switching on if parents ask to come more often: a paid extra session sells a seat you already have, without them committing to a second enrolment for the same child, and without spending a free credit.

## What attendance state triggers a make-up credit?

Only the **"Cancelled"** attendance state generates a make-up credit. If a child is marked as **"Did not attend"** (no-show), no make-up credit is created. This is by design — the system distinguishes between a planned absence (cancel in advance) and an unexcused no-show.

If a make-up credit was not generated after a missed session, check whether the attendance state is "Did not attend" instead of "Cancelled". An admin can correct the state in the session's attendance view.

**The reverse also happens, and it is the more common surprise.** A parent cancels in time, the credit is created, the parent gets the confirmation email — and then the instructor, filling in the register, switches that record from *Cancelled* to *Did not attend* because the child was not there. That change **deletes the credit**. The parent later clicks "choose a session" in their email and sees nothing to book. The registration's activity log shows the change and who made it.

Two ways to stop it:

- Tell instructors: a session already marked *Cancelled* is a planned absence, not a no-show — leave it.
- Or take the choice away from them. **Settings → General → Access → Attendance management settings for instructors** has a *Limited* mode in which instructors only get *attended* / *did not attend* on the register — a client's own, in-time cancellation is not theirs to overwrite. *Full* mode lets them set any state, including *Cancelled*, and choose make-up sessions for clients.

If the credit is already gone, set the record back to *Cancelled*; a fresh credit is created (see the "deadline-expired credit" workaround further down for the same trick used deliberately).

## How does the "extra capacity for make-up sessions" setting work?

> Extra capacity is invisible to the booking form — a client enrolling normally can never take an extra seat. Make-up bookings can. Trials may or may not, depending on the programme's trial setting. See [Capacity vs extra capacity](../guides/capacity-and-extra-capacity.md).

There are two levels for this setting:

1. **Global setting** — Go to **Settings → Other → Make-up sessions → General settings**. The `Additional slots in classes` value (e.g. 1) applies to every class across all programmes. This means each class allows that many additional spots beyond its normal capacity for make-up bookings.

2. **Per-class setting** — On the class detail page, the make-up sessions tile shows a per-class extra capacity value. You can choose whether this value **replaces** the global setting or **adds to** it.

If the per-class value is 0 and set to "add to global", the global setting applies unchanged. To remove extra capacity from a specific class, set the per-class value to 0 and choose "replace global setting".

### What the make-up ceiling actually is

**Class capacity plus extra capacity.** That is the number Zooza will confirm a make-up up
to, and nothing else enters into it.

So a class with capacity 5 and extra capacity 0 confirms no make-up once five children are
enrolled — there is no hidden sixth seat. If you want one seat held back for make-ups only,
set extra capacity to 1: enrolling clients still see five, make-ups can reach six.

### Why a session can show more children than its capacity

**Lowering a class's capacity does not cancel the bookings already on it.** Reduce capacity
from 6 to 5 with six children enrolled and the session simply reads six children, capacity
five, −1 free. Nothing is wrong and nothing was lost; Zooza will just not let a seventh in.

This is the usual explanation for "a make-up was confirmed over capacity". Check the class's
history for a capacity change: if capacity was briefly raised, every make-up confirmed
during that window was legitimate at the time, and lowering it again left them in place.

## Can I stop parents choosing their own make-up session?

Yes. Go to **Programmes → the programme → Settings** → the **Make-ups** tile → **Make-up sessions options**, and in **Make-up sessions settings** switch on **Make-up sessions are assigned by an administrator**.

![Make-up sessions settings with the administrator-assigned switch turned on](../../assets/images/make-up-sessions-faq-02.png)

It splits the flow: clients can still cancel a session, but they cannot pick or reschedule their make-up themselves.

Switch it on when capacity, grouping or level means a child cannot simply drop into any session — the usual case for graded or streamed classes, where a parent picking the wrong group creates work rather than saving it.

**With the setting off** (the default, and how make-ups have always worked) a parent cancels and picks their own replacement date.

**With it on:**

1. The parent cancels the session as usual.
2. They are asked for a **Requested timing** — **As soon as possible**, **No preference**, or **Specific request** with a note. Answering is required, so their intent is not lost.
3. The self-service picker disappears. They cannot choose or move a replacement date.
4. You see their requested timing on the cancelled session in the attendance view, next to the cancellation reason, and assign the make-up from there.

> **The requested timing is in the cancellation email too**, since 1 September 2026 — the
> new-cancellation notification that reaches you and the instructor carries it as its own
> row, so you can read the parent's intent without opening the app. **As soon as possible**
> and **No preference** arrive as labels; a **Specific request** arrives as the parent wrote
> it. Cancellations that carry no preference — a course without the toggle, or a cancellation
> that earned no credit — show no row at all.

> **Do not confuse it with the switch just above it.** *Allow clients to reschedule/change an already selected make-up session* only controls whether a client may **move** a make-up they already have — with it off they still choose the first one. The administrator-assigned switch takes the choosing away entirely.

Cancelling a replacement that has already been assigned is unchanged — that still follows your other make-up settings.

> **Everyone gets a confirmation email when a replacement is assigned**, whether you assigned it or the parent picked it themselves. Families are told which session they are in rather than having to check.

## Can I stop clients who still owe money from taking make-ups?

Yes, with one switch for the whole company: **Settings → Other → Make-up sessions →
General settings**, `Make-ups only for fully paid bookings`.

![Make-up sessions general settings: make-up behaviour, transferred make-ups, default credit expiry, additional slots in classes, and the paid-only switch](../../assets/images/settings-make-up-sessions.png)

With it on, a client who still owes money on their booking cannot book a make-up, move one
they already have, or send a custom make-up request **from their profile**. Instead of an
empty list that reads like "nothing available", they are told they need to pay for their
booking first.

Three things it deliberately does not do:

- **Credits are still granted**, exactly as before. Nothing is lost — the client simply
  cannot spend one until the booking is paid.
- **A booking still inside its payment grace period counts as paid.** Somebody who booked
  on Monday with fifteen days to pay is not blocked on Tuesday.
- **You can always book a make-up for them in the app.** The switch governs what the client
  can do themselves; it never stands between you and a decision you want to make.

Switch it on when unpaid bookings are quietly consuming capacity that paying families
wanted. Leave it off if you would rather chase the money separately from the teaching.

## What is the 4-day rule for make-up session availability?

Classes that have not yet started do not appear as make-up options. The system only makes a class available for make-up bookings **4 days before the class's start date**. This prevents make-up students from occupying capacity that should be reserved for full-paying bookings.

If you create a one-off class specifically for make-up sessions, set the class start date close to the session date. Otherwise the session will not appear as a make-up option.

<!-- REVIEW: The 4-day rule was described as a fixed value implemented at franchise request. It may become configurable in the future. -->

## How do cross-company (franchise) make-up bookings work?

Franchise networks can allow make-up bookings across branches operated by different legal entities. When enabled, a parent sees available sessions from all linked branches in their make-up options.

Setting up cross-company replacements has three steps:

1. **Link the companies** — go to **Settings** → **Make-up session** → **Cooperate with a company**, enter the other branch's email, and send an invitation. The other branch must approve.
2. **Enable on the programme** — open the programme → **Make-up session** → **Edit** → check **Allow make-up session from other companies**.
3. **Open the scope, and save it** — underneath that switch, set how widely the branch's
   sessions are shared: periods, classes, venues. *All* is a perfectly good answer.

> **Step 3 is where this goes wrong, and it goes wrong silently.** Until the scope is
> opened **and saved**, nothing at all is offered — the switch on its own does nothing. The
> branches look correctly paired, make-ups look enabled, and a client is still shown an
> empty list. Three branches hit exactly this in one week.

Two more things that make it look broken when it is not:

- **Do it on every programme you want to share, in both branches.** It is a per-programme
  setting, not an account-wide one. A network with six programmes needs it six times on
  each side.
- **Sessions from another branch are shown to clients only.** You will not see them in your
  own administration, so you cannot check your work from the admin side — look at a real
  client's profile.

And the 4-day rule still applies, so a January class only starts appearing in January. Until
then the list is legitimately empty.

Cross-company make-up bookings follow the same rules as regular make-up bookings (capacity, 4-day rule, programme match). The restriction settings control **incoming** replacements — they define when clients from another branch can use sessions at your company.

For the full setup walkthrough, admin views, and reporting, see the [Cross-company replacements](../guides/replacement-hours-complete.md#cross-company--franchise-replacements) section in the Make-up Sessions guide.

## Can I mark attendance for a client attending a make-up from another company?

**Limited.** When a client from another company attends a make-up session at your location, the make-up session belongs to their home company's record. This means:

- You **can** see the client in the attendance list for that session.
- You **cannot** permanently change the attendance status (present/absent) in a way that persists — because the make-up session record is owned by the other company's account.
- Any attendance you mark may revert or may not appear correctly in your own reporting.

**What to do in practice:**
- For your own reporting, note the attendance manually (e.g. in a session note or internal comment).
- The client's home-company admin can see and confirm the attendance from their side.
- If this is a recurring issue (e.g. franchise network with regular cross-company make-ups), contact Zooza support to discuss whether cross-company attendance reporting can be aligned for your network.

> **SK:** Náhradky klientov z inej spoločnosti patria pod účet tej inej spoločnosti. Nemôžeš ich preto v svojej adminstrácii trvalo označiť — dochádzka zostáva pod pôvodnou firmou. Pre vlastné záznamy si príchod poznač manuálne (poznámka na termíne alebo interný komentár).

## My course says 60 days but clients can still use credits from an older term

The **general** make-up settings override what you set on the course. That is the whole answer, and it catches people out because the course setting is the one they were looking at.

If the general settings allow a regular make-up to become a **transferred** make-up once a course ends, then a set number of credits carries into the next billing period — and once carried, they run on **their own number of days**, not the course's. So a course set to 60 days can still be handing out credits from a term two periods back.

Check **Settings → Other → Make-up sessions** first, not the course, whenever the expiry behaviour does not match what you configured.

**There are exactly two places, and they do different jobs:**

| Where | What it sets |
|---|---|
| **Settings → Other → Make-up sessions** | The standard validity in days, for the whole account |
| **Programme → Make-up sessions** | Whether credits can still be used *after the class ends*, and for how many days |

![The Make-up sessions card in a programme's settings, showing status, make-up sessions at partner companies, tailored make-up sessions and the limit for make-up sessions](../../assets/images/programme-make-up-sessions-card.png)

**Changing either one only affects credits created from that moment on.** Credits a client already holds keep the validity they were given. So tightening the rule today does nothing about the credits that are bothering you — and loosening it does nothing for the family who is about to lose theirs.

**New in December 2026: you can now push a changed setting onto credits clients already hold.**

| Where | Scope |
|---|---|
| **Settings → Make-up sessions** | Every unused credit in the company |
| The programme's **Make-ups** tile → **Restrictions on the use of make-up sessions** | That programme's credits |

Both offer the same two choices, and you can run either or both at once:

- **Apply current settings** — re-applies where the credits may be used, so a scope you have
  just narrowed or widened takes effect on credits already issued.
- **Change expiry** — set a fixed date, re-count the validity from the day each credit was
  created, or extend every credit by a number of days.

**It previews before it commits.** You are shown how many credits are in scope, how many
would be extended, shortened or left alone, and the earliest and latest expiry before and
after. It warns you if the change would expire anything immediately, shorten anybody's
validity, or push an expiry past the end of its class.

![The Update make-up sessions dialog: Apply current settings and Change expiry, a Preview button, the number of unused make-up sessions affected, and a note that the end of the class overrides the expiry set here](../../assets/images/make-up-sessions-faq-04.png)

You have to tick **Apply current settings**, **Change expiry**, or both — previewing with
neither simply asks you to choose one. **Confirm** stays out of reach until you have
previewed.

> **It only touches credits that are still live.** A credit that has already lapsed cannot be
> brought back this way — run the sync *before* the deadline, not after.

> **The end of the class still wins.** If the preview tells you that unused credits expire,
> or transfer and are then valid for a set number of days, when their class ends, that
> happens whatever expiry you set here. Extending a credit past its class end does not keep
> it alive — change the programme's after-the-class setting instead.

Use it the day you change your policy. Telling families "catch-ups are now valid for 180
days" and leaving the old credits on the old expiry is what produces the weekend panic when
a term ends. The 180 days are counted **from the day the credit was created**, which is the
day the absence or cancellation was recorded — not from the day you changed the setting.

If you would rather deal with one booking, you can change, extend or delete a single credit by hand. See *How do I change, extend or delete one client's make-up credit?* below.

## Can make-up credits carry over to the next billing period?

Yes. Go to **Settings → Other → Make-up sessions → General settings** and choose one of three expiration modes under **Make-up sessions behavior**:

| Mode | Behavior |
|---|---|
| **Set transferred make-up sessions** | When the class ends, unused credits up to your set limit are carried over to the next period with a new expiration date. Credits beyond the limit are voided. The transferred credits are **created on the day the class ends** — while the class is still running, parents do not see them in their profile, even if you have told them the credits will carry over. |
| **All make-up sessions expire at the end of the class** | All unused credits are voided when the class ends. |
| **All make-up sessions expire after the preset number of days** | The class end date has no effect — credits expire based only on the number of days set. |

**Additional settings (when using transferred make-up sessions):**

- **Maximum number of transferred make-up sessions between billing periods** — how many credits can be carried into the next period. Set to `0` to disable the carry-over entirely.
- **Number of days to use transferred make-up sessions** — how long after the class ends the transferred credits remain usable.
- **Default expiration of credits (in days)** — applies to all make-up credits from the date the credit is created (default: 90 days).
- **Additional slots in classes** — extra capacity in sessions reserved specifically for make-up bookings (global setting; can be overridden per class).

## How do I limit clients to a set number of make-ups per month?

**You cannot set it per month** — there is no "once a month" option, and this is the
answer people are usually looking for when they ask.

What you can set is a **ratio**: so many make-ups per so many sessions. Go to
**Programme → Settings** → the **Make-ups** tile → **Make-up sessions options** and set the two fields together:

| Field | Example |
|---|---|
| **Allowed make-up sessions** | `1` |
| **Flexible session limit** | `4` |

That reads as *one make-up per four sessions*. For someone attending weekly it works
out at roughly one a month, which is usually what was wanted.

The ratio form is what makes it work across different subscription sizes. A client attending twice a week (roughly 8 sessions a month) and a client attending once a week are covered by the same rule without you configuring each one.

Two things to know before you rely on it:

- **Credits still get created for every eligible cancellation.** The limit governs how many can be used, not how many appear. A parent who missed five sessions may still see five credits in their profile.
- **Admins can override a client's credit limits.** If you need to grant an extra make-up for a specific family, you can — it does not require changing the rule for everyone.

> **Blocking self-service entirely.** If you want parents to ask you rather than book make-ups themselves, the practical workaround is to restrict make-ups to a billing period that contains no sessions. Parents then find nothing when they look, and you assign replacements manually. It is a workaround, not a designed feature — a dedicated setting for this was in development as of August 2026, so check the changelog before building a process around it.

## Can I reserve a whole session just for make-ups or trials?

No. There is no way to mark a session as available only for replacements or only for trial bookings.

What you can control is capacity: reserve seats using **extra capacity** so make-ups and trials draw on those rather than on the seats you sell. See [Capacity vs extra capacity](../guides/capacity-and-extra-capacity.md).

If you create a one-off class specifically to host make-ups, remember the 4-day rule — set its start date close to the session date or it will not appear as an option.

## Does "make-up credit validity" mean the client must attend by that date, or just book by that date?

The validity window is the deadline for **booking** the make-up session — not for attending it.

**Example:** If the class ends on 27 January and you have a 30-day validity period, the client must **book** a make-up session by 27 February. The booked session can be scheduled for a later date (e.g. 30 March) — as long as the booking action itself happens within 30 days of the class ending.

The only other timing rule: make-up sessions only appear as bookable options **4 days before** the target class's start date. So if the client wants to book a session that starts the following month, it will not appear in their list until 4 days before.

## How do I change, extend or delete one client's make-up credit?

Go to the booking detail page. Scroll to the **Credits** section at the bottom. Click **Show all credits** to see every credit on that booking. Find the make-up credit, click the **More** button next to it, and either:

- **Change the expiration date.** Forward to give that client longer, or back to a past date to let it expire.
- **Delete** it outright.

So there are three levels, and it is worth knowing which one you want before you start:

| You want to change | Use |
|---|---|
| One client's credit | The **More** button on that credit, here |
| Every unused credit on one programme | The programme's **Make-ups** tile → *Restrictions on the use of make-up sessions* |
| Every unused credit in the company | **Settings → Make-up sessions** |

> **Once a credit has expired, you cannot bring it back.** The expiry field on a lapsed credit
> does not revive it, and neither does the bulk sync — it only touches credits that are still
> live. If a batch has already lapsed and the client should not have lost them, either grant
> free session credits in their place, or write to support, who can restore the originals.
> Either way, change the expiry **before** the deadline rather than after.

## What happens to unused make-ups when I cancel a booking?

You decide, during the cancellation.

If the client has unused make-ups, the cancellation form shows an **Unused make-up
sessions** section asking how many to turn into free sessions. Whatever you convert, the
client can still book. **Whatever you do not convert is cancelled with the booking.**

That is the whole of the old "give them a free session instead" workaround, now built into
the step where the decision actually arises.

| You want | Enter |
|---|---|
| They have genuinely left | 0 — every make-up is cancelled |
| You agreed they can finish two sessions | 2 — the rest are cancelled |
| Keep everything they were owed | The number shown in the message |

> **Scheduling the cancellation for a later date does not delay this.** The make-ups are
> converted and cancelled when you confirm the form, not on the cancellation date. The
> booking itself still ends on the date you chose.

Afterwards you can still convert a single make-up by hand: **Credits** on the booking,
open the credit, convert it to a free session.

## A client says make-up sessions are not showing up. Where do I start?

In almost every case this is a settings issue, not a bug. The fastest way to diagnose a specific case is to use **MATKO**, the built-in eligibility diagnostic tool.

### Use MATKO for a precise diagnosis

<!-- SCREENSHOT NEEDED: a registration → Credits tab with the "Diagnose eligibility" button visible on a credit row. That shortcut is new to the article. -->


**Settings → Tools → MATKO** runs all 19 eligibility checks at once and tells you exactly which condition is failing — attendance state, capacity, timing, programme scope, or display limit. It is the most reliable first step when a specific session is not visible.

**Start from the credit, not from Settings.** Open the client's registration, go to the
**Credits** tab, find the credit in question and click **Diagnose eligibility**. That opens
MATKO with the credit already filled in, so the only thing left to choose is the session
you want to test — no IDs to copy.

The long way round, if you prefer it or you are starting from a session:

- The **Credit ID** — found in the client's registration → Credits tab
- The **Session ID** — found using the session picker on the MATKO page, or in the session URL

Then pick the date the parent is trying to book and MATKO says which of the 19 checks
fails. **Run it before assuming a bug.** It is nearly always a make-up setting, and the
diagnostic names which one — that is faster than any checklist, and it is what support
will ask you to do anyway.

See [MATKO — Diagnose why a make-up session is not showing](../troubleshooting/matko-replacement-diagnostic.md) for the full guide.

If you prefer to work through it manually, the checklist below covers all the same conditions.

---

### Manual checklist

#### 1. Check the attendance state

The absence must be recorded as **"Cancelled"**, not **"Did not attend"**. Only "Cancelled" generates a make-up credit. If the state is wrong, fix it in the session's attendance view and the credit will appear.

#### 2. Check that make-up sessions are enabled on the programme

Go to **Programmes** → select the programme → **Settings** → the **Make-ups** tile → **Make-up sessions options**. If this is off, no options appear for any client in that programme.

#### 3. Understand the display limit

The system shows only the **first 100 compatible sessions** in the client's make-up list. This is the most common reason a specific session is not visible — it exists and has capacity, but it is not in the displayed set because there are too many options overall.

**Fix:** Reduce the number of sessions offered as make-up options so the right ones appear. You can do this by:

- Narrowing the make-up session offer in programme settings (limit which classes qualify).
- Setting tighter time restrictions (see setting 5 below).
- Setting extra capacity to 0 on classes that should not appear as make-up options.

#### 4. Check available capacity

Even if extra capacity is set globally, individual classes can override it. Go to the class detail → **Make-up sessions** tile. Check the per-class extra capacity value and whether it adds to or replaces the global setting.

If both the class is at its normal capacity limit and the extra capacity is 0, no make-up spots are available and the session will not appear.

#### 5. Check the time restriction for regular make-up sessions

Go to **Settings** → **General** → **Time restriction in hours for offering a regular make-up session**. If this is set to e.g. 2 hours, any session starting in less than 2 hours is hidden from the make-up list — even if it has free spots.

#### 6. Check the 4-day rule

Classes that have not yet started only appear as make-up options **4 days before the class start date**. If a class starts next month, it will not appear in the list today.

#### 7. Check the cancellation deadline

If the client is trying to cancel and book a make-up within the configured cut-off window, the option will not be available.

---

## Why can't a parent see make-up options in their profile?

For a precise answer, use **Settings → Tools → MATKO**. Enter the client's Credit ID and the Session ID — it runs all eligibility checks and tells you exactly which condition is blocking the result. See [MATKO — Diagnose why a make-up session is not showing](../troubleshooting/matko-replacement-diagnostic.md).

Common causes without running MATKO:

1. **Attendance state** — The absence must be recorded as "Cancelled", not "Did not attend".
2. **Display limit** — The system shows only the first 100 compatible sessions. If there are many options available, some specific sessions may not appear. Narrow the scope in programme settings or reduce extra capacity on irrelevant classes.
3. **No available capacity** — All compatible sessions may be full (including the extra capacity allowance).
4. **Make-up sessions disabled** — Verify that make-up sessions are enabled on the programme. Go to **Programmes** → select the programme → **Settings** → the **Make-ups** tile → **Make-up sessions options**.
5. **Class has not started** — Make-up options only appear for classes that start within 4 days or have already begun.
6. **Cancellation window** — If the parent is looking at a session that starts within the configured cut-off time (e.g. less than 1 hour before the session), the option will no longer be available.

## How does the "sign back up for this session" button work?

When a parent cancels a session, a **"Sign back up for this session"** button appears in their profile next to that session. This allows them to re-enroll on the original session they cancelled from.

If the parent had already booked a make-up session, clicking this button cancels the make-up booking and puts the child back on the original session. The button works automatically when make-up sessions are enabled — there is no separate setting to activate it.

The button only works if there is still available capacity on the original session at the time the parent clicks it. If the session has filled up since they left, the system will inform them that the session is full.

## Can a student re-enroll on the same session they cancelled from?

Yes. The parent can use the **"Sign back up for this session"** button in their profile. If a make-up session was already booked, it is automatically cancelled when the parent re-enrolls on the original session.

## A client cancelled their make-up — why did no credit come back?

**A make-up cannot itself earn a make-up.** Cancelling out of a replacement session
does not produce a fresh credit; there is nothing to replace a replacement with.

What the parent can do is **go back to the session they originally missed**, using
**Sign back up for this session**. That is the only route back.

So a cancelled make-up is spent. If the family genuinely needs another one, grant it
by hand — an admin can add a credit on the booking.

> Check the cancellation log before assuming something is broken. Every cancellation
> records why a credit was or was not granted, and `is_replacement` as the reason
> means exactly this. See [Understanding the cancellation log](../troubleshooting/cancellation-log.md).

> **From your side it can look as though the make-up never existed.** The parent
> cancelled, took a make-up, then clicked **Sign back up for this session** — and that
> last click quietly cancelled the make-up. What you are left looking at is a client with
> no credit, no replacement booking and a confirmation email in their inbox for a session
> they are not on.
>
> Nothing has gone wrong. Check the original session's attendance to see whether they
> actually turned up to it, and the cancellation log for the sequence. See
> [Understanding the cancellation log](../troubleshooting/cancellation-log.md).

## Where is the make-up session waiting list?

When all sessions with available capacity are taken, parents can join a **waiting list** (queue) for specific sessions. When a spot opens up, the system sends a notification to the parent with a link. The parent must click the link to confirm their spot — it is not automatically assigned.

The waiting list is fully automated. You can enable or disable it per programme. Go to **Programmes** → select the programme → **Settings** → the **Make-ups** tile → **Make-up sessions options** and look for the `Make-up sessions waitlist` option.

<!-- REVIEW: Confirm the exact setting name and location — referenced as being in programme make-up session settings. -->

## A client has a valid make-up credit but no sessions are showing up as options — why?

The **most common reason** is that the **cancellation sign-up deadline has passed** for every compatible session. Make-up sessions stop appearing as bookable options a set number of hours before the session starts (configured in **Settings → General → Time restriction in hours for offering a regular make-up session**). The credit is still valid — it just has no sessions in range right now.

**What to check:**
1. Are there sessions available more than [your time restriction] hours away? If not, the client needs to wait for a future session.
2. Is the credit itself still active and not expired? Check the booking's Credits tab.
3. Run **MATKO** (Settings → Tools → MATKO) for the exact blocking reason.

**Admin workaround when a deadline-expired credit should still be used:** Manually change the client's attendance state on the missed session to "Did not attend", then change it back to "Cancelled". This regenerates a fresh make-up credit with a new creation date.

> Worth knowing: because this creates a genuinely new credit, the Make-up sessions report counts it as newly **Issued** in the period you do it, on top of the original one it replaces. If your issued figures look higher than the make-ups you actually granted, this is one reason why.

## Can I limit make-ups to clients who are currently enrolled?

Yes, with a second company-wide switch next to the paid-only one: **Settings → Other →
Make-up sessions → General settings**, `Make-ups only for clients with an active booking`.

Credits outlive the class that earned them, so without this switch a family can finish a class
holding four unused credits, never come back, and still book make-ups for as long as those
credits are valid. Companies that treat make-ups as a members-only benefit turn this on.

With it on, a client with no active booking cannot book or move a make-up, or request a custom
one, **in their profile**. A booking counts as active when its status is *Enrolled* or
*pre-registered* and its class ends today or later. Bookings in your other companies do not
count.

**The credits are not taken away.** They keep their expiry date and become usable again the
moment the client has an active booking. And as with the paid-only rule, an admin can always
book a make-up for someone in the app.

### Letting one family through without turning the switch off

Open the booking and switch on **Exempt this booking from the make-up rules**.

![The Exempt this booking from the make-up rules switch on a booking, below the extra make-up session limit](../../assets/images/booking-exempt-from-make-up-rules.png)

That exemption lifts **both** rules — paid-only and active-booking — for the credits earned on
that booking, including credits transferred out of it. Credits from the client's *other*
bookings still follow the rules. Use it for the long-standing family that happens to be between
terms.

## What do the credit states Expired and Forfeited mean?

Until late November every unused credit ended up labelled *Cancelled*, whether somebody
cancelled it or it simply lapsed. There are now separate states, so you can tell what actually
happened:

| State | What it means |
|---|---|
| **Used** | The client booked a make-up session with it. |
| **Cancelled** | An admin or the client cancelled it. |
| **Expired** | Its expiry date passed before it was used. |
| **Forfeited** | It was lost unused when its class ended — either because your make-up settings do not carry credits over, or because it was above the transfer limit. |
| **Open** | Not used yet and still valid, so it can still be spent. |

Historical credits were corrected when this shipped, so old lapsed credits show as *Expired* or
*Forfeited* rather than *Cancelled*.

## How many make-ups did we give out, and what did they cost us?

**Reports & Insights → Sessions → Make-up sessions** now opens on a dashboard instead of a list
of every single credit. It counts credits and adds up their value, so you can see what make-ups
cost as well as how many there were. Filter by billing period, programme, class or venue, and
set the period and its granularity.

The six figures are *Issued*, *Used*, *Cancelled*, *Expired*, *Forfeited* and *Open* — the
states in the table above.

![The make-up sessions dashboard with the six credit totals, a monthly chart and the View toggle set to Issued](../../assets/images/reports-make-up-sessions.png)

There is a **View** toggle with two ways of reading the same data, and the difference matters:

- **Issued** follows the credits handed out in each period and shows what became of them. Used,
  cancelled, expired, forfeited and open add up to issued. Recent periods keep moving as open
  credits resolve.
- **Activity** counts what happened in each period, whenever the credit was issued. Closed
  periods stay fixed, the figures do not add up, and *Open* is a snapshot of what was still open
  at the end of the period.

Two things to know before you reconcile it against anything:

The dashboard counts **every** credit your company issued, including credits from bookings that
have since been cancelled. The **List** tab does not, so the two will not match. Results are
also kept per currency and never added across currencies.

## Does the client receive a confirmation email when they sign up for a make-up session?

This depends on your **approval mode**:

- **Manual approval mode** — the client signs up, but no email is sent at submission time. The client receives an email only **after the instructor approves the make-up request**. If the instructor declines, the client also receives an email with the reason.

- **Auto-approval mode** — the client signs up and receives a **confirmation email immediately** on sign-up. No instructor action is required.

To check or change your approval mode, go to **Programmes** → select the programme → **Settings** → the **Make-ups** tile → **Make-up sessions options** → look for the auto-approval setting.

## A client can only see "Did not attend" for their session and not a Cancel option — what does that mean?

The cancel option is only available **before the cancellation deadline**. If the deadline has passed, the client sees "Did not attend" (or a configured instructions text) instead of a Cancel button.

**To diagnose:** Go to **Settings → General → General → Settings for programmes** and check **Set a limit for cancelling a scheduled session**. If this is set to e.g. "24 hours before the session", clients cannot cancel sessions starting within 24 hours.

**Options:**
- Allow cancellations after the deadline (enable **Allow cancellations after the limit** in **Settings → General → General → Settings for programmes**). Note: late cancellations record as "Did not attend" and do not generate a make-up credit.
- Manually change the attendance state to "Cancelled" on behalf of the client if you want to grant them a make-up credit despite the late cancellation.

## How do I set a cancellation deadline for sessions?

Go to **Settings** → **Programmes** and enable **Set a limit for cancelling a scheduled session**. You can choose between two limit types:

- **Fixed time** — cut-off is a specific hour on the day before the session.
- **Relative time** — cut-off is a number of hours before the session starts (e.g. 12 hours).

This is a global setting — it applies to all programmes in your account.

## Can clients still cancel after the cancellation deadline?

Yes, if you enable **Allow cancellations after the limit** in **Settings** → **Programmes**. When a client cancels after the deadline:

- The session slot is freed up for others.
- No make-up credit is generated.
- The attendance record shows **Did not attend**.

If this option is disabled, clients cannot cancel at all after the deadline and will see the instructions text you configured.

## What happens with the cancellation limit over weekends?

If you enable **Block cancellations on weekends and holidays**, the cancellation deadline for Monday sessions shifts to **Friday at midnight**. This prevents clients from using the weekend to cancel sessions that would otherwise require a working-day notice.

## Why does a session not appear as a make-up option even though it has capacity?

The most likely reason is the **time restriction for offering a regular make-up session** setting. For example, if this is set to 1 hour, a session starting at 3:00 PM disappears from make-up options after 2:00 PM — even if it still has free spots.

Check the value in **Settings** → **Programmes** → **Time restriction in hours for offering a regular make-up session**.

## What is the difference between a standard make-up session and a custom make-up session?

A **standard make-up session** works by filling a vacant spot in another scheduled class. The client picks from sessions that already exist and have available capacity.

A **custom make-up session** lets the client propose a specific date and time to their instructor. The instructor checks their availability and approves or declines the request. If approved, a new session is created automatically.

Custom make-up session are designed for individual or specialist sessions (piano sessions, personal training, counselling) where signing into someone else's class is not practical.

See [Custom make-up session](../guides/custom-replacement-lessons.md) for setup and workflow.

## Can I use custom make-up session for group classes?

Yes, but it is unusual. Custom make-up session are primarily designed for 1-to-1 or individual sessions where the replacement needs to happen with a specific instructor at a specific time. For group classes, standard make-up sessions (based on vacant spots) are usually more practical.

## Can a client cancel a custom replacement request after submitting it?

Yes. The client can cancel their request at any point before the instructor has confirmed it. Once the instructor approves, the session is created and the client is enrolled — at that point, the normal cancellation rules apply.

## What happens if the instructor declines a custom replacement request?

The instructor must provide a reason for the decline. The client receives an email notification with the reason. The client can then submit a new request with a different date or time.

## Why was a make-up credit not generated after a missed session?

The most common reason is that the child's attendance was set to **"Did not attend"** (no-show) instead of **"Cancelled"**. Only the "Cancelled" state creates a make-up credit.

Other reasons include:

- Make-up sessions are not enabled on the programme.
- **The client cancelled after the cancellation deadline.** If a cancellation limit is configured (e.g. "must cancel at least 2 hours before the session"), cancelling after that deadline is recorded as "Did not attend" — not as "Cancelled" — and no make-up credit is generated. This is by design.
- The credit was generated but already expired based on your expiration settings.
- The session itself was not properly tracked (e.g. attendance tracking is disabled on the class).

To fix a missing credit, change the attendance state from "Did not attend" to "Cancelled" on the affected session. The system should then generate the make-up credit.

> **Note:** If the client cancelled after the deadline intentionally and you still want to grant a credit, change the attendance state manually to "Cancelled" — this overrides the deadline logic.

## How do group make-up sessions work and why does capacity show as full after cancellations?

A group make-up session is a one-off session you create specifically for clients to attend as a make-up. The most common setup is a new session with a fixed capacity that clients self-register into.

**Why the capacity shows as full even after cancellations:**

The capacity displayed in the booking form reflects the number of clients registered for the whole class — not the number of available spots on that individual session. When a client cancels from one session, they are removed from that session but remain registered in the class. The system still counts them as occupying a spot in the class capacity.

This means that even if several clients cancel from the make-up session, the booking form can still show `10/10` and block new registrations.

**Workaround:**

If spots have freed up but the booking form still shows the session as full, delete the session and recreate it. This resets the displayed capacity to reflect actual availability.

## How does an attended make-up session appear in the attendance view?

When a student attends a make-up session in a different class, the attendance is recorded in **that class's session** — not in the student's original class.

What you see where:

| Where you look | What you see |
|---|---|
| Original class — session the student missed | Status: **Cancelled** (the absence that triggered the credit) |
| Make-up class — session the student attended | Student appears in the **attendance list** as a make-up student |
| Student's registration detail → Credits | The credit shows as **Used** with a link to the make-up session |

If you want to see all make-up sessions across your account, go to **Reports & Insights → Sessions → Make-up sessions** and use its **List** tab.

## Can a client on a trial book a make-up session in the same class?

No. A client who has a **trial registration** in a class cannot book a make-up session in that same class. This is intentional — they are already registered in the class (as a trial), so they cannot also book a make-up slot in it.

If the client needs a make-up, they must book it in a **different compatible class** within the same programme.

## Why does the make-up waitlist notification show a different location than the make-up session?

The cancellation notification always shows the location of the client's **original group** (the class they are normally enrolled in), not the location of the make-up session they were waitlisted for. This is expected behaviour — the notification is tied to the booking/registration, which belongs to the original class.

If a client mentions that "the location in the email is wrong", check whether they were waitlisted for a make-up in a different location than their original class. The make-up event itself has the correct location — only the notification shows the original class location.

## A client disputes a make-up session usage — how do I check the history?

Every session in a registration has a detailed log of every action — who marked attendance, when, and what was changed. To access it:

1. Open the registration (booking) detail.
2. Go to the **Attendance** tab (Dochádza).
3. Find the session in question.
4. Each session shows a log of changes — who created the make-up credit, who used it, and when.

This is the most reliable way to resolve disputes. The log shows the full audit trail and cannot be edited.

> **Tip for clients:** Direct clients to their Client Profile → open the registration → Attendance tab — they can see their own attendance and make-up history there.
> ![Screenshot — make up sessions faq](../../assets/images/make-up-sessions-faq-01.png)

## Can a client get in a queue (waitlist) for a specific make-up session?

Yes. When a client selects a preferred session for their make-up and that session is at full extra capacity, Zooza places the client in a **queue** for that session. If a spot opens up (e.g., another make-up booking is cancelled), the client moves up the queue automatically.

Clients who are in the queue for a make-up session see the session listed in their profile with a "waiting" status. They do not need to check back manually — the system notifies them if they are confirmed.

As an admin, you can see the make-up queue in the session detail view under the attendees list.

## Can I restrict where a client may take a make-up?

Yes, and more tightly than most people expect. The programme's **Make-ups** tile has an
**Availability settings** section, and the scope there is a choice between:

| Option | What the client is offered |
|---|---|
| **Only the class the client is enrolled in** | Other sessions of their own class, and nothing else |
| **In this programme only, but in all classes** | Any compatible class in the same programme |
| **Per your choice** | What you pick: by programmes, by periods (billing periods), by venues |
| *(nothing set)* | Every compatible session in your company |

**Per your choice** is the one worth knowing about, because each dimension also has an
"own" setting: *Only the programme the client enrolled for*, *Only the billing period the
client enrolled for*, *Only the location the client enrolled for*. Those follow each
client individually, so one setting covers your whole account without a list to maintain.

![Restrictions on the use of make-up sessions: Availability settings with the three scope options, then separate blocks for billing periods, programmes and venues, each offering all, the client's own, or a chosen list](../../assets/images/make-up-sessions-faq-03.png)

> **There is a fourth block, *Choose settings for classes*, and it is not a fourth
> dimension.** It applies only to make-ups offered by partner companies, and decides
> whether their sessions are available for selected classes or for every class in the
> programme. It does nothing to make-ups inside your own company. Clarified 2026-12-14.

> **This answer used to say there was no way to restrict make-ups to a client's own class.
> That was wrong** — the setting is called *Only the class the client is enrolled in*, and
> it has been there all along. Corrected 2026-12-13.

You can narrow it further without touching the scope:

- **Extra capacity 0** on a class keeps it out of the make-up list once its normal seats are
  taken — see *What the make-up ceiling actually is* below.
- **Settings → General → General → Settings for programmes → Time restriction in hours for
  offering a regular make-up session** excludes sessions that start too soon.

## A client booked a make-up into a class they already attend

This is the one case the "you cannot book a make-up into a session you already attend"
rule does not cover, and it surprises everybody.

**The rule is tied to the booking the credit came from, not to the child.** A credit earned
on the autumn booking blocks every session of the **autumn** class. It knows nothing about
the child's **winter** booking — that is a different booking, in a different class. So a
child who attends Thursday 16:00 in the winter term can spend an autumn credit on that very
Thursday 16:00 session, and Zooza sees nothing wrong: a free seat, a valid credit, a
different class.

It shows up exactly when a term changes over and a family is enrolled in both.

**The fix is the availability scope.** Set the make-up scope to **Per your choice** and,
under *by periods (billing periods)*, choose **Only the billing period the client enrolled
for**. An autumn credit can then only be spent on autumn sessions, and the overlap cannot
happen. If your make-ups are meant to carry across terms, **Only the class the client is
enrolled in** achieves the same thing from the other direction.

Lowering extra capacity does not help here — the seat the child takes is a normal free seat,
not an extra one.

## A client tried to book a make-up session and got a "session is full" error — is their credit lost?

No. The credit is never spent when the booking fails. If a client tries to book a make-up session that is already at capacity, Zooza rejects the booking and leaves the credit untouched.

This can happen when two clients try to book the same last spot at the same time — the first request succeeds and the second receives a "session is full" error.

**What to do:**

1. The client should return to their make-up session list and choose a different session.
2. If the client wants to wait for that specific session to open up, they can join its waitlist. When a spot becomes available, they will receive a notification with a link to claim it.
3. To confirm the credit is still available, check the booking's **Credits** tab in the admin panel.
## Booking a make-up the rules would not allow

New in October 2026, for the cases where the rules are right in general and wrong for this one family.

When you pick a make-up session as an admin, the finder has two modes:

| Mode | What it searches |
|---|---|
| **Allowed by make-up rules** | The sessions the client would be offered themselves. The default. |
| **Any session** | Every session in your company, including past ones and full ones. Make-up rules are not checked at all. |

**Any session** is the deliberate override. Use it to record a make-up the client was never going to be offered — most often one that has **already happened**, which the normal list can never show. If the session is full, Zooza asks you to confirm before taking it over capacity.

> The eligible list stops at the first 100 matching sessions. If what you want is further out, switch to **Any session** rather than scrolling.

## A make-up disappeared from the register

The parent booked a make-up, you saw it on the session, and now it is gone. That is deliberate.

If a parent cancels a make-up they had chosen, the attendance row for it is removed and the credit goes back to them, free to be spent on another session. From your side there is nothing left to show: the request was withdrawn before it happened, so leaving it on the register would only have you chasing somebody who is not coming.

**It depends on your settings.** Parents can only do this where your programme allows a make-up to be cancelled. If you would rather they could not, that is the *Allow clients to reschedule or change an already selected make-up session* setting.

To confirm what happened in a particular case, the booking's attendance history records the cancellation underneath the session.


## Can a client spend an unused make-up credit against their next programme?

Yes, if you let them. In the programme's **Make-ups** tile, **Make-up sessions options**
carries **"Allow the use of credit for a make-up session as a discount when purchasing a
programme"**.

Every credit has a value — the class price divided across its sessions — so the system
knows what one is worth. With this on, a client enrolling into a programme is offered the
chance to spend the credits they are holding as a discount on that purchase.

> **It is a trade, and it is final.** The credits are used up and **the client loses the
> right to those make-up sessions**. Somebody who is sitting on three credits and intends
> to use them should not take the discount.

Worth switching on where credits routinely expire unused — a parent gets something for
them instead of nothing, and you convert a liability into an enrolment. Worth leaving off
where your classes have the capacity to honour make-ups properly, because an attended
make-up is worth more to you than a discounted sale.

## What the make-up limit is counted against

**Limit for make-up sessions** is a number of make-ups. **Number of sessions for which the
limit is valid** is the window it is counted over.

Three make-ups per ten sessions is a different promise from three make-ups per term, and
the second field is what tells them apart. Leave it empty and the limit applies across the
whole class; set it to ten and the allowance refreshes every ten sessions.

> **This is the pair behind "my client says they have run out and I think they have not."**
> Check both numbers before the credits — the allowance may simply be counted over a
> shorter stretch than either of you assumed.

## Availability settings

Each of these drawers has an **Availability settings** section: the rules for *where* a
make-up may be taken, as opposed to how many or for how long.

That is where the scope lives — this programme only, selected programmes, selected billing
periods, selected venues, and on make-ups also other companies in your network. If a client
is being refused something you believe they are entitled to, the limit is usually here
rather than in the numbers.

## Related

- [MATKO — Diagnose why a make-up session is not showing](../troubleshooting/matko-replacement-diagnostic.md) — run a precise eligibility diagnostic for a specific credit and session
- [Make-up sessions complete guide](../guides/replacement-hours-complete.md) — full setup and workflow
- [Custom make-up sessions](../guides/custom-replacement-lessons.md) — instructor-approved custom replacement sessions
- [Cancellation log](../troubleshooting/cancellation-log.md) — track and audit session cancellations
- [Cancellation limit settings](../guides/cancellation-limit-settings.md) — configure cut-off windows
