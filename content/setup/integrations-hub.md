---
title: "Integrations"
description: "The Integrations page is a central hub where you can connect Zooza to external services — payment gateways, invoicing systems, accounting exports,..."
slug: "integrations-hub"
type: "setup"
product_area: "Settings"
sub_area: ""
audience: ["admin"]
tags: ["integrations", "stripe", "gocardless", "global-payments", "fastpay", "direct-debit", "xero", "power-bi", "whatsapp", "invoicing", "accounting", "claude", "mcp", "ai"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-04"
related_articles: ["claude-plugin", "slack-integration", "whatsapp-integration", "api-keys"]
---

# Integrations

The **Integrations** page is a central hub where you can connect Zooza to external services — payment gateways, invoicing systems, accounting exports, marketing tools, and more.

Go to **Team & Settings → Integrations** to see all available integrations and their current status.

---

## Payments

| Integration | Description |
|---|---|
| **Stripe Connect** | Accept online card payments. New connections use a **Standard** account — you manage your Stripe account directly at [dashboard.stripe.com](https://dashboard.stripe.com). If you connected before March 2026, you have an **Express** account; access your dashboard and invoices from within Zooza. [Learn more →](../../payments/billing-and-invoicing) |
| **GoCardless** | Collect Direct Debit mandates from clients. [Set up GoCardless →](../guides/gocardless-direct-debit-mandates.md) |
| **GoCardless Bank Data** | Automatic bank payment matching via GoCardless open banking. Configured per profile. |
| **Global Payments** *(EU/EEA)* | Accept online card payments, with one or more merchant accounts routed per billing profile — so each legal entity settles into its own account. [Set up Global Payments →](../guides/global-payments.md) |
| **GP webpay** *(region-limited)* | Connect your GP webpay merchant accounts and choose which invoice profile bills through each one — the same per-entity routing as Global Payments. The tile reads **Not available in your region** where it is not offered. |
| **FastPay** *(UK)* | Collect UK BACS Direct Debit payments — push monthly collections and reconcile outcomes automatically. Region-restricted to the UK. [Set up FastPay →](../guides/fastpay-direct-debit.md) |

---

## Invoicing

| Integration | Description |
|---|---|
| **Faktury Online** | Default built-in invoice engine — automatic, no setup required. |
| **Zooza Invoice** *(beta)* | Zooza's own internal engine with QR payment codes, invoice templates, and payment status tracking. No setup required. |
| **Fakturoid** | Invoice sync for CZ/SK market (OAuth). [Set up Fakturoid →](./fakturoid-invoices.md) |
| **ABRA Flexi** | Export invoices to ABRA Flexi (CZ/SK). [Set up ABRA Flexi →](./abra-flexi-invoices.md) |
| **Xero** | Sync invoices to Xero automatically (International). [Set up Xero →](./xero-integration.md) |
| **Számlázz.hu** | Invoice export for Hungarian market. [Set up Számlázz.hu →](./szamlazz-invoices.md) |
| **SmartBill** | Invoice export for Romanian market. [Set up SmartBill →](./smartbill-invoices.md) |
| **Oblio** | Invoice export for Romanian market. [Set up Oblio →](./oblio-invoices.md) |

---

## Accounting Exports

| Integration | Description |
|---|---|
| **Spreadsheet Export** | Export payment and booking data to CSV/Excel. |
| **Omega** | Accounting export for Omega (SK). Region-restricted. |
| **Pohoda** | Accounting export for Pohoda (CZ/SK). Region-restricted. |
| **SAP** | SAP accounting export. Region-restricted. |

---

## Communication & Team

| Integration | Description |
|---|---|
| **Slack** | Deliver todo assignments and system alerts to Slack channels. Team members can also create todos directly from Slack. [Set up Slack →](./slack-integration.md) |
| **WhatsApp** | Send messages to clients via WhatsApp Business. [Set up WhatsApp →](./whatsapp-integration.md) |

---

## Forms & Reviews

| Integration | What it does |
|---|---|
| **Google Forms** | Attach your own Google Form to a programme, class, session or booking. Zooza delivers it and mirrors the answers so staff can read them without a Google login. [Set up Google Forms →](../guides/google-forms.md) |
| **Google Reviews** | Collect Google reviews from clients after a session and read them back in Zooza. [Set up Google Reviews →](./collecting-google-reviews.md) |

## Marketing

| Integration | Description |
|---|---|
| **Ecomail** | Sync client lists to Ecomail for email campaigns. |
| **Mailchimp** | Sync client lists to Mailchimp. |

---

## Analytics

| Integration | Description |
|---|---|
| **Power BI** | Connect Zooza data to Power BI dashboards. [Set up Power BI →](power-bi-integration.md) |

---

## Video

| Integration | Description |
|---|---|
| **Vimeo** | Attach Vimeo video content to programmes or sessions. |

---

## Website

| Integration | Description |
|---|---|
| **Zooza Sites** | Embed the Zooza booking widget on your own site. [Learn more →](./zooza-sites.md) |
| **WordPress** | WordPress plugin for embedding Zooza directly into WordPress sites. |

---

## AI

| Integration | Description |
|---|---|
| **Claude** | Manage classes, attendance, and schedules through conversation with Claude AI. [Connect Claude →](./claude-plugin.md) |

---

## REST API & Custom Integrations

Building your own software against your Zooza data starts with an API key, which you create in
**Developers → API keys**. See [Create and manage API keys](./api-keys.md) for what the access
and rate limit choices mean and how to hand a key over safely.

| Resource | Description |
|---|---|
| **[Quickstart](https://docs.zooza.online/quickstart)** | Embed a widget or make your first REST API call in minutes. |
| **[API reference](https://docs.zooza.online/api/)** | Full REST API endpoint reference — programmes, registrations, payments, invoices, and more. |
| **[Widget reference](https://docs.zooza.online/widgets/)** | Embed code, URL parameters, CSS overrides, and widget configuration for developers. |

---

> **Region-restricted integrations** are available only in specific countries. If an integration shows *Not available in your region*, contact support to check eligibility.
