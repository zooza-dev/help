---
title: "Booking form settings overview"
description: "Booking form behaviour is configured at three separate levels in Zooza. When you want to change something about the form, the right place to look..."
slug: "booking-form-settings"
type: "guides"
product_area: "Widgets"
sub_area: ""
audience: ["admin"]
tags: ["booking-form", "registration", "widgets", "online-booking", "customization"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-14"
related_articles: ["trial-sessions", "trials-faq", "late-bookings", "pay-as-you-go-faq", "programme-settings"]
---


# Booking form settings overview

Booking form behaviour is configured at **three separate levels** in Zooza. When you want to change something about the form, the right place to look depends on what you want to change.

| What you want to change | Where to go |
|---|---|
| How the form looks and behaves globally (button text, availability display, CSS) | **Team & Settings → Publish → widget → Configure** (Booking form) |
| What data the form collects (extra fields, date of birth, address) | **Programmes → programme → Additional fields** |
| Which classes appear, field labels, multiple children, communication | **Programmes → programme → Online booking → Edit** |
| Price, payment method, booking fee | **Programmes → programme → Settings** → the **Price** tile → **Price and payment** |

## Level 1 — Widget settings (global appearance and behaviour)

Go to **Team & Settings → Publish**, click your widget, then click **Configure** next to **Booking form**.

These settings apply to all programmes shown in that widget:

| Setting | Options | Notes |
|---|---|---|
| **Displaying availability** | Do not show / Current status (e.g. 10/10) / Text information (e.g. available slots) | Controls what capacity information clients see on the class list |
| **Text for the submit button** | Enrol / Enrol with obligation to pay / Log in | The label on the registration button |
| **Show the price in the class list when a class has a payment plan** | Total programme price / Hide price | Affects the **class list only**. Whichever you pick, a client who selects a payment plan then sees the total split into instalments — hiding it just keeps the full figure out of the browsing list |
| **Programme list display** | Dropdown / Grid | How the programme list is rendered. A grid suits a handful of visual programmes; a dropdown suits a long list |
| **Transfer the website visitor to the form** | Yes / No | If checked, visitors are automatically scrolled to the booking form |
| **Hide field for discount codes** | Yes / No | Hides the discount code input on the form |
| **Group rooms under one venue** | Yes / No | Clients pick a venue rather than a room, and the specific room is handled behind the scenes. For one address with several rooms the public does not need to choose between |
| **Use CSS** | Yes / No | If enabled, the form automatically adapts to your website's styling; you can also add custom CSS |

> **Note:** These are widget-level settings. If you have multiple widgets deployed on different pages, each widget can have its own configuration.

![The booking form's widget settings: displaying availability, the submit button text, price display, programme list display and the discount code field](../../assets/images/booking-form-settings-01.png)

## Level 2 — Additional fields (what data to collect)

Go to **Programmes** → open a programme → **Additional fields → Edit**.

Here you configure what extra information is collected during registration, on top of the standard name/email/phone fields. You can enable built-in fields (date of birth, address, child's name) or add up to 15 custom fields.

> Additional fields are a **standard part of the booking form**, available on every plan.

See [Additional fields on the booking form](additional-fields.md) for the full reference.

> **Note:** Additional fields are configured per programme. To use the same fields on multiple programmes, set up one programme and then use **Copy programme**.

![Screenshot — booking form settings](../../assets/images/booking-form-settings-02.png)

## Level 3 — Online booking settings (per-programme)

Go to **Programmes** → open a programme → **Online booking → Edit**.

This is where most per-programme form behaviour is configured.
![Screenshot — booking form settings](../../assets/images/booking-form-settings-03.png)

### Booking options

| Setting | Description |
|---|---|
| **Allow online booking** | Show or hide this programme from the online booking form. |
| **Priority** | Controls display order on the form (0–1000; higher number = shown first). Default is 0 (alphabetical). |
| **Display in catalogue** | Whether classes from this programme appear in the menu on your website. |
| **Booking Options Shown on Website** | Choose what clients can book: Default (client chooses), Full programme only, Trials only, Blocks only, or Trials or blocks. |

> **Priority orders programmes, not the classes inside them.** There is no setting that reorders the class list within a programme on the booking page — you cannot force it into day-of-week order, or put your most popular time first.
>
> What you can control is **which** classes appear, in the Class settings below.
>
> If the order matters to parents, put it in the names: "Monday 17:00", "Tuesday 18:00". Parents scan for their day rather than reading the list in sequence, so a clear name does more than the order would. It also survives you adding a class later, which a manual order would not.

### Multiple bookings (for twins / families)

| Setting | Description |
|---|---|
| **Allow multiple bookings for the programme** | Lets a parent enrol multiple children in a single form submission. |
| **Minimum number of bookings** | Minimum number of people per form submission (default: 1). |
| **Maximum number of bookings** | Maximum number of people per form submission (default: 5). |
| **Collect basic data from** | All (collect name/email/phone for each child) or Only the registrant (one set of contact details). |
| **Collect additional data from** | All (additional fields filled in for each child) or All except the registrant. |
![Screenshot — booking form settings](../../assets/images/booking-form-settings-04.png)
### Other booking visibility

| Setting | Description |
|---|---|
| **If the class reaches full capacity, do not show it in the booking form** | Hides the class once it is full. |
| **Hide from booking form N hours before the programme begins** | Stops showing the class on the form a set number of hours before it starts. This is the booking cut-off (lead time) — see below. |

#### The booking cut-off ("hide before")

**Hide from booking form N hours before the programme begins** is the only lead-time setting on the booking form. Three things about it catch people out:

- **It exists only for two programme types** — *Booking for the full programme duration* and *One-off event*. A Pay-as-you-go programme has no cut-off for individual session bookings: clients can book a session right up to its start.
- **It is locked while Late bookings are enabled.** The field is greyed out when **Price and payment → Advanced settings → Late bookings** is set to anything other than *Disabled*, because both features decide what happens to bookings after the programme has started. To change the hours: set Late bookings to *Disabled*, save, change the hours in **Online booking**, then switch Late bookings back on. The team has this flagged as a usability fix.
- **Since September 2026 it also applies to trial sessions.** The booking form no longer offers a trial session that starts inside the cut-off window (a 48-hour cut-off means no trial today for a session this afternoon). Before that, trials ignored the setting and could be booked until an hour before the session. Admins placing a trial from the booking detail are not limited by it — the cut-off is a booking-form rule. See [Trial sessions](../setup/trial-sessions.md).

### Class settings

Select which specific classes from this programme are visible in the online booking form.

### Customizing booking form (field labels)

You can rename the standard fields that appear on the form. The fields you can relabel are:

- Note
- Name
- Surname
- Email address
- Phone

Each field has a visibility toggle (eye icon) to show or hide it on the form.

> **The Note field cannot be made mandatory, and never could be.** It exists so a client can tell you something you did not ask about — an open box at the end of the form. Requiring it would defeat that purpose, so there is no mandatory toggle on it.
>
> If you need an answer to a specific question — a health condition, a preferred group, how they heard about you — do not rely on the Note field. Create an **additional field** for it and mark that field mandatory. You then get a labelled answer in its own column instead of free text you have to read and interpret.
>
> Worth checking if you thought Note used to be required: it is easy to conclude the behaviour changed, when what changed is that the question moved into an additional field on one programme and not on another.
![Screenshot — booking form settings](../../assets/images/booking-form-settings-05.png)
### Communication

| Setting | Description |
|---|---|
| **Send automatic email reminders the day before the session** | If enabled, a reminder is sent at 09:00 the day before each session. |
| **Confirmation email** | Choose which email template is sent after a standard booking. |
| **Confirmation email for lead collection** | Template sent after a lead collection booking. |
| **Session reminders** | Template used for session reminder emails. |
| **Preset signature** | Email signature used in outgoing messages for this programme. |

## Price and payment

Go to **Programmes** → open a programme → **Settings** → the **Price** tile → **Price and payment**.

Here you set the programme price, booking fee, price type (term / block / unit), payment method, and whether late bookings are automatically approved. See [Programme Settings Reference](../reference/programme-settings.md) for the full field list.

## Closing bookings shortly before a programme starts

**Hide from booking form (number of hours) before the programme begins** does what it says:
that many hours ahead of the start, the programme stops being bookable **and disappears from
the form altogether**.

It is in the programme's **Booking** tile, under **Online booking**.

> **Hidden, not just closed.** A parent looking for it will not find a greyed-out entry
> explaining why — the programme is simply not there. If somebody reports that a class
> "vanished from the website" on the morning it starts, this is the setting.

The class list in the app says so plainly when it happens: *the class has been hidden from
the booking form since …, setting: hide before the programme begins*.

## Related

- [Additional fields on the booking form](additional-fields.md) — full guide for data collection fields.
- [Customizing widgets](customizing-widgets.md) — CSS styling, embed code customization, URL filtering.
- [Allowing multiple booking](../faq/booking-faq.md) — collecting data from multiple attendees in one form.
- [Booking Widget FAQ](../faq/booking-widget-faq.md) — common questions about the booking widget.
- [Publish (Widgets) reference](../reference/publish-widgets.md) — full field reference for the Publish screen.
