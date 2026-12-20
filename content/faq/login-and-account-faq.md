---
title: "Login and Account FAQ"
description: "Passwordless logins with codes or passkeys, changing the email you sign in with, team profiles and roles, and what to check when no code arrives."
slug: "login-and-account-faq"
type: "faq"
product_area: "Settings"
sub_area: ""
audience: ["admin"]
tags: ["login", "account"]
status: "published"
source_legacy_path: ""
source_language: "en"
needs_screenshot_replacement: false
last_converted: "2026-12-20"
related_articles: ["instructor-access-faq","managing-instructors","user-roles","add-zooza-app-to-phone","passkey-login"]
---

# Login and Account FAQ

## How do I delete my Zooza account entirely?

Account deletion must be handled by Zooza support. Contact support@zooza.online and request account deletion. Once processed, all data associated with the account is removed. If you decide to return later, you can create a new account.

<!-- REVIEW: Confirm whether self-service account deletion is planned or if support-only is the permanent approach. -->

## How do I change the email I use to log in?

Go to **Settings → General → Access**, open the profile, replace the email address and save. From then on that person logs in with the new address — they enter it on the login page and request a link or code. There is no password to change.

**You do not have to replace it.** You can add a second access with the other email instead, and keep both working. That is the better option when:

- you want to keep the old address reachable while people get used to the new one,
- the two addresses are really two people who have been sharing one login,
- you are moving from a personal address to a business one and do not want to lose access mid-way.

Give each person their own login wherever you can. Permissions and the activity record are tied to the account, so a shared login makes both meaningless — see [Can multiple team members share one login?](#can-multiple-team-members-share-one-login) below.

## Where do I see my password?

**There isn't one.** Zooza has no passwords at all — not for you, not for your team,
not for parents. Everyone signs in with a one-time code sent to their email, or with a
passkey — your fingerprint, face or device screen lock. A passkey is not a password
either: nothing is typed and nothing leaves your device. See
[Log in with a passkey instead of a code](../guides/passkey-login.md).

To sign in as an owner or an instructor:

1. Go to your regional address — `zooza.app`, `uk.zooza.app` or `asia.zooza.app` (see below).
2. Enter **the email address you were invited into the account with**. Not a personal
   address you prefer — the one that appears in **Settings → General → Access**.
3. Open the code that arrives and you are in.

**To skip the waiting**, set up a passkey once and press **Log in with passkey** after
that. Codes keep working either way.

> **The same email can be both an owner and a parent.** They are separate things: the
> admin app at your regional address, and the client profile on your own website.
> Signing into one does not sign you into the other, and neither has a password.

## Which address do we log in at?

**The login address follows your account's region, not your business name.** There is
no `yourbusiness.zooza.app` — that address does not exist and will not load.

| Your region | Log in at |
|---|---|
| Europe | `zooza.app` |
| United Kingdom | `uk.zooza.app` |
| Middle East and Asia | `asia.zooza.app` |

Everyone on your account uses the same one — you, your office staff and your
instructors alike. If you are not sure which is yours, it is the address you are
already using yourself; send that exact one on.

> **This is the first thing to check when someone "never gets the login email".**
> Requesting a link on the wrong regional address does not fail loudly — it simply
> never arrives, because that region has no account with their email on it. Send
> them the right address before you start looking at spam folders.

## After changing an instructor's email, they cannot log in — what is the process?

When you update an instructor's email address in **Settings → General → Access**, the instructor must log in again using the new email:

1. Go to your regional Zooza app URL (see the table above).
2. Enter the **new** email address.
3. Click the login link that arrives by email.

No separate invitation is needed. The instructor simply requests a new login link with the corrected email. If the link does not arrive, check that the email address is spelled correctly in **Settings → General → Access** and ask the instructor to check their spam folder.

## A new account was created but not verified — how does verification work?

When a new business account is created in Zooza, it goes through a verification step before it becomes fully active. During verification, the Zooza team reviews the account details and approves it. If your account is stuck in an unverified state, contact support@zooza.online — they can check the status and approve it manually.

<!-- REVIEW: Clarify whether verification is automatic (email confirmation) or manual (Zooza team review) for all account types. The support data suggests manual approval is involved at least for network accounts. -->

## A client keeps creating new accounts on zooza.online instead of logging in through our website — what should I do?

This happens when a client goes to `zooza.online` (the main Zooza website) and creates a standalone account instead of using the registration or profile widget embedded on your website.

To prevent this:

- Direct clients to **your website** for registration and profile access, not to zooza.online.
- Embed the Zooza profile widget on your site so clients can log in and manage bookings from there.
- If a client already created a separate account on zooza.online, contact Zooza support to resolve duplicate accounts.

There is no way to block clients from visiting zooza.online directly, so clear communication about where to register is important.

## How do parents log in to their profile?

Zooza uses a **passwordless, token-based login**. Parents do not set or use a password. The process is:

1. The parent opens the profile widget on your website (or goes to your Zooza app URL).
2. They enter their email address.
3. Zooza sends a one-time login code to that email.
4. The parent enters the code to access their profile.

If a parent reports not receiving the code, ask them to check their spam folder. Login codes are sent almost instantly under normal conditions. There is no password to reset — every login uses a fresh email code.

**After their first code login, Zooza offers them a passkey** — fingerprint, face or
screen lock, no code at all next time. It is optional, and codes carry on working for
anyone who skips it. See [Log in with a passkey instead of a code](../guides/passkey-login.md).

## A client requested a login link twice and now the first link doesn't work — why?

Zooza uses single-use login tokens. Each time a client requests a new login link (PIN code), the **previous link is immediately invalidated**. Only the most recent link is valid.

This often happens when a client:
- Clicks "send login link" twice in quick succession
- Waits too long and requests a second link while the first is still in their inbox

**Solution:** Ask the client to use only the **most recent email** they received from Zooza and ignore any earlier login emails. If the second link also expired, they simply request a new one — there is no lockout.

**Tell them to click the link, not type the code.** Each login email carries both a PIN code and a login link. The code is what gets invalidated by the next request; the link stays valid considerably longer. A client who keeps requesting new codes and typing the old one in a loop is unstuck the moment they click the link in whichever email they have open.

## Can multiple team members share one login?

No. Each team member should have their own account with an individual email address. Shared logins create problems with audit trails, permissions, and notifications. To add team members:

1. Go to **Settings → General → Access**.
2. Add each person with their own email address.
3. Assign the appropriate role (owner, admin, instructor, etc.).

Each team member then logs in with their own email using the same passwordless login link process.

## One email address, one account — even across roles

An email address identifies one account in Zooza, and that account carries one role: the
highest one it has been given. The same address cannot be an instructor here and a parent
there.

This is what people run into:

- **"It says the email is already known."** It is — usually because the person is already
  in the system as a parent, or as an instructor somebody created during set-up. You
  cannot add them a second time.
- **"I have two instructors with the same address."** You cannot. Zooza has one account
  behind that address; whatever you were looking at was the same account twice.
- **An instructor who is also a parent** signs in once and sees both: their classes, and
  their own child's bookings.

**To find out what actually exists**, open **Settings → General → Access**. Every account
with access to your company is listed there with its email. If a name is wrong — a
left-over "Žabulienka" from set-up, say — change the name on that account rather than
trying to add another.

If someone genuinely needs to be two separate people in Zooza (a tester account, a shared
reception address), give the second one its own email address.

## A colleague's name changed on their own profile — who did that?

Another admin, almost certainly. **Anyone with admin access to the team can edit the
profile details of everyone else on it**, name included, from **Settings → General →
Access**. No warning is shown, and nothing tells the person their name was changed.

The usual cause is innocent and worth recognising: somebody meaning to bring a new
colleague in **edited an existing profile instead of adding a new one**. The new person
then gets the old person's account — same login, same permissions — and the original
member finds themselves renamed. If a name suddenly looks wrong, check whether a new
starter joined around the same date.

**To fix it:** set the name back in **Settings → General → Access**, then add the new
person properly with their own email address. One person, one account — see above.

**To change your own name**, open your profile at the top right rather than the team
screen.

> **Automatic emails will use whatever the profile says.** Until the name is corrected,
> anything Zooza sends addresses the person by the wrong name. That is the signal most
> people notice first.

## Can I log in as one of my team members to see what they see?

Not directly — there is no "view as this user" switch, by design.

The only way to be in Zooza as somebody else is to use **their** login link: they forward
you the email or message containing it, and you open it before it expires. That is a
deliberate act by the account holder, which is the point.

What you can do without their login:

- **Check what their role can reach** — the menus and permissions for each role are listed
  in [User roles](../guides/user-roles.md#menu-visibility-by-role).
- **Edit their profile details** from **Settings → General → Access**, as above.
- **Create a test account** with the role you want to inspect, and look around in that.
  See [How do I create a test or sandbox Zooza account?](#how-do-i-create-a-test-or-sandbox-zooza-account) below.

Note that a login link is single-use: if they request a new one, the one they sent you
stops working.

## How do I change the app language for admins or instructors?

Two routes, same setting — take whichever you reach first:

- **your name (top right) → My profile**, in the **Application Communication Language** card.
- **The Dashboard**, at the very bottom of the page.

The interface reloads immediately. Each admin and instructor sets their own language independently; it does not affect colleagues, and it does not affect the client-facing widgets or emails.

> **Do not use Settings → General for this.** The setting there has the same name but a different job — it is the language Zooza writes to parents in, across notifications, emails and WhatsApp. See [Change the language in Zooza](../guides/interface-language-settings.md).

Available languages: Slovak, English, Czech, Hungarian, Romanian, and others depending on your account.

For more detail — including how to change the language of client-facing widgets and emails — see [Change the language in Zooza](../guides/interface-language-settings.md).

## How do I switch Zooza to dark mode — or turn it off?

Go to **your name (top right) → My profile** and find the **Appearance** card.

**Theme** offers three choices:

| Choice | What you get |
|---|---|
| **System** | Follows your computer's own light/dark setting — the default |
| **Light** | Always light, whatever your computer is set to |
| **Dark** | Always dark |

If Zooza went dark on its own and you want it back, that is **System** following your
computer. Pick **Light** and it stays light regardless.

Under it, **Colour** sets the accent used across the app: Zooza orange (the default),
Veronese Green, Rosso Corsa, International Klein Blue, Mauve, or Monticello.

![The Appearance card on My profile, with Theme set to System and six colour swatches below](../../assets/images/my-profile-appearance-theme.png)

The choice is **yours alone and follows you between devices** — it is saved to your
user account, not to the company, so changing it does not affect your colleagues or
anything your clients see.

## How do I create a test or sandbox Zooza account?

Zooza does not provide a dedicated sandbox environment, but you can set up a separate test account using the **Try for FREE** flow on the Zooza website.

1. Go to the Zooza sign-up page and register a new free account.
2. Use a name that makes it clear the account is for testing — for example, "Playground", "Test account", or include your name: "ELA playground".
3. Use a different email address from your main account (or a sub-address like `yourname+test@domain.com` if your provider supports it).

The free account gives you access to the full Zooza feature set up to the Free plan limit (up to 10 active clients). This is enough to test programme setup, booking forms, payment flows, email templates, and widget embedding without affecting your live account data.

> Keep the test account separate — do not connect it to live payment providers (Stripe, GoCardless) unless you are specifically testing payment integrations. Use the test/sandbox modes of those providers in your playground account.

## Is there a Zooza mobile app to download?

**Not a Zooza-branded one.** Zooza is a web application; you access it through a browser at **zooza.app**, and there is nothing to download from the App Store or Google Play. This is intentional:

- **No installation required** — parents and instructors can open the app immediately on any device or browser without going through an app store.
- **Always up to date** — web updates deploy instantly. There is no "please update your app" friction.
- **Works everywhere** — any phone, tablet, or desktop with a modern browser.
- **Lower barrier for clients** — asking clients to install a native app creates friction. A link they click in an email just works.

You can add it to your phone's home screen so it behaves like an app:

**iPhone (Safari):**
1. Open zooza.app in Safari.
2. Tap the share icon (square with an arrow pointing up).
3. Tap **Add to Home Screen**.

**Android (Chrome):**
1. Open zooza.app in Chrome.
2. Tap the three-dot menu (top right).
3. Tap **Add to Home screen**.

The icon will appear on your home screen and the app will open in full-screen mode.

### But a company can have its own app built on Zooza

**New in December 2026, and a different thing entirely.** If you commission a native app for
your own clients, you register it under **Developers → Connect → Mobile apps**. Doing so gives
it two things the web app cannot offer:

- **Passkey sign-in** — face, fingerprint or screen lock instead of a login code. For a parent
  who hits the code step every time, this removes it.
- **Push notifications** — you upload your own Apple push key or Firebase file, send a test to
  confirm it works, and staff can then push messages to your app's users.

This is commissioned development, not a setting. Only the account owner can register and manage
mobile apps. If you are weighing it up, the honest question is whether your parents would
install anything at all — for most providers a link in an email still reaches more people.

## I cannot log in, and no code arrives

Almost always this is two different accounts, not a fault.

**The address you use as a client is not automatically an admin address.** A parent profile on your website and the Zooza admin app are separate logins. If your staff address is `you@yourschool.sk` but you are typing the address you once booked with as a parent, Zooza will not send you an admin code — that address simply is not an access account.

Check **Settings → General → Access** for which address is registered as your access, and use that one.

> **Zooza never says whether an address exists.** Type any address and the screen says a code has been sent, whether or not the account is real. That is deliberate — telling an attacker which addresses are registered is a gift — but it does mean "it says it sent a code and nothing came" is also what you see when the address was simply never an account here.


## The code field shows an email address, and then a red error with no text

**The phone filled the field in, not Zooza.** On a phone, the login code box sits where a
browser expects a password, so the keyboard's autofill drops the saved email address into it.
The person then submits an email address where a numeric code should be, and gets a refusal
with no message to explain it.

**What to tell them:** clear the field completely, then type the code from the email by hand.
Not paste over the top of it — clear it first, because some keyboards leave the old value
behind.

It is worth sending them a screenshot of the code box with the right thing in it, because the
screen looks correct to someone who has not noticed what was filled in.

> **The real fix is to stop using codes on that device.** Set up a passkey (fingerprint or face)
> once and the code step disappears for good on that phone. For a parent who hits this every
> time they log in, that is the answer rather than better instructions.

## Several parents say the profile "throws them out" — check your cookie banner first

When it is **one** parent, it is their device: read the next answer. When it is **several, on
the same website**, it is almost always the cookie consent banner on that website, and the
fix is on your side rather than ours.

**What happens.** Staying signed in needs a handful of small cookies kept in the browser. A
consent banner — Usercentrics, Cookiebot, the built-in one in Wix or WordPress — deletes
every cookie it has not been told is necessary, and it does that **on each page load, until
the visitor presses "Accept all"**. So the parent signs in successfully, the next click
reloads the page, their login is wiped, and they land on the home page instead of wherever
they were going.

**What the parent sees.** Not an error. They are simply "thrown out": the excuse form will
not submit, the make-up they chose never confirms, the login seems to have been ignored. It
looks exactly like a Zooza fault, which is why this reaches support as a bug report.

**How to confirm it in two minutes.** On your own site, in a fresh private window:

| What you do with the banner | What should happen |
|---|---|
| Press **Accept all**, then sign in | Login holds |
| Press **Reject**, then sign in | Login is lost on the next click |
| Ignore the banner entirely, then sign in | Login is lost on the next click |

If the first works and the other two do not, it is the banner. Nothing else produces that
pattern.

**The fix.** In your consent tool, mark these cookies as **necessary** / **essential** on your
own domain, so they survive without consent:

- `token` and `token-legacy`
- `active_company` and `active_company-legacy`
- `login`

They are technical cookies that do nothing but hold the session. They carry no tracking and
no advertising, which is what lets you classify them as strictly necessary.

> **Sending parents to `zooza.site` instead does not get round it.** The links inside the
> profile — class detail, absences, choosing a make-up — are generated centrally for every
> place the profile is used, so they point at **your** website. The parent is sent back there
> on the first click and the banner clears the cookies again. The only fix is the cookie
> classification.

## A client signs in, and is immediately told they are not signed in

The code arrives, the code is accepted, and then the profile says *"User is not logged
in."* Meanwhile the **unsubscribe from this session** link in their reminder email works
perfectly.

That combination points at the phone's browser, not at the account. Staying signed in
needs the browser to keep one small piece of data after the login; the link in the
reminder email carries its own token, so it does not need anything kept. When a browser
throws that data away immediately, you get exactly this pair of symptoms.

What to ask the client to try, in order:

1. **Open your website address directly in the browser** — type it in rather than
   following a link from the email — and go to the profile from there.
2. In **Settings → Safari**, turn off **Block All Cookies** if it is on.
3. Stop using a **Private** tab.
4. Try a different browser, Chrome for instance.

If none of that helps, send us the phone model and the iOS version and we will dig
further. Before you do, it is worth checking that your other clients can sign in — if they
can, the problem is on that one device, which is where the fix will have to be too.


## Related

- [Log in with a passkey instead of a code](../guides/passkey-login.md) — fingerprint, face or screen lock, for you and your clients
- [Getting started with Zooza](../setup/getting-started-with-zooza.md) — initial setup and orientation
- [How to clear your cache](../troubleshooting/how-to-clear-your-cache.md) — fix display issues by clearing browser cache
- [App navigation map](../reference/app-navigation-map.md) — overview of the Zooza interface
- [Getting help and support](../guides/getting-help-and-support.md) — how to contact Zooza support
