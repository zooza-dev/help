---
title: "Programme Settings"
description: "Programme settings are organised by the stage a family is at. Find any setting with the search, open it in its own drawer, and it saves as you go."
slug: "programme-settings-reference"
type: "reference"
product_area: "Programmes"
sub_area: ""
audience: ["admin"]
tags: ["reference", "ui-reference"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: true
last_converted: "2026-12-20"
---

# Programme Settings

Programme settings were rebuilt in November 2026. The screen is no longer a set of cards
organised by Zooza's features — it is organised by **the stage a family is at**, and every
setting opens in a drawer of its own.

> **Navigation:** **Programmes** → open a programme → the **Settings** tab.

![The Settings tab: the Setup card with its answers, the search field reporting matching settings, and the Joining stage with the Trial tile](../../assets/images/reference/programme-settings-hub.png)

## How the screen is laid out

**Setup, at the top.** The handful of decisions that shape a programme, shown as answers
rather than fields: programme type, for children, payment, online booking, booking form,
attendance, trial, next term, feedback, extra sessions. **Review setup** reopens the flow
on the Overview tab to change them.

**Search, under it.** The fastest way in, and the one to teach people. It reports how many
settings match as you type and highlights them inside the tiles. It searches field names,
their aliases, the help text **and the options inside lists** — so searching for an extra
field by its own name finds the tile holding it.

**Stages, then tiles, then rows.** Each row is a group of settings with its current value
beside it. Clicking one opens its drawer.

| Stage | Tiles |
|---|---|
| **Joining** | Booking · Booking form · Trial |
| **Paying** | Price · Payment collection |
| **Attending** | Make-ups · Extra sessions |
| **Keeping in touch** | When a class ends · Messages to clients · Feedback and reviews |
| **About the programme** | Programme details · What clients see |
| **Switched off** | Anything turned off, kept together at the bottom so the rest stays short |

## Inside a drawer

![A settings drawer: the fields on the left, and a help pane on the right with the group's explanation and links to related settings](../../assets/images/reference/programme-settings-drawer.png)

Three things are worth knowing before you change anything.

**There is no Save button.** The drawer says **"Changes save automatically."** Close it
when you are done. If you are used to clicking Save and then checking it took, you can
stop.

**The help pane on the right explains the group**, and switches to a field's own help when
you hover or click it. At the bottom it lists **Related settings** — the other drawers
affecting the same outcome, which is usually where the second half of an answer lives.

**Every drawer has its own address**, so a link to one is a link to that exact group.
Older links of the form `?edit=price` still work: they are mapped to the drawer the setting
now lives in, so bookmarks and older articles still land in the right place.

> **Looking for a setting and not finding it?** Use the search before hunting through
> tiles. A setting that depends on another one — a price field that exists only once you
> have chosen a price type — is hidden until the thing it depends on is set, and the search
> finds it anyway.

## The settings themselves

The groups below are the same settings, listed by what they do. Where a group has moved
tile, the stage is named beside it.

## Price and payment

Controls how much clients pay and how payments are collected. For a full explanation of each pricing model, see [Price and payment setup](../guides/price-and-payment-setup.md).

![Price → Price and payment drawer: how you want to collect payment, shown as scheduled payments with term payment](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-price.png)

*Tile: **Price**.*

| Field | Description |
|---|---|
| `How do you want to collect payments?` | **One off payment** — single charge. **In scheduled payments** — recurring (term, membership, subscription). |
| `Price type for programme` | **Term payment** — total price split into instalments by frequency. **Membership** — recurring charge at a fixed interval. |
| `Booking fee` | One-time fee charged at booking. |
| `Advanced settings` | Expandable section on **Price and payment**, with: Late bookings policy, Aliquot price calculation, Include Initial Full Scheduled Payment, Planned number of sessions, Payments are managed by registrant. Down payment is **not** here — it is its own item under Price. |
| `Down payment` | None, Fixed amount, or Percentage of total price. |

When changing the price type, a confirmation dialog warns that incompatible payment plans will be deleted from the programme and all timetables.

## Online booking

Controls how the programme appears on your public booking forms.

![Booking → Online booking drawer: the booking options for this programme](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-online-booking.png)

*Tile: **Booking**.*

### Booking Options

| Field | Description |
|---|---|
| `Allow online booking` | Master toggle — shows/hides the programme on your website. |
| `Priority` | Display order (0–1000). Higher priority = higher in the list. Default: 0. |
| `Display in catalogue` | Show classes in the website menu. |
| `Booking Options Shown on Website` | **Default** — client chooses. **Full programme only**, **Trials only**, **Blocks only**, **Trials or blocks**. |
| `Allow multiple bookings for the programme` | Enables parents to enrol multiple children at once (e.g., twins). |
| `Minimum / Maximum number of bookings` | Min and max children per form submission. |
| `Collect basic data from` | **All** enrolled or **Only the registrant**. |
| `Collect additional data (additional fields) from:` | **All** enrolled or **All except the registrant**. |

### Other

| Field | Description |
|---|---|
| `If the class reaches full capacity, do not show it in the booking form` | Hides full classes entirely (instead of showing "class full"). |
| `Hide from booking form N hours before the programme begins` | Auto-hides the programme before it starts. |

### Date display in widgets

Added November 2026. Chooses how the start and end of a class are written in the booking,
profile and map widgets — a **Preset style**, or **Custom** if you need an exact pattern.

| Field | Description |
|---|---|
| `Start date format` | How the class's start date is written. |
| `End date format` | How the class's end date is written. |

Each client still sees the date in their own widget's language; this picks the *shape*, not
the language.

### Class Settings

Select which classes (timetables) are available for online booking. Toggle individual classes or use **Choose all**.

### Customizing Booking Form

| Field | Description |
|---|---|
| `Custom field name: Note` | Custom label for the note field. |
| `Custom field name: Name` | Custom label for the name field. |
| `Custom field name: Surname` | Custom label for the surname field. |
| `Custom field name: Email address` | Custom label for the email field. |
| `Custom field name: Phone` | Custom label for the phone field. |

### Communication

| Field | Description |
|---|---|
| `Send automatic email reminders the day before the session` | Sends reminders at 09:00 the day before. |
| `Confirmation email` | Template used after booking. Click **Edit** to customize. |
| `Confirmation email for lead collection` | Separate template for lead-collection timetables. |
| `Session reminders` | Template for session reminder emails. |
| `Preset signature` | Select a pre-configured email signature. |

## Make-up Sessions

Controls whether clients can book make-up sessions for missed classes.

![Make-ups → Make-up sessions options drawer, with Allow make-up sessions switched on](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-make-up-sessions.png)

*Tile: **Make-ups**.*

### Make-up Sessions Options

| Field | Description |
|---|---|
| `Allow make-up sessions` | Master toggle. |
| `Make-up sessions are assigned by an administrator` | Turn this on and clients cannot pick a make-up themselves — someone on your team books it for them. |
| `Allow the use of credit for a make-up session as a discount when purchasing a programme` | Lets an unused make-up be spent as money off the next purchase instead of as a session. Using it marks the affected make-up sessions as used. |
| `Allow tailored make-up sessions` | Lets clients request a tailored (custom) make-up session. |
| `Automatic approval of tailored make-up sessions` | Auto-approves or requires admin review. |
| `Allow make-up sessions at other companies` | Partner company make-ups (cross-company). |

### Make-up Sessions Settings

| Field | Description |
|---|---|
| `Limit for make-up sessions` | Maximum number of make-ups per client per period (e.g., 4). |
| `Number of days to use make-up sessions` | Deadline for using a make-up after the missed session. |
| `Apply days` | Which end of the class the deadline counts from: **Before end of class** or **After end of class**. |
| `Allow customers to purchase/exchange an already used make-up session` | Allows rebooking used make-ups. |
| `Flexible limit of make-up sessions` | Makes the limit soft — e.g., if limit is 3, client gets entitled to 3 make-ups every N sessions. |
| `When cancelling of the make-up session, return the credit to the client` | Controls what happens when a client cancels their make-up. |

### Restrictions on the Use of Make-up Sessions

Customize restrictions by:
- **Billing period** — limit make-ups to specific billing periods.
- **Programme** — limit to specific programmes.
- **Venue** — limit to specific locations.
- **Class** — limit to specific classes.

## Programme Settings (Basic Info)

Core programme identity and type.

![Programme details → Basic informations drawer: programme type, name, URL address and description, with the help pane beside it](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-settings.png)

*Tile: **Programme details**.*

### Basic Information

| Field | Description |
|---|---|
| `Programme name` | Public name shown on booking forms and your website. |
| `Product Code (SKU)` | Networks only. Picked from the codes the HQ maintains, so the same kind of programme reports together across every unit. The field's own note says it: *"used by Master Franchisor to properly report performance of your programme"*. A standalone company can leave it alone. |
| `URL address` | Custom URL slug for the programme page. |
| `Programme description` | Rich text description shown during online booking. |
| `Archive` | Archive the programme (hides it from active lists). |

### Additional Settings

| Field | Description |
|---|---|
| `Programme type` | Programme (instructors, sessions) or other types. |
| `Target audience / Class type` | **Group Classes** or **1-To-1 classes**. |
| `For children` | Uses child-oriented wording on booking forms. |

### Labels and Colour

- **Labels** — add tags to categorize the programme.
- **Colour** — select a colour for calendar display and visual identification. Choose from preset colours (each with a creative description) or use custom colours.

## Additional fields

Configures extra data fields on the booking form. For a step-by-step guide, see [Additional fields on the booking form](../guides/additional-fields.md).

![Booking form → Standard fields drawer, with the Clone to action for copying the setup to other programmes](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-additional-fields.png)

*Tile: **Booking form**.*

| Field | Description |
|---|---|
| `Extend booking form with additional fields` | Master toggle. |
| `Date of birth` | Show on form, custom label, mandatory flag. Optionally restrict booking by age (min/max, by date of birth or by age). |
| `Child's full name` | Show on form, custom label, mandatory flag. |
| `Address` | Simple (single field) or Structured (street, city, zip code). |
| `Number of occupied slots` | Relevant for sessions (e.g., birthday parties). |
| `Business name` / `Business address` / `Business ID` / `Tax ID` / `VAT` | Business/invoice fields. |
| `Identification (birth) number` | National ID field. |
| `Additional field 1` … `Additional field 5` | Always shown. Each can be Text or Choice; a Choice field is built from key/value pairs. Press **Add field** to reveal the next one — there are fifteen in total, and the ones above five appear only once added or in use. |

## Trial

Configures trial session behaviour for the programme.

![Trial → Trial settings drawer: the trial type options and the classes included in the trial](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-trial.png)

*Tile: **Trial**.*

### Trial Settings

| Field | Description |
|---|---|
| `Trial type` | **None**, **Free Trial (Single Session)**, **Paid Trial (Single Session)**, **Free Trial (Multiple Sessions)**, **Lead collection** — each with different billing and session behaviour. |
| `Unit Price for Trial` | Price per trial session (if paid). |
| `Sessions Shown in Form` | **By number of days** — limited by date range. **By number of sessions** — limited by session count. **By dates** — specific date range. |
| `Session capacity` | **Currently available capacity** or **Force capacity** (override). |
| `Reserve seat for trial attendee` | Holds a spot during the trial period. |
| `Trial Length Method` | **Days** — number of days the trial remains active. **Sessions** — number of sessions. |
| `Trial Length` | Number of days or sessions. |

### Timetables Included in Trial

Select which timetables are available for trial bookings. Toggle **Automatically add newly created timetables to trial**.

### Automation Settings

| Field | Description |
|---|---|
| `Automation status` | Active/inactive toggle. |
| `Send booking link` | Sends an enrolment link after the trial ends. |
| `Send follow-up` | First follow-up email after N days. |
| `Send second follow-up` | Second reminder after additional N days. |
| `Automatically transition trial to lost` | Auto-marks abandoned trials as "Trial Lost". |
| `Change the status to "Trial Lost" after N days` | Timeout in days. |
| `Send notification to client after trial has been lost.` | Notifies the client when their trial expires. |
| `Automatically mark abandoned trials` | Marks unattended trial bookings. |

## Auto-Enrolment

Controls what happens when a client's current class/timetable is ending.

![When a class ends → Continuation for this programme's clients drawer](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-auto-enrolment.png)

*Tile: **When a class ends**.*

| Field | Description |
|---|---|
| `Auto-enrolment type` | **None**, **Suggest classes** (Zooza offers suitable classes and the client enrols in one with a single click), **Duplicate current class** (1-to-1 classes only — Zooza prepares an identical future class for you to approve). |
| `Notify the client N days before the class ends` | Days before expiry to send the notification. |
| `Keep client in auto-enrolment for N days` | How long the offer stays visible in the client's profile (0 = default 30 days). |
| `Auto-enrolment message` | Rich-text message sent to the client when their class is ending and auto-enrolment is open to them. |

### Filtering Options

| Field | Description |
|---|---|
| `Choose billing periods` | All, only enrolled period, or selected periods. |
| `Choose programmes` | All, only enrolled programme, or selected programmes. |
| `Age from` / `Age to` | Filter offered timetables by child age. |
| `Distance` | Limit by distance (km) from the client's current location. |

### Timetables in Auto-Enrolment

Select which timetables to offer to returning clients. Must be explicitly enabled per timetable.

## Feedback

Controls automatic feedback collection.

![Feedback and reviews → Feedback drawer: which bookings are asked, from a chosen date onwards](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-feedback.png)

*Tile: **Feedback and reviews**.*

| Field | Description |
|---|---|
| `Request feedback from bookings that were created after this date` | Only bookings after this date receive feedback invites. |
| `Request a provisional feedback (after the 4th session)` | Sends a mid-programme feedback request. |
| `Request feedback after programme has finished` | Sends feedback after the last session. |

## Attendance

Controls attendance tracking and session rescheduling.

![Attendance drawer with Track attendance switched on](../../assets/images/reference/prog-programmes-wiggle-wonders-0-12-months-settings-attendance.png)

*Tile: **Attendance**.*

| Field | Description |
|---|---|
| `Track attendance` | Disabling removes make-up session availability and cancels session notifications. Useful for summer camps or daily programmes. |

### Allow Session Reschedule

| Field | Description |
|---|---|
| `Allow rescheduling of sessions` | Lets clients reschedule their own sessions (respects instructor availability). |
| `Automatically approve requests for session rescheduling` | Auto-approves reschedule requests. If disabled, the instructor must approve each request. |
| `A session can be rescheduled only once` | A session a client has already moved cannot be moved again. |
| `Limit rescheduling in` | `days` or `months` — which of the two fields below applies. |
| `Clients can reschedule a session up to N days from its original date` | **Days mode.** Counts both ways, so the session can move earlier by the same amount. |
| `Clients can reschedule a session up to the end of N months from its original date` | **Months mode.** From the start of the Nth month before the session's month to the end of the Nth month after it. |
| `Clients can reschedule a session that is no more than N days from today` | How far ahead a session may be for the client to start moving it. Empty = no limit. `0` = only on the session's own day. |
| `Instructors must follow the same limits (owners, assistants and main instructors are exempt)` | Off by default. See below. |

**Worked examples.**

| Setting | A session on | Can move to |
|---|---|---|
| 30 **days** | 15 March | 13 February – 14 April |
| 1 **month** | 3 January | 1 December – 28 February |

Past dates are never offered, whatever the window says.

**The defaults are 30 days and 30 days ahead**, which is exactly how Zooza behaved before these
fields existed — so nothing changed for anyone until they touch the settings.

> **The instructor switch is narrower than it looks.** With it on, the limits apply to
> instructors, external instructors and receptionists in three places: approving a client's
> request, changing a session's date, and cancelling a session with a replacement date. Owners,
> assistants and main instructors are never limited.

> If both make-up sessions and rescheduling are enabled, a warning appears: clients can both cancel and request a make-up, which may cause confusion.

## Metadata

Attach typed key-value data to a programme — for internal tagging, integrations, or exposing structured data to the booking widget.

The **Metadata** card appears on the programme Settings page. Each row is a key-value pair.

| Control | Description |
|---|---|
| **Add metadata** | Opens the key picker. Type to search existing keys or create a new one inline. |
| Key | Short identifier (e.g. `difficulty`, `min_age`). Scoped to your company. |
| Value | Typed according to the key's value type: Text, Number, Yes/No, or JSON. |
| Public | Whether the value is exposed to the registration widget (set at key level, not per-programme). |

**Creating a new key inline:** type a name that doesn't exist → press Enter → fill in value type and public flag → confirm. The key is created and reusable on all programmes.

> **Manage all keys centrally:** Go to **Settings → General → Metadata keys** to rename keys, toggle public visibility, or delete a key and all its assigned values.

### Metadata exists on programmes only, not on classes

This is the constraint to design around when you want to filter your public offer by something Zooza does not model natively — level (A1–C2), format (in person / online), intensity, focus.

- **Programme level:** metadata. Use it for anything that describes the *offering*.
- **Class level:** no metadata. Use **tags** on the class instead.

The distinction matters because people usually discover it halfway through building a filter. If "A2 conversational, online" identifies a *programme* in your setup, metadata works. If it identifies one specific *class* within a programme, you need tags.

Public metadata is readable by the registration widget, so it can drive both your own site's filter and how the course tiles render — see the [registration widget metadata reference](https://docs.zooza.online/widgets/registration-widget/#metadata_in).

> **How integrators usually build this.** Rather than querying Zooza on every page load, partners cache the courses and classes once a day and build the filter and listing from that cache. Only the pre-filled registration form then points at live availability. This keeps a large catalogue fast and means a Zooza hiccup does not take your course listing down with it.

Ordering is separate from filtering: the booking form sorts courses alphabetically until you give them a **Priority** (0–1000, higher first). If your filter returns the right courses in an unhelpful order, that is the setting you want, not metadata.

---

## Metadata

A programme can carry your own key/value pairs — a code for an accounting system, a
category your website filters on, anything Zooza has no field for.

| Field | What it is |
|---|---|
| `Key name` | The name you refer to it by. Used as-is, so keep it short and stable |
| `Value type` | What kind of value it holds |
| `Public` | Whether the booking widget may read it |

> **Rename a key and anything reading it stops finding it.** A website filtering on a
> metadata key is matching the name you typed. Decide the name once.

Keys are defined for the account under **Settings → General → Metadata keys**; the values
are set per programme here.

## Related

- [Programmes List](programmes-list.md) — the main programmes view.
- [Programme Automations](programme-automations.md) — booking, payment, and enrolment automations.
- [Payment Options Guide](../guides/payment-options.md) — how to configure payment methods.
- [Trial Sessions Setup](../setup/trial-sessions.md) — step-by-step trial configuration.
- [Online Registration Setup](../setup/online-registration.md) — publishing your booking forms.
