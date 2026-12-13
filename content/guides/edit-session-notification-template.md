---
title: "Edit automatic notifications of an upcoming session"
description: "The automatic notification is one of the messages that you can customise in the message templates."
slug: "edit-session-notification-template"
type: "guides"
product_area: "Communication"
sub_area: "Email"
audience: ["admin"]
tags: ["email"]
status: "published"
source_legacy_path: "legacy/0004_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-13"
related_articles: ["message-templates","online-and-hybrid-classes","booking-form-settings","cancellation-limit-settings"]
---
<!-- TIME for sending upcoming sessions reminders is gone, when is it sent? -->
# Edit automatic notifications of an upcoming session

The [automatic notification](automatic-session-notification.md) is one of the messages that you can customise in the message templates. You can adjust the message text to suit your organisation's needs:

1. Change the way of reaching out
2. Change the terminology (cancel session for the session/exercise)
3. Add written information on the latest time to cancel the session

## Setting up the template

Message templates can be found under **Communication → Templates**.

![Communication menu - message templates](../../assets/images/communication-menu-message-templates.png "Communication menu - message templates")

When you open the window, you will see a longer list of different templates. This particular template can be found a little further down in the **Notifications** section.

![Notifications section in templates](../../assets/images/notifications-section-templates.png "Notifications section in templates")

The prepared text in the template is for your inspiration and needs to be checked. It should contain written information on the latest date by which the client can log out from the session. However, this is only textual information and is not linked to the sign-out rules you have set up in Zooza. You can set the latest possible time to log out or check your settings in **Settings --> General settings**.

![General settings - sign-out rules](../../assets/images/general-settings-signout-rules.png "General settings - sign-out rules")

## Time to send a reminder

You can set the time when the email is sent to the client directly in the template, under the template name, above the subject and the text of the email. The time can be set between 0-24 hours. The reminder is sent the day before the session.

![Reminder send-time setting](../../assets/images/reminder-send-time-setting.png "Reminder send-time setting")

> **Tip:** Set the reminder to send so that the client has enough time to cancel, according to your rules. For example, if you have set the log-out time in Zooza to a fixed hour -- until 22:00 the day before the session -- sending a reminder at 18:00 creates at least a 4-hour window for the client to log out.

For instructions on how to edit message templates and how to use dynamic tags, see the [message templates manual](message-templates.md).

## Sending it for some programmes and not others

**The switch is on the programme, not in the template.** This is the thing people hunt for in
the wrong place — there is no field in the template that limits it to a kind of programme.

Open the programme → **Settings** → **Online registration** → the **Communication** section,
and turn **Sending automatic email notifications the day before the session** on or off there.
Do it per programme. New programmes start with it on, so a brand-new account has it running
everywhere.

So "only my online classes should get the reminder" is: switch it off on every in-person
programme, and leave it on for the online ones.

## Giving the online programmes their own wording

Once the reminder only goes to your online programmes, you probably want the joining link in
it. Make a **custom variant** of the session reminder template in **Communication → Templates**
and put <code>&#42;&#124;ONLINE_MEETING_LINK&#124;&#42;</code> in it.

The link itself is set **on the class**: pick the platform (Google Meet, Zoom) and paste the
meeting URL in the class settings. Zooza then puts it into the reminder, and shows it in the
client's own profile shortly before and during the session, so a parent who deletes the email
still has a way in.

> If different sessions of the same class use different links, use
> <code>&#42;&#124;EVENT_ONLINE_MEETING_LINK&#124;&#42;</code> instead — the session's link
> wins over the class's when both exist. See
> [Online and hybrid classes](../business-models/online-and-hybrid-classes.md).
