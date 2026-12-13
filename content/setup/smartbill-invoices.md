---
title: "SmartBill Integration"
description: "SmartBill is a Romanian cloud invoicing platform. When connected, Zooza creates invoices directly in your SmartBill account."
slug: "smartbill-invoices"
type: "setup"
product_area: "Payments"
sub_area: ""
audience: ["admin"]
tags: ["invoicing", "smartbill", "invoice-engine", "romania"]
status: "published"
source_legacy_path: "legacy/0101_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-13"
---

# SmartBill Integration

SmartBill is a Romanian cloud invoicing platform. When connected, Zooza creates invoices directly in your SmartBill account.

**Market:** Romania
**Setup effort:** Email + API token + CIF (Romanian tax ID)

---

## Before you start

You need an active [SmartBill](https://www.smartbill.ro/) account. The **CIF** (Romanian fiscal identification number) you enter in Zooza must match your SmartBill account exactly.

---

## Setup

1. Go to **Settings → Billing & Payments** and open your Invoice Profile.
2. In the **Invoice Engine** section, select **SmartBill**.
3. Enter your credentials:

   | Field | Where to find it |
   |---|---|
   | `Email` | Your SmartBill account email |
   | `API Token` | SmartBill → My Account → Integrations → API |
   | `CIF` | Your Romanian tax identification number |
   | `Invoice Series` | Optional — controls invoice numbering; set in SmartBill |

   ![SmartBill API token location in SmartBill](../../assets/images/smartbill-invoices-02.png)

4. Click **Save**.

   ![SmartBill credentials in Zooza settings](../../assets/images/smartbill-invoices-03.png)

---

## How invoices work

Once connected:

- Every time a payment is recorded in Zooza, an invoice is created in your SmartBill account.
- SmartBill assigns the invoice number and controls numbering via the invoice series.
- PDF is available for download after creation.
- VAT settings are pulled from SmartBill into Zooza.
- Changes made in SmartBill are not synced back to Zooza.

### VAT setup

After connecting, sync VAT rates from SmartBill:

1. Go to **Settings → Billing & Payments** → scroll to **VAT levels**.
2. Click **Synchronize** to pull VAT rates from SmartBill.

   ![VAT sync in billing settings](../../assets/images/smartbill-invoices-06.png)

### Invoice series

Set the invoice number series in SmartBill, then select it in the Invoice Profile in Zooza:

![Invoice series selection in billing profile](../../assets/images/smartbill-invoices-04.png)

![Invoice series detail](../../assets/images/smartbill-invoices-05.png)

To number some invoices in a different SmartBill series — for example summer camps — add an extra **invoice number series** on the profile, pick the SmartBill series and assign the programmes to it. See [Use several invoice number series on one invoice profile](./invoice-number-series.md).

---

## What works and what doesn't

| Feature | Status |
|---|---|
| Invoice creation | ✓ Automatic |
| PDF generation | ✓ Available after creation |
| VAT sync from SmartBill | ✓ Supported |
| Invoice numbering | ✓ Managed by SmartBill via series |
| Payment sync | ✗ Not supported — payments tracked in Zooza only |
| Credit notes | ✗ Not supported — issue in SmartBill directly |
| Editing invoices after creation | ✗ Edit in SmartBill — changes don't sync back |

---

## Known issues

**CIF mismatch** — The CIF entered in Zooza must match your SmartBill account exactly. A mismatch will cause invoice creation to fail.

**Invoice count limit** — The number of invoices you can issue depends on your SmartBill subscription plan.

**e-Factura fails with "Judet client incorrect"** — SmartBill needs the client's **county**
(*judet*) as its own field before it will send an invoice to SPV, and **Zooza does not send
the county separately.** SmartBill accepts some addresses anyway and rejects others, so you
get a mix: a green tick on some invoices and a red X on others, from the same settings.

This is a gap on Zooza's side. Nothing was filled in wrongly by you or by the parent.

**The X is the e-Factura status, not the payment status.** Check before you start chasing
money: an invoice can be marked paid (*INCASATA*) in SmartBill and still carry the X because
only the SPV submission failed.

**To fix an invoice that has already failed**, do it in SmartBill:

1. Open the invoice and click **Corecteaza erori**.
2. Click **Corecteaza** next to *Judet client incorrect*.
3. Choose the county (for example *Bucuresti*) and click **Salveaza**.
4. Send the e-Factura again.

A change so that the registration form collects the county and Zooza passes it on is being
prepared. It touches the form, the stored address and the invoicing, so there is no date yet.
Until it ships, the correction above is the way to handle any invoice that fails.

---

## Related

- [Invoicing overview](./invoicing-overview.md) — how invoice engines work
- [Billing and invoicing](./billing-and-invoicing.md) — Invoice profiles, auto/manual generation, multi-line
- [VAT management](../guides/vat-management.md) — configuring VAT rates
