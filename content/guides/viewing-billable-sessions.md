---
title: Tracking billable sessions and class progress
description: Where Zooza shows which sessions are charged for, how far a class has got, and how to find classes with more or fewer sessions than planned.
slug: tracking-billable-sessions
type: guides
product_area: Classes
sub_area: ""
audience:
  - admin
tags: ["booking", "class", "client", "discount", "instructor", "payment", "programme", "session"]
status: published
source_legacy_path: legacy/0043_Welcome to Zooza.html
source_language: en
needs_screenshot_replacement: true
last_converted: "2026-12-06"
related_articles: ["billable-sessions","creating-a-class","price-and-payment-setup"]
cssclasses:
---

# Tracking billable sessions and class progress

A **coin icon** marks a session that is charged for. Sessions are billable by default, so on most
classes every session carries one — see [Billable sessions](billable-sessions.md) for the rule itself.
This page is about where that shows up, and how to check a class against the number of sessions you
planned for it.

> **This page changed on 1 December 2026.** Class progress used to be counted differently on classes
> that had a billable-sessions number set. It no longer is: every class is counted the same way, and
> the number — now called **Planned number of sessions** — is shown alongside rather than replacing
> the count.

## Class progress

In the class list, the button next to the **Sort** drop-down opens the view settings, where you switch
between seeing **class bookings** and **class progress**. The choice is remembered for you across
sessions.

![Switching the class list between bookings and class progress in the view settings](../../assets/images/viewing-billable-events-01.png)

Class progress shows **sessions already held, out of sessions scheduled** — every session, whatever its
billable state. Cancelled sessions are not counted.

![The class list in progress view, each class showing sessions held out of sessions scheduled with a progress bar](../../assets/images/class-list-progress.png)

If the class or its programme has a **planned number of sessions**, that number appears in brackets
after the progress. So `2/4 (10)` reads: 2 sessions held, 4 scheduled, 10 planned.

The number in brackets is a plan, not a count — it is there so you can see at a glance that the class
does not have more or fewer sessions than it is supposed to deliver. It does not affect the price.

## Finding classes with more or fewer sessions than planned

Zooza flags the gap in three places:

- **On the class**, under the planned number: *"This class has 2 more sessions than planned"* or
  *"...2 fewer sessions than planned"*.
- **On a session**, the same notice about the class it belongs to.

  ![Notice on a session detail that the class has more sessions than planned](../../assets/images/viewing-billable-events-05.png)

- **In the class list**, the filters **More sessions than planned** and **Fewer sessions than planned**
  pull up every affected class at once.

  ![Class list filter for classes with more or fewer sessions than planned](../../assets/images/viewing-billable-events-07.png)

The comparison is always planned against scheduled — billable or not.

## On the class's own sessions

Open a class and its **Sessions** list marks each one: a coin next to the status means that session is
charged for.

![A class's session list, each session showing its status with a coin icon for the sessions that are charged for](../../assets/images/class-sessions-billable-coins.png)

## In the calendar

A coins icon on the calendar tile tells you the session is charged for.

![Coins icon on a calendar tile marking a session that is charged for](../../assets/images/viewing-billable-events-08.png)

The same icon appears in the **Status** section when you open the session.

![Coins icon in the Status section of a session opened from the calendar](../../assets/images/viewing-billable-events-09.png)

A cancelled session keeps its coin if it is still charged for — that is a session that was cancelled
without a replacement, so the icon is telling you the truth. See
[Cancelled sessions and replacements](billable-sessions.md).

## In the instructor report

The **Paid** column marks the sessions that are charged for.

![Paid column in the instructor report marking charged sessions](../../assets/images/viewing-billable-events-10.png)

## In the client's profile

On the programme report in the client's profile, **Total sessions** shows the class's planned number of
sessions when one is set, and otherwise the number of sessions scheduled in the class.

![Total sessions on the programme report in a client's profile](../../assets/images/viewing-billable-events-11.png)

## Related

- [Billable sessions](billable-sessions.md) — which sessions are charged for and how to change it.
