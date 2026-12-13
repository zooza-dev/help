---
title: "Discount code"
description: "A discount code is one of the types of client discounts you will find within the app."
slug: "discount-code"
type: "guides"
product_area: "Payments"
sub_area: ""
audience: ["admin"]
tags: ["billing", "booking", "client", "discount", "location", "make-up", "onboarding", "payment", "programme", "session", "widget"]
status: "published"
source_legacy_path: "legacy/0090_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-13"
related_articles: ["discount-types","loyalty-sibling-discount","payment-correction-vs-refund","trash-and-restore"]
---

# Discount code

A discount code is one of the types of client discounts you will find within the app. Typical use is within campaigns or collaborations, where you generate a code with a certain name and setting and those clients who know it can use it.

>**Note:** The discount can only be applied to programmes by entering the code in the booking form. In order for clients to be able to enter the code, you must enable the *Discount* field in the main settings under *Booking Forms – Booking Form*.

![The discount can only be applied to programmes by entering the code in the booking...](../../assets/images/discount-code-02.png)

## Creating a discount code

- In the *Payments* category, click on the *Discounts* section
- In the *Discount Code* section, click on the *Create* button

![In the Discount Code section, click on the Create button](../../assets/images/discount-code-03.png)
- Enter:
	- name under which you will register it in the application
	- code that you will provide to your clients, which they will enter into the booking form
	- the number of uses of the code if you want to limit the number of uses. In case you do not want to limit the code to the number of uses, leave the setting to 0.
	- discount amount
		- absolute
		- percentage - in this case you have the option to set a limit, which is applied as the maximum value of the discount granted 
	- code validity

![Creating a discount code](../../assets/images/discount-code-04.png)

Set the conditions where the code can be applied by clicking the *Change* button

![Set the conditions where the code can be applied by clicking the Change button](../../assets/images/discount-code-05.png)

You can apply the code in:
- Programmes
- Billing periods
- Locations
- Products

![Creating a discount code](../../assets/images/discount-code-06.png)

>**Attention!** Remember to save your choice before proceeding to the next step.

 To finish creating the code, press *Start* to confirm your settings.

![To finish creating the code, press Start to confirm your settings](../../assets/images/discount-code-08.png)

In the next step, Zooza will allow you to look at the created code as a whole, where you will see basic information as well as a graph of usage or number of uses. In this section you have the option to change the code if you decide to use different settings.

![In the next step, Zooza will allow you to look at the created code as a whole, where...](../../assets/images/discount-code-09.png)

## Client use of discount code

### At initial booking

The client enters the discount code in the booking form on your website before completing the registration. They can immediately see the discounted total before confirming.

> **Note:** The discount code cannot be used in the product form. Codes are valid for programme bookings only.

### On an existing registration (payment screen)

Clients can also apply a discount code when paying an outstanding balance through their **Client Profile**, without needing to re-book.

When a client opens the payment screen for an existing registration:

1. A coupon code field appears on the payment-options screen.
2. The client enters their code and clicks **Validate** — the updated total is shown.
3. The client clicks **Apply** to confirm — the amount due updates immediately.
4. They then proceed to select a payment method.

This is useful for post-registration promotions or when a client forgot to use their code at the time of booking. Applies to course registrations only.

![The discount code cannot be used in the product form, the discount is only valid for...](../../assets/images/discount-code-11.png)

## Where can I see the discount code in Zooza?

1. Booking level
2. In a specific client booking in *Payments* section
 ![In a specific client booking in Payments section](../../assets/images/discount-code-12.png)
3. In *Credits and make-up sessions* section – when you click on the *More* button, you will see the name of the code applied at booking.
 ![In Credits and make-up sessions section – when you click on the More button, you will...](../../assets/images/discount-code-13.png)

Client level

1. At the bottom of the client overview, you have the option to see all the credits associated with the client. One of the entries is also a discount code that will appear after a client registered for a programme.
 ![At the bottom of the client overview, you have the option to see all the credits...](../../assets/images/discount-code-14.png)

Discount level

1. In the *Payments* category of the *Discounts* section, you have a view of the code redemption in its summary – when and where it was redeemed, how many codes were redeemed, and at what value.
2. In order to see the discount code overview click on the name of the discount code:
 ![In order to see the discount code overview click on the name of the discount code](../../assets/images/discount-code-15.png)
3. You will then see a detailed code report – setup detail, insight graph and list where the code was used.
 ![You will then see a detailed code report – setup detail, insight graph and list where...](../../assets/images/discount-code-16.png)

### The code says it was used, but the list is empty

A real and specific cause: **the booking it was used on has been deleted.**

The code's own counter remembers that it was redeemed. The list underneath shows the
redemptions — and until December 2026 it left out any redemption whose booking or order had
since been deleted. So a code could read "used once" above an empty table, with no way to see
where the discount had gone or whether it had been applied twice.

**That is fixed.** Uses on deleted records are now listed like the rest, marked **Booking
deleted** or **Order deleted**. The names are shown but are not links, because there is
nothing left to open.

> **The list and the "Used" figure above it can disagree, and that is intended.** The
> insights count only live bookings. Deleting a booking is a deliberate act of removing it
> from your reporting, so the discount goes with it — while the usage list still shows you
> what happened, which is what you need when a parent says they used a code and you cannot
> find it.

If you need the booking itself back rather than just the record, check
[Trash and restore](trash-and-restore.md) — restoring the booking brings its discount back
into the reports too.
