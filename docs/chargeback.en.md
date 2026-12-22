# Banned Without Refund: How to Get Your Money Back Through Your Card Issuer

[Back to README](../README.en.md) · [中文教程](chargeback.zh-CN.md) · [Public Ban Archive](https://bannedbyanthropic.com) · [BanWave Guide](https://banwave.io)

A claim keeps making the rounds on X (Twitter): *"If everyone banned after paying reports the company to their bank for refusing to provide service, the chargeback rate will cut off its card processing and bring the company down."*

Half of that is real, and half is overblown. The real part sits right in the card-network rulebooks: Claude’s web subscriptions and self-serve API top-ups run through Stripe. Both Visa (VAMP) and Mastercard (ECM) measure merchant dispute rates **by transaction count, not dollar size**—a \$20 dispute counts the same as a \$1,000 dispute, and every formal dispute hits the merchant with a non-refundable dispute fee. As Stripe’s own documentation states below, crossing network thresholds (Visa non-compliant at 5 events & 0.5%, excessive at 1,500 events & 1.5%; Mastercard ECM from 100 disputes & 1.5% with monthly fines scaling from \$1,000 to \$200,000) and failing to bring them down can lead the card networks to **stop processing credit card payments for that merchant altogether**. For a small SaaS living off a single Stripe account, that really can cut off cash flow overnight.

![Stripe Docs: Dispute and fraud card monitoring programs](../assets/preview/stripe-monitoring.jpg)

(From [Stripe Docs: Dispute and fraud card monitoring programs](https://docs.stripe.com/disputes/monitoring-programs) — note the second-to-last paragraph: *"can result in the network refusing to process further payments to you. This can put your ability to accept any credit card payments at risk."*)

The overblown part is scale: Anthropic’s biggest contracts run on enterprise invoicing, AWS Bedrock, and Google Cloud Marketplace—completely outside consumer card denominators—and its monthly consumer renewal count is huge. Individual chargebacks will not bankrupt Anthropic.

**They still work where it counts for you.** When you pay \$20 for Pro or \$200 for Max, get locked out by an automated ban wave hours later, and get stonewalled by a bot citing boilerplate terms, a *Services Not Rendered* dispute with your bank is the one lawful lever that gets your money back—and makes the platform eat a real dispute fee and compliance hit instead of pocketing unused prepayments for free.

## Three Things to Know Before You Start

1. Only dispute **real charges where you paid, got locked out during the paid period, and were refused a refund** (or were double-billed). Never sign up just to file a chargeback—that is friendly fraud, you will lose, and you will burn your own bank standing and Stripe risk profile.
2. Filing a chargeback burns the bridge with Anthropic: your account, email, and card will be permanently blacklisted, and any open appeal ticket freezes immediately. If you still need chat history or hope to recover the account, appeal first and leave your bank out of it; only file a chargeback once you are done with the account and just want your money back.
3. If you subscribed through the Apple App Store or Google Play, Apple or Google is the merchant of record. Request a refund at [reportaproblem.apple.com](https://reportaproblem.apple.com/) or Google Play order history—do not charge back Apple or Google directly, or you risk locking your Apple ID or Google account.

## Four Steps to Recover Your Payment

### 1. Save four screenshots (merge into one PDF)

Bank dispute analysts care about paper trails. Save these four items:

- Your **Stripe receipt or invoice** showing the amount, charge date, invoice number, and billing period (e.g., `Dec 18, 2026 – Jan 18, 2027`).
- Your **bank statement showing the charge has posted/settled** (banks generally cannot dispute a charge while it is still pending).
- The **`Your account has been disabled` lockout screen** on `claude.ai` or `console.anthropic.com` with the date visible, showing access was cut off after payment.
- **Support’s refusal to refund** (or your unanswered refund request after 5–7 business days).

### 2. Send one refund email to official billing first

Visa and Mastercard both require you to contact the merchant before filing a *Services Not Rendered* dispute. Even when a bot rejects you, that rejection email is the exact proof your bank needs:

```text
Subject: Refund Request for Unrendered Paid Service - Invoice #[YOUR_INVOICE_ID]

Hello Billing Team,

On [CHARGE_DATE], I was charged $[AMOUNT] for [Claude Pro / Max / API credits] covering [BILLING_PERIOD].

On [BAN_DATE], my account ([YOUR_EMAIL]) was disabled by an automated review, cutting off access immediately. Because the paid service is no longer being provided for the rest of the billing cycle, please refund $[AMOUNT] to my original payment method within 5 business days.

[Optional for EU/UK residents: Under applicable EU/UK digital consumer protection rules, retaining payment while refusing to supply the contracted service entitles the customer to a refund.]

If you refuse to refund payment for unrendered services, please confirm in writing so I can provide your response to my card issuer.
```

### 3. File a *Services Not Rendered* dispute with your card issuer (do not report it as stolen)

Once support refuses—or ignores you for a week—contact the **bank that issued your card** (not Stripe support; Stripe does not issue buyer refunds directly).

Do **not** mark the charge as "unauthorized / stolen card." When you subscribed, your IP, email, or 3DS check was logged, so an unauthorized-use claim fails as soon as the merchant uploads payment logs. File honestly under **Services Not Rendered**:
- **Visa**: **`Reason Code 13.1` (Merchandise / Services Not Received)**
- **Mastercard**: **`Reason Code 4853` (Cardholder Dispute – Not Provided)**

Open the settled transaction in your bank app (`Dispute transaction` / `Report an issue` → `I didn't receive the service` / `Cancelled service`), attach your 4-screenshot PDF, and paste:

```text
On [CHARGE_DATE], merchant Anthropic charged $[AMOUNT] for a subscription covering [BILLING_PERIOD] (Invoice #[NUMBER]). On [BAN_DATE], shortly after taking payment, the merchant unilaterally disabled my account and cut off all access without delivering the paid service period. I requested a refund from the merchant on [TICKET_DATE] and was refused on [REPLY_DATE] (receipt, lockout screenshot, and reply attached). I am disputing this charge under Services Not Rendered (Visa 13.1 / Mastercard 4853).
```

*(Note: EU bank accounts billed via SEPA Direct Debit can recall a debit directly inside online banking within 8 weeks; the platform account will likewise be permanently closed.)*

### 4. Log the case publicly & notify regulators

![BANNED BY ANTHROPIC public archive](../assets/preview/banned-by-anthropic.jpg)

After filing with your bank, you can log a redacted timeline at [bannedbyanthropic.com](https://bannedbyanthropic.com) (open repo [maxkle1nz/banned-by-anthropic-public](https://github.com/maxkle1nz/banned-by-anthropic-public); see [banwave.io](https://banwave.io) for EU SEPA notes), and report post-payment lockouts to the US FTC ([reportfraud.ftc.gov](https://reportfraud.ftc.gov/)) or European Consumer Centres ([ECC-Net](https://commission.europa.eu/live-work-travel-eu/consumer-rights-and-complaints/resolve-your-consumer-complaint/european-consumer-centres-network-ecc-net_en)).
