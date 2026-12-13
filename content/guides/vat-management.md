---
title: VAT management
description: "Set VAT rates in Zooza at three levels — billing settings, invoice profile, and individual booking — so invoices show the correct tax."
slug: vat-management
type: guides
product_area: Payments
sub_area: ""
audience:
  - admin
tags: ["billing", "booking", "client", "import", "invoice", "location", "payment", "programme", "role", "session"]
status: published
source_legacy_path: legacy/0102_Welcome to Zooza.html
source_language: en
needs_screenshot_replacement: false
last_converted: "2026-12-13"
related_articles: ["invoicing-overview", "invoice-profiles-and-bank-accounts", "e-invoicing-mandates", "payments-and-billing-faq"]
---

# VAT management

For clients who are VAT payers and need to indicate the amount of tax on invoices, Zooza offers the possibility to set it directly within the invoice data. This functionality ensures transparent and automated VAT processing when issuing invoices and recording payments, thus simplifying administration and facilitating compliance with tax obligations. 

You can set the VAT level in 3 places:

1. Billing
2. Invoice profile
3. Booking level

## 1. Billing

First you need to create a VAT level, which will then appear on invoices for your clients. This setting is visible in the Settings - Invoicing section, where you will find a tile called VAT at the bottom of the screen. Here you can define the amount of tax that will be automatically applied when invoicing.

![First you need to create a VAT level, which will then appear on invoices for your...](../../assets/images/vat-management-01.png)

When configuring VAT in the application, you have a choice of two ways to apply it:

1. No VAT on the gross amount - it is assumed that the price entered at the rate already contains VAT, which is then calculated retroactively on the total amount.
2. Adding VAT to the net amount - VAT is automatically added to the amount entered, with the final price containing the base + tax.

Depending on your organisation's requirements and accounting, you can create the level of VAT that will be applied to your invoicing.

![Depending on your organisation's requirements and accounting, you can create the level...](../../assets/images/individual-lessons-climbing-wall-02.png)
Exmple: I own a sports club where I offer different types of training. I am a VAT payer and have to quote 23% VAT on invoices for each training session. I will set this rate as the VAT rate with the no VAT on gross method so that the system will correctly calculate the tax on the total programme price entered. I then apply this level of VAT in the invoice profiles.

### Your VAT Levels list is empty and you cannot type into it

That is normal for some invoice engines. **Where the rates live depends on which engine the
profile uses.**

| Engine | How you get its VAT levels |
|---|---|
| **Fakturoid**, **SmartBill**, **Xero** | Press **Sync**. Zooza reads the rates from your account there. You cannot add them by hand. |
| **Fakturyonline**, **Számlázz**, **ABRA Flexi** | **Create** them here, matching what is set up on their side |
| **Zooza Invoice** | **Add new** and define them yourself |

So an empty list with no editable field means the first row: press **Sync** and the rates
appear — for a Czech Fakturoid account, 21%, 12% and 0%.

**If the sync returns an error**, check that the account at the other end is itself registered
as a VAT payer. Zooza can only read rates that exist there.

### Becoming a VAT payer: the order to do it in

Do these in order, because each step depends on the one before it:

1. **VAT → VAT Levels**: get the rates in, by **Sync** or by hand, per the table above.
2. **Application of VAT**: choose whether your prices already include VAT or VAT is added on
   top. Getting this wrong changes what parents pay, not just what the invoice says.
3. **Invoice profile**: tick **VAT payer**, fill in the VAT number and tax number, and pick
   the **Default VAT**.
4. **Enable automatic invoice generation** and save.
5. **Check the first invoice that comes out**, in Zooza and in your invoicing system, against
   what the client actually paid.

> **Zooza cannot tell you which rate applies to your classes.** Rates and exemptions for
> courses differ by country and by activity. Confirm it with your accountant before you set it
> — nobody at Zooza can.

### Changing VAT does not touch invoices you have already issued

**Only new invoices use the new setting.** Nothing is recalculated and nothing is reissued.

If invoices already went out at the wrong rate, that is a correction to make in your
invoicing system or with your accountant, not something to fix by changing this screen.

### In a franchise network, every branch needs its own

VAT settings sit on the **invoice profile**, and each company in a network has its own. The
head office being registered does nothing for the branches.

So when a network becomes a VAT payer, each branch's profile needs the **VAT payer** switch,
the VAT number, the tax number and a **Default VAT** of its own. A branch left as a non-payer
keeps issuing invoices without VAT, quietly, and only an audit finds it.

> Worth a pass through the list when this changes: a branch missing its business ID or tax
> number is just as easy to overlook, and it stops the invoice being valid for the same reason.

## 2. Invoice profile

If you have enabled automatic invoice generation, it is important to set the VAT in the appropriate invoicing profile. In the case of multiple invoicing profiles that are subject to VAT, you need to set these values for each of them.

1. Open the Invoicing profile.
2. Check the VAT payer option.
3. Select the default VAT value.
4. If you want the VAT value to be displayed on the invoice, tick the Display VAT payment on invoice option.

![If you want the VAT value to be displayed on the invoice, tick the Display VAT payment...](../../assets/images/vat-management-03.png)

## 3. Booking level

If you do not have automatic invoice generation enabled, or if you need to issue an invoice manually for a specific booking, you can also set the VAT at the booking level.

1. Open the booking detail.
2. Go to the Payments section and open the Invoices tile.
3. Select an invoicing profile (other than the default) and then the VAT level.
4. Click on Generate Invoice.

![Click on Generate Invoice](../../assets/images/vat-management-04.png)

## Related

- [Invoicing in Zooza — Overview](../setup/invoicing-overview.md) — invoice engines and what Zooza generates
- [Set up invoice profiles and bank accounts](../setup/invoice-profiles-and-bank-accounts.md) — legal entities, tax IDs, IBANs
- [Government e-invoicing mandates and Zooza](../setup/e-invoicing-mandates.md) — the Slovak 2027 rule and who it applies to
