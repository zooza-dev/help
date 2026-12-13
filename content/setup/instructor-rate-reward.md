---
title: "Setting the rate/reward for instuctors"
description: "Within the application, you can determine the rates for work and then calculate the monthly remuneration for individual instructors."
slug: "instructor-rate-reward"
type: "setup"
product_area: "Settings"
sub_area: ""
audience: ["admin"]
tags: ["booking", "cancellation", "import", "instructor", "invoice", "location", "loyalty", "payment", "programme", "role", "session", "settings"]
status: "published"
source_legacy_path: "legacy/0060_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-13"
related_articles: ["managing-instructors","instructor-substitution","billable-sessions","instructor-attendance-management"]
---

# Setting the rate/reward for instuctors

![Setting the rate/reward for instuctors](../../assets/images/group-connection-02.png)

Within the application, you can determine the rates for work and then calculate the monthly remuneration for individual instructors. You set the rate for the work according to your needs. Thus, you can enter an hourly, 45-minute or performance (one-time) rate. This setting will then allow you to calculate monthly rewards for instructors. This functionality is only available for owner accounts.


The definition of the rates and their application is done in 3. steps.


## 1. Create a rate

1. click on the *Settings *tab and select *Instructors*.
 ![click on the Settings tab and select Instructors](../../assets/images/instructor-rate-reward-02.png)
2. Then click the *Add Rate *button at the top of the screen
 ![Then click the Add Rate button at the top of the screen](../../assets/images/instructor-rate-reward-03.png)
3. Enter a title, the duration in minutes, and then click *Add*.
 ![Enter a title, the duration in minutes, and then click Add](../../assets/images/instructor-rate-reward-04.png)

## 2. Determine the value of the rate


The created rates will be displayed for each instructor you have within your organisation. Then it’s up to you which one you use for a given instructor. You determine the price per rate for the instructor only in this step.

1. click on the *Instructors *tab and select a instructor
 ![click on the Instructors tab and select a instructor](../../assets/images/instructor-rate-reward-05.png)
2. then click on the *Profile *tab
 ![then click on the Profile tab](../../assets/images/instructor-rate-reward-06.png)
3. At the bottom of the profile, click on the *Pen *icon next to the rate you want to set for the instructor and enter the value (amount). Then click the *Save *button.
 ![At the bottom of the profile, click on the Pen icon next to the rate you want to set...](../../assets/images/instructor-rate-reward-07.png)

## 3. Setting the rate on the class


The rates so established still need to be determined at the class level in order for the class to be accounted for accordingly.


You enter the rate on the class as well as all other parameters (name, location, instructor…):

![You enter the rate on the class as well as all other parameters (name, location,...](../../assets/images/instructor-rate-reward-08.png)

It is important to note that the above class rate will also apply to the additional class instructor if they are there. His rate may be different from that of the main instructor, but in order to calculate it well, it is necessary to have it defined for both instructors – see. step no. 2.
More information about the secondary instructors can be found in the tutorial.

## Adding rate to existing class


It you already have your class created, you still have the option to add a rate to the class. Find your class and edit the rate by clicking the *Pen *icon.


![It you already have your class created, you still have the option to add a rate to the...](../../assets/images/instructor-rate-reward-09.png)

You can decide if you want to apply the changes to all terms or only for the upcoming ones.

![You can decide if you want to apply the changes to all terms or only for the upcoming ones](../../assets/images/instructor-rate-reward-10.png)

## Setting the rate on the term


You also have the option of setting the rate at the term level. You use this option in the following two cases:

1. If a term is led (substituted) by a different instructor than the one designated on the class and you want to designate a different rate for that instructor than the one designated on the class. You make this change on the term detail.
 ![If a term is led (substituted) by a different instructor than the one designated on the...](../../assets/images/instructor-rate-reward-11.png)
 ![If a term is led (substituted) by a different instructor than the one designated on the...](../../assets/images/instructor-rate-reward-12.png)
2. If a term has been cancelled and you still want to pay the instructor a remuneration. You make this change on the date detail via the compensation option. You specify the compounding of the reward as a percentage.
 ![If a term has been cancelled and you still want to pay the instructor a remuneration....](../../assets/images/instructor-rate-reward-13.png)


By default, this compensation is equal to 100%, i.e. the instructor receives 100% of the remuneration for the taught term. But when changing from a scheduled to a cancelled date, this value is automatically reset (the reverse automatic value change does not work, i.e. when changing from a cancelled to a scheduled date, the value does not return to 100%).


Note: If you use this functionality and you want to see the summary for cancelled sessions in the instructor’s report, you need to enable it within the instructor’s report. Because the reward report for cancelled appointments is not shown in the basic view.

## Create a instructor´s report


The instructor’s report serves mainly as an overview of the instructor’s work. In it, you can view data about the hours you’ve taken in a given time period. This report is thus the ideal basis for the creation of the monthly instructor’s remuneration. However, in order to use it as a basis for calculating remuneration, you must have defined rates for instructors.

To view the report, click *Instructors*, select the instructor and click the *Instructors report *tab.

![To view the report, click Instructors, select the instructor and click the Instructors...](../../assets/images/instructor-rate-reward-15.png)

Define the time period, check the option to show cancelled appointments if necessary (the report will also show and count rewards for cancelled hours), and then click *Show *or *Download.*

![Define the time period, check the option to show cancelled appointments if necessary...](../../assets/images/instructor-rate-reward-16.png)

On this page you can see the total number of dates and amount to be invoiced. Also the list of all dates, with information about the programme, class, instructor´s rate, duration…


Don´t forget that everything orange in Zooza is clickable and can redirect you to the necessary page faster.


Here you can jump to the programme, class or to the required session.

![Here you can jump to the programme, class or to the required session](../../assets/images/instructor-rate-reward-18.png)

### Billing an instructor for one programme only

There is no filter by programme or by class in the report itself. **Download** is the way
round it, and it takes about a minute.

The Excel you get has **one row per session**, and each row carries the programme name, the
class name and the amount to be paid. So:

1. Set the period and click **Download**.
2. In Excel, turn on the filter (**Data → Filter**).
3. Filter the programme or class column to the one you are billing.
4. Total the payout column with `SUBTOTAL`, which adds only the rows the filter left visible.

Worth knowing before you build a process on it: if instructors are invoicing you per
programme, they have to do that filtering themselves every month. Many will not. A
lower-friction arrangement is to decide the groupings yourself — "these programmes are
package A" — and have them invoice the package, which keeps the definition of what is in it
with you rather than in each instructor's spreadsheet.

> A filter inside the report has been logged as a request. Until it exists, the export is the
> answer.

### Non-billable sessions still appear, and still pay

A session you marked non-billable is free for **clients**. It is not free for you: the
instructor on it is paid their normal rate, and the session appears in the report like any
other, with a column showing that it was non-billable. See
[Billable sessions](../guides/billable-sessions.md).
