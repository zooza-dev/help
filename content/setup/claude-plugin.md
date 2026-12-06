---
title: "Connect Zooza to Claude or ChatGPT (Zooza AI)"
description: "Use Zooza AI to manage classes, attendance, and schedules through conversation — no tab-switching. Connect it to Claude or to ChatGPT."
slug: "claude-plugin"
type: "setup"
product_area: "MCP"
sub_area: ""
audience: ["admin"]
tags: ["claude", "mcp", "ai", "connector", "integration", "automation"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-10-24"
related_articles: ["claude-plugin-faq", "integrations-hub"]
---

# Connect Zooza to Claude or ChatGPT (Zooza AI)

Zooza AI connects an AI assistant — Claude or ChatGPT — to your Zooza account via an MCP connector. Instead of switching between tabs, you can manage classes, schedules, attendance, and more through a simple conversation — in any language Claude supports.

**Prerequisite:** An active Zooza account with Admin access.

---

## Connect via Claude.ai

1. Open [claude.ai](https://claude.ai) and go to **Settings → Connectors**.
2. Click **Add connector** and enter:
   - **Name:** `Zooza`
   - **URL:** `https://mcp.zooza.app/mcp`
3. Click **Save**.
4. Sign in with your Zooza account — OAuth, same login as zooza.app.

The connector is active immediately.

---

## Connect via ChatGPT

**You need a paid ChatGPT plan.** Custom connectors are not available on the free tier.

These steps worked on 23 October 2026, in the **browser** at chatgpt.com. The desktop
app did not show the setting at all, so if you cannot find it there, open ChatGPT in a
browser instead.

1. Go to **[chatgpt.com/plugins](https://chatgpt.com/plugins)**.
2. If a Zooza entry is already there from an earlier attempt, **delete it first.** A
   half-finished connector will not repair itself, and it is the most common reason the
   steps below appear to do nothing.
3. Add a **custom MCP server** with the address `https://mcp.zooza.app/mcp`.
4. Click **Connect** and sign in. Two things to get right:
   - choose **Europe** as the region;
   - use **the same email address you log in to Zooza with**. A different address
     authenticates fine and then finds no account.
5. Check it worked: ask ChatGPT **`whoami`**. It should come back with your name and
   company. If it does not, the connector is listed but not actually authenticated —
   remove it and repeat from step 2.

> **Do not bother with developer mode.** ChatGPT itself, and other AI assistants, will
> often tell you to switch on developer mode and add the server there. We have watched
> that route fail. The plugins screen above is the one that works.

**If the menus do not match.** OpenAI has moved this setting repeatedly — roughly
monthly — so by the time you read this the wording may have changed again. Two things
that stay current when this page does not:

- **`zooza.app/#mcp`** in your Zooza account is the in-app guide we keep updated. Trust
  it over this page if they disagree.
- Ask ChatGPT to walk you through adding a custom MCP connector at
  `https://mcp.zooza.app/mcp` in *your* version of its interface. It knows its own menus.
  Just ignore it if it steers you to developer mode.

Once connected, everything below works the same as it does in Claude.

> **Then refresh the tool list.** Connectors cache the tools they learned on the day you
> connected — see [Zooza AI says it cannot do something I know it can do](../faq/claude-plugin-faq.md#zooza-ai-says-it-cannot-do-something-i-know-it-can-do).

---

## What you can do

Ask Claude anything about your Zooza data, or use it to take action.

**View programmes and groups**
> *"Show me all my active programmes and how many groups each has"*

![Claude listing 14 active courses with their class and registration counts](../../assets/images/mcp-programmes-list.jpg)

**Check your account and capabilities**
> *"Who am I in Zooza and what can you help me with?"*

Claude shows your identity, which companies you have access to, and a summary of what it can and cannot do yet.

![Claude showing user identity, connected companies, and a list of available capabilities](../../assets/images/mcp-whoami-capabilities.jpg)

**Create a new class**
> *"I want to create a new class in programme Little Helpers"*

Claude asks for any missing details one at a time — days, time, number of sessions. Once you answer, it shows a full schedule preview and waits for your confirmation before saving anything.

<video controls width="100%" style={{borderRadius: '8px', marginBottom: '1rem'}}>
  <source src="/video/mcp-demo-create-class.webm" type="video/webm" />
</video>

![Claude asking for class schedule details: which days, what time, how many sessions](../../assets/images/mcp-create-class-interview.jpg)

**Edit an existing class or session**
> *"Change the instructor for all upcoming Monday sessions in Little Helpers to Jana"*

> *"Move next Tuesday's 5pm session to 6pm and notify clients"*

Claude previews every change — how many sessions are affected, what will change — and only applies it after your confirmation. You can edit class settings (price, instructor, venue, capacity) or individual sessions (date, time, instructor, venue).

**Add more sessions to a class that already exists**
> *"Add one more session at the end of Little Helpers"*

> *"Add a make-up class on 4 May at 10:00"*

You do not have to rebuild the class to extend it. New sessions take the class's usual
time, length, instructor and venue unless you say otherwise, and are created **billable**
— so a priced class keeps charging for them. Claude lists the dates it is about to create
and waits for your confirmation.

**Change a programme's settings**
> *"Turn trial sessions on for Baby Swimming"*

> *"Take Little Helpers off online booking"*

Claude works one settings section at a time — basic info, pricing, online booking, trial,
make-up sessions, auto-enrolment, attendance, feedback, booking-form labels, or archiving
— and shows you the before → after difference before anything is saved.

**Mark attendance**
> *"Mark attendance for today's 10am dance class — Peter and Sofia were absent"*

**When a parent calls to report an absence**
> *"Remove Sofia from today's 3pm gymnastics session"*

You can ask Claude while handling the call — no need to navigate to the attendance screen first. Claude confirms the change and shows which session was updated.

**Add a session note**
> *"Add a summary to today's session: focused on breathing, 8 students attended"*

**Create a programme**
> *"Create a new programme called Baby Swimming, term payment, trials on"*

A genuinely new offering, not another run of an existing one — for that, add a class to the programme you already have.

**Email your clients**
> *"Email everyone in Little Helpers that Monday's session is cancelled"*

Claude works out the audience, drafts the message, and shows you both before anything is sent. **Email only** — WhatsApp is not available through the connector yet, however you phrase the request.

**Set up how a programme is paid for**
> *"Add a monthly payment template and apply it to Sofia's booking"*

Claude can create payment templates and apply a payment plan to a booking. It does not take payments, issue refunds, or produce invoices.

**Ask for the numbers**
> *"How full are my classes this term?"*

> *"Who hasn't paid?"*

> *"How many make-up credits are sitting unused?"*

Claude pulls the real, pre-aggregated figures out of your account and builds the report in
the conversation — occupancy, unpaid, attendance, trials, retention, churn, revenue,
clients by venue, and unused or expiring make-up credits. Every number comes from your
data; it does not estimate, and it will say so plainly when a period has nothing in it.
The default window is the last six months — ask for a different one.

**Set your vocabulary**
> *"Set up my vocabulary, I call 'courses' programmes. Ok?"*

Claude confirms it has learned your terms and uses them from that point on.

![Claude confirming it will use 'programmes' instead of 'courses' in all future responses](../../assets/images/mcp-vocabulary-setup.jpg)

---

## Working an enquiry from first contact to booking

Five tools added in late August 2026 chain together, so a parent's enquiry can be
tracked from the moment it arrives instead of living in your inbox.

> *"A parent emailed asking about Tuesday baby swimming — add her as a lead, tag it
> enquiry, and send her the class details"*

Then, a few days later:

> *"Any replies from leads this week? Anything still unanswered?"*

What each step does:

| Step | What Claude does |
|---|---|
| **Capture the enquiry** | Creates a **lead** from a name and email — a lightweight record you can track. |
| **Tag it** | Attaches a **label** so you can group enquiries and see where each one stands. |
| **Email them** | Sends the class details, previewed by you first. |
| **Read what came back** | Lists replies parents sent to your Zooza emails, and whether each is unread, needs a human, or is handled. |
| **Leave yourself a to-do** | Creates a to-do linked to the record, which you mark done, cancelled or reopened later. |

Four things worth knowing before you rely on it:

- **A lead is not a booking.** It sits on a lead-collection class, takes no payment, enrols nobody, and **sends the parent nothing** — it is a record for you. Convert it to a real booking when they commit.
- **Ask once.** Adding the same lead twice creates two records; Claude cannot tell it has already captured that enquiry.
- **Replies only appear if the original email went out through Zooza** on that registration. A parent replying to a message you sent from your own mailbox is invisible here.
- **Labels on a class can be seen by parents** on the public booking page. Labels on programmes and on bookings stay internal — so keep pipeline notes like *chasing* off the class itself.

The to-dos are the same ones in the app's to-do list — see [Manage your to-do list](../guides/todos.md).

---

## Start a new term

Since 22 November 2026 Zooza AI can roll a whole term over for you. Say *"start the new term"* and it
creates the billing period, then copies last term's classes into it: new sessions in the same weekly
pattern, the same blocks, and the clients who are enrolled.

> *"Start Spring 2027, 1 February to 10 April, copying the Winter classes"*

### How it goes

1. **The new term.** It asks for the name, the first day and the last day, and creates the billing
   period. It never guesses the dates. If a period with that name already exists it uses that one, so
   a rollover you started last week carries straight on.
2. **How big the job is.** It tells you how many classes the old term has and which will not be
   copied — lead-collection classes, archived classes, classes in archived programmes and classes
   with no sessions.
3. **How many sessions, and the clients.** Same as last term, or a set number. Carry the enrolled
   clients over, or copy the classes empty.
4. **Holidays.** Every holiday that lands on a session is put to you one at a time: **skip** it (a
   session is added at the end so the count stays the same), **run as normal**, or **exchange** it
   for another date you name. It never decides for you, not even on obvious public holidays.
5. **Moving up a level.** Tell it which classes change programme — Tots 1 → Tots 2 — and it carries
   each one up.
6. **Anything different this term.** Instructor, venue, room, capacity, price, online booking, name,
   day or time can all change on the way. Leave them out and everything is cloned as it was.
7. **The preview.** Before anything is written you get the full picture: how many classes, sessions
   and bookings, one row per class, and a list of the classes that need a look. Nothing is saved
   until you say yes.

Classes are copied in batches of up to 25. Ask *"how far has the rollover got?"* at any time and it
tells you which classes are done and which are left — so the job can be spread over days, or split
between several people.

### Things to know before you start

- **Nobody is emailed.** Not clients, not instructors. Announcing the new term is a separate step you
  decide on afterwards.
- **Only enrolled clients are carried.** Waiting-list bookings, late bookings and trial bookings are
  never copied. If someone on a trial decides to join, enrol them yourself afterwards.
- **Each carried client is charged the new class's price** and its registration fee, with no payment
  plan attached. Plans and any individually agreed prices are set afterwards, per booking.
- **Block names cannot be changed in a copy.** Carried clients find their blocks again by name.
- The amounts in the preview are indicative — Zooza recalculates each one as the class is copied.

### Briefing it well

The rollover is the biggest write you make all year, and a vague brief is where it goes wrong. Say
what you want changed **and what you want left alone**:

> Copy all Tuesday classes from Autumn 2026 to Winter 2027, moving each class up one age level.
>
> Winter term starts on: [date]
> Winter term ends on: [date]
> Holidays with no sessions: [dates]
>
> Copy the classes, sessions and bookings into the new term.
>
> - Do not change or override any prices, including unit prices.
> - Do not calculate or adjust booking amounts — let Zooza work them out from the sessions.
> - Do not change any billable settings.
> - Show me a preview of the classes, dates, session counts and bookings before making changes, and
>   do not copy until I confirm it.

The rules about prices matter. Asked to produce a particular total, an AI will reach for the unit
price to get there, and you end up with a figure nobody can explain later. Give it the term dates and
the holidays and let Zooza do the arithmetic.

If you want a class to deliver more sessions than it charges for, do not solve it with the price.
Copy the class, then mark the sessions you are not charging for as non-billable — see
[Billable sessions](../guides/billable-sessions.md).

### Afterwards

Check these before you announce anything:

- Classes carrying more clients than their capacity allows.
- One booking's amount in each programme, to confirm it came out as you expected.
- Trials and waiting lists, which were not carried.

---

## Skills — guided multi-step operations

Skills are structured guides for more complex operations. Claude asks questions one at a time, validates inputs, and shows a preview before saving.

| Skill | How to start | What it does |
|---|---|---|
| Create a class | `/class-management` or *"I want to create a new class"* | Programme → location → instructor → schedule → preview → confirm |
| Set vocabulary | `/zooza-setup` or *"Set up my vocabulary"* | Teaches Claude your preferred terms — saved across conversations |
| Start a new term | *"Start the new term"* | Creates the billing period, then copies last term's classes, sessions, blocks and enrolled clients into it |
| Send feedback | *"I want to report a bug"* | Sends a message directly to the Zooza team |

---

## Preview before saving

When creating a class, Claude always shows a table of planned sessions **before saving anything**. Check dates, times, and instructors — if anything looks wrong, say so and Claude will adjust.

![Schedule preview showing 10 Monday sessions from June to August before the class is saved](../../assets/images/mcp-schedule-preview.jpg)

Saving only happens after your explicit confirmation.

---

## Works in multiple languages

Claude responds in the language you write in — Slovak, Czech, Hungarian, Romanian, English, or any other language Claude supports. Data from Zooza is displayed in your account's configured language.

---

## Model performance

Zooza AI supports multiple Claude models. You can compare their accuracy, speed, and cost directly in the app: go to **Settings → Zooza AI → Model performance**.

The comparison is based on real requests and updated periodically — use it to choose the model that best fits your priorities (accuracy vs. speed vs. cost).

---

## What it can't do yet

Some things still need the Zooza web app. As of **5 September 2026**:

| Not available through Claude | Where to do it |
|---|---|
| **Cancelling or deleting a session** — Claude moves, edits and adds sessions, but does not call one off or remove one | Calendar → the session. To clear a whole time slot, open **Sessions**, filter to that slot, and delete in bulk |
| **Taking payments, refunds and invoicing** — templates and payment plans yes, money no | Payments |
| **WhatsApp messages** — email works, WhatsApp does not | Communication |
| **Staff accounts and permissions** | Settings → General → Access |

> **Deleting is withheld on purpose.** Bulk delete is powerful enough that nobody
> should be able to trigger it by accident in a conversation, so it is not one of the
> assistant's actions. Doing it yourself takes under a minute: **Sessions**, filter to
> the time slot you want gone, select, delete. This is the usual answer when a venue
> drops a day from the timetable.

If something is missing that would help your work, say so in the conversation:
*"I want to suggest a feature."* It reaches the team with the context of what you
were trying to do.

> **Claude says it cannot do something you have read about here?** Refresh the
> connector's tool list — it does not update itself. Your connector kept the list it
> learned on the day you connected, so anything that shipped since is invisible to
> it, and it will tell you so with complete confidence. In Claude, refresh the tools
> from your connectors screen; in ChatGPT, **Settings → Apps → Zooza → Refresh**.
> Full steps, including what to do when refreshing is not enough:
> [Zooza AI says it cannot do something I know it can do](../faq/claude-plugin-faq.md#zooza-ai-says-it-cannot-do-something-i-know-it-can-do).
>
> This is worth doing now if you connected before September 2026 — the enquiry tools,
> adding sessions to an existing class, programme settings and the reports above all
> shipped after that.

---

## See also

- [Zooza AI FAQ](../faq/claude-plugin-faq.md) — pricing, security, and troubleshooting
- [Integrations](./integrations-hub.md) — overview of all Zooza integrations
