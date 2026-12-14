---
title: "Deploying Zooza app on your website"
description: "Integration into your website is simple. As soon as a new account is created in Zooza, there is nothing to prevent the individual forms from being..."
slug: "deploying-zooza-on-website"
type: "setup"
product_area: "Widgets"
sub_area: ""
audience: ["admin"]
tags: ["booking", "client", "discount", "location", "programme", "role", "widget"]
status: "published"
source_legacy_path: "legacy/0080_Welcome to Zooza.html"
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-14"
related_articles: ["publish-widgets", "customizing-widgets", "contact-form-on-your-website", "api-keys"]
---

# Deploying Zooza app on your website

## You do not need a REST API key for this

The most common wrong turn before starting: asking for an API key and client secret
to "connect Zooza to our website". **You do not need one.** Putting the booking form,
calendar or client profile on your site takes the embed code or the plugin — nothing
more.

| What you are doing | What you need |
|---|---|
| Putting Zooza widgets on your website | The widget key from **Team & Settings → Publish → Widget**. That is all. |
| Building your own integration against Zooza data | A REST API key — a different thing, which you create yourself. See [Create and manage API keys](./api-keys.md). |

**About the REST API:** you create keys yourself in **Developers → API keys**, and they are part of the paid service, so the account needs an active subscription. Only an owner can create one. The API acts on behalf of a user account, and every write (an attendance record, say) is logged under that account's email. Create a dedicated "technical" owner such as `api@yourdomain` and use it for API calls, so that later you can tell what your integration did from what your team did. The documented endpoints are the commonly used ones; there are more, so ask if the business case you are solving is not covered. Full instructions: [Create and manage API keys](./api-keys.md).

If a web developer asks you for "the API key", they almost always mean the widget key
above — send them to **Publish → Widget** and to the embed code on that screen.

---

## Start at Publish

**Team & Settings → Publish** walks you through it in four steps, and tells you which of the methods
below is yours:

1. **Your website address** — the site you are putting Zooza on.
2. **How is your website built?** — **WordPress** (install our plugin and choose which page shows
   which widget), **Wix** (add the Zooza app and connect it with your key) or **Any website** (copy a
   short code and paste it in). All widgets go on the site the same way whichever you pick.
3. **Add Zooza to your website.**
4. **Check that it works.**

![The Publish screen with its four steps and the choice between WordPress, Wix and any website](../../assets/images/publish-wizard.png)

Step 2 is three cards, and picking one only changes the instructions you are given — the widgets
themselves are identical.

![Step 2 of the Publish wizard, How is your website built, offering WordPress, Wix and Any website](../../assets/images/deploying-zooza-on-website-13.png)

### What step 3 actually gives you

**Step 3 lists every widget separately, each with its own page URL and its own snippet.** They are
not one block of code you paste once. Expand a widget to get its HTML and a **Copy** button, and
**Customize embed code** to limit it to certain programmes or venues before you copy.

![Step 3 of the Publish wizard with the embed method choice and the booking form's URL, HTML snippet and Customize embed code button](../../assets/images/deploying-zooza-on-website-14.png)

Above the list, **Embed method** decides how the code loads:

| Option | What it does |
|---|---|
| **Body only** | One snippet, pasted where the widget should appear. Simplest. |
| **Head + body** | A second line goes in the page `<head>`, so the widget loads faster |

The instructions alongside hold for any site builder: open the page in your editor, add an HTML or
embed block where the widget should appear, paste the code, publish the page.

> **Each widget needs its own page.** The URL shown next to a widget is where Zooza expects it to
> live. You may embed the booking form as many times as you like, as long as at least one copy is on
> the URL shown — change that address in the widget's settings, not by moving the embed.

If you have more than one site, the **Publishing** selector at the top switches between them. The
links at the bottom — **Configure widgets**, **Developers** and **Widget documentation** — are where
you go once it is live.

**Configure widgets** is the screen to come back to, since it is where each widget's look and
behaviour is changed after it is embedded.

![The Configure widgets screen listing Booking form, Calendar / Class, Profile, View videos, Sales form, Map and Contact form, each with an Edit button](../../assets/images/deploying-zooza-on-website-15.png)

### Step 4 is a real check, not a reminder to look yourself

**Zooza opens each widget's page and reads it.** Step 4 reports *All good*, or *N to fix* with
one line per problem, graded **Not working**, **Check this** or **Tip**. The same check sits on
each widget's own settings page under **Configure widgets**, with the time of the last run and a
**Check again** button — which is the quicker place to use it while you are fixing one page.

![A widget's settings page with its URL field and the check above the settings, reporting that every widget page loads and has the right code on it, with the time of the last check and a Check again button](../../assets/images/deploying-zooza-on-website-16.png)

What it can tell you:

| It says | What is wrong |
|---|---|
| The page doesn't load | The address 404s, times out, cannot be resolved, or redirects in a loop |
| We couldn't find the widget's code on this page | The snippet was never pasted, or was pasted on a different page |
| The code on this page belongs to a different widget installation | The snippet was copied from another site — copy it from your own Publish screen |
| The widget or its loader script is on this page more than once | A duplicate paste. Remove the extra copy |
| Some widgets point to a different website | Your widget addresses disagree with each other |
| The website address should be your site's main address | Step 1 has a page path in it, not just the domain |
| Your website uses http instead of https | Browsers will mark those pages as not secure |

> **Wix and the npm package are a known blind spot.** On those, the code is inserted by
> JavaScript after the page loads, so the check cannot see it and says so. That is not a fault
> on your page — open it yourself and confirm the widget appears. The same applies if your
> website blocks automated requests.

**It can fix the commonest problem for you.** When widget addresses have drifted apart, Zooza
offers to move every one of them to your website address, shows a before-and-after list under
**Show the changes**, and only then applies it. If the address it proposes is the wrong one,
correct step 1 first and run the check again.

Each widget's settings also live behind **Configure widgets** — what the booking form shows
before a client commits, what the calendar renders, and so on. See
[Booking form settings](../guides/booking-form-settings.md).


No website yet? You do not need one to start: Zooza's ready-made booking and profile links work on
their own, in an email, on social media or in an Instagram bio. See
[Publish (Widgets)](../reference/publish-widgets.md) for what each widget does.

---

Integration into your website is simple. As soon as a new account is created in Zooza, there is nothing to prevent the individual forms from being deployed to your website. What's great about Zooza's forms is that your client will never leave your site. Zooza will become part of yours and will look like it was created for your website.

At the same time, know that you can also edit each form graphically through what are called CSS styles (your programmer will know), so you'll be able to further customize the forms to your graphical liking. To deploy the forms on your site you need to have the Zooza plugin downloaded.
There are 4 ways to deploy widgets on your page:

1. Zooza plugin installation
2. Deploying widgets via HTML
3. Integrating widgets on multiple web pages through one Zooza account
4. Installing the Zooza npm package — for websites built as JavaScript apps (React, Vue, and others)

## Zooza plugin installation

If you have a website built on the WordPress platform, you can take advantage of a basic integration through our WordPress plugin that will cover most basic needs for a variety of companies. Below you will find a detailed guide on how to proceed with its integration.

- In the *Plugin *section, click *Add New*
- Search for the keyword Zooza and then click the *Activate *button next to the plugin you searched for

![Search for the keyword Zooza and then click the Activate button next to the plugin you...](../../assets/images/deploying-zooza-on-website-01.png)
- In the Settings tab, click on *Zooza*
- Fill in the required fields and follow the written procedure

![Fill in the required fields and follow the written procedure](../../assets/images/deploying-zooza-on-website-02.png)
- API and Secret Key can be found in the *Publish *section

![API and Secret Key can be found in the Publish section](../../assets/images/deploying-zooza-on-website-03.png)
- In the booking forms, select the subpages you have created for this purpose. You will then need to enter these URLs into Zooza for each widget in order for them to work properly.

![In the booking forms, select the subpages you have created for this purpose. You will...](../../assets/images/deploying-zooza-on-website-04.png)

![In the booking forms, select the subpages you have created for this purpose. You will...](../../assets/images/discount-code-07.png)

Warning! For each widget, you need to enter the URL where the widget will be deployed. If you do not enter the correct address, the widget will not function properly. Also, if you decide to change the location of the widget after a certain period of time, or if your domain changes, you must change the URL in the widget settings. 

## Deploying widgets via HTML


If your site is not built on the WordPress platform or you need to place widgets in specific locations within the site, you can use the option to insert HTML code directly into the desired location. This method allows you more flexibility to integrate and customize the widgets according to your needs.

1. In the *Publish *section, select the *Embed *integration type*
 ![In the Publish section, select the Embed integration type](../../assets/images/deploying-zooza-on-website-06.png)
 *
2. This will open a menu of widgets that you can integrate. Click on one of them to open the HTML script
 ![This will open a menu of widgets that you can integrate. Click on one of them to open...](../../assets/images/deploying-zooza-on-website-07.png)

![This will open a menu of widgets that you can integrate. Click on one of them to open...](../../assets/images/customizing-widgets-01.png)

If you have a page built around a specific programme offering, Zooza allows you to integrate widgets based on exactly what programmes you want to display on each page. Simply click *Edit Embed Code* below the code itself to open a menu with a selection of programmes and sites.

![If you have a page built around a specific programme offering, Zooza allows you to...](../../assets/images/blocks-creation-07.png)


If you collect a lot of additional data in the booking form or use products, you can enable the Multi-Step Booking option. This feature breaks the booking process into multiple steps, improving clarity and user experience.


![If you collect a lot of additional data in the booking form or use products, you can...](../../assets/images/deploying-zooza-on-website-10.png)

![If you collect a lot of additional data in the booking form or use products, you can...](../../assets/images/blocks-creation-14.png)


Once you have Zooza successfully integrated on your site, you can customize the individual widgets to suit your needs. Find out what customization options are available and how to set them up in this [guide.](../guides/customizing-widgets.md)

> **The contact form is embedded the same way**, from the **Contact form** tab of the embed code, but it has no WordPress shortcode: on WordPress, paste its code into a Custom HTML block. It also loads only on the domains allowed on the widget. See [Put the contact form on your website](contact-form-on-your-website.md).

## Integrating widgets on multiple websites through one Zooza account


It may happen that you have programmes split across multiple pages, either due to location or programme type,... In this case, Zooza offers you the possibility to have one account for programme administration, but multiple integrations to all websites. Just create a new widget in the Publish section by clicking *Add*.

![It may happen that you have programmes split across multiple pages, either due to...](../../assets/images/deploying-zooza-on-website-12.png)

## Deploying widgets in a JavaScript app (React, Vue, and others)

If your website is built as a JavaScript application — for example with **React, Next.js, Vue, Nuxt, Svelte**, or **Angular** — your developer does not have to paste the raw embed script. Zooza publishes official npm packages that install each widget as a native component.

This is a developer task. Forward the steps below to whoever builds or maintains your website.

### For your developer

Install the package that matches the site's framework, then render the widget as a component:

```bash
npm install @zooza/widgets-react
```

```tsx
import { initZooza, ZoozaWidget } from '@zooza/widgets-react';

initZooza({ apiKey: 'YOUR_API_KEY' });

export default function Page() {
  return <ZoozaWidget type="registration" />;
}
```

Packages are available for every common framework:

| Framework | Package |
|---|---|
| React / Next.js | `@zooza/widgets-react` |
| Vue / Nuxt | `@zooza/widgets-vue` |
| Svelte / SvelteKit | `@zooza/widgets-svelte` |
| Plain HTML, Angular, others (Web Components) | `@zooza/widgets-wc` |
| Framework-free (vanilla JS) | `@zooza/widgets-core` |

`YOUR_API_KEY` is the widget ID found in **Publish → Widget** — the same key used in the embed code above. The `type` prop selects the widget: `registration`, `calendar`, `profile`, `video`, `checkout`, or `map`.

Full developer guide — regions (Europe / UK / UAE), every widget type, and all configuration options: **[docs.zooza.online/widgets/framework-modules](https://docs.zooza.online/widgets/framework-modules)**.

---

> **Developer documentation:** For advanced embed options, URL parameters, CSS customization, and the full widget reference, see [docs.zooza.online/widgets](https://docs.zooza.online/widgets/). For embedding via the REST API, see [docs.zooza.online/quickstart](https://docs.zooza.online/quickstart).
