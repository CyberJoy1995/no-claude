# Banned Without Refund: Card Chargeback Verification & Step-by-Step Guide

[Back to README](../README.en.md) · [中文教程](chargeback.zh-CN.md) · [Public Ban Archive](https://bannedbyanthropic.com) · [BanWave Guide](https://banwave.io)

A claim circulating on X (Twitter) and developer forums argues that if paying users whose accounts were abruptly banned report the merchant to their banks for refusing to provide paid services, the resulting chargeback rate can get a company’s payment processing shut down.

Below is a factual verification against official Stripe and card-network rules, followed by a lawful, step-by-step recovery playbook for **genuinely affected paying customers**.

---

## 1. Fact Check: How Card-Network Dispute Thresholds Actually Work

![Stripe Docs: Dispute and fraud card monitoring programs](../assets/preview/stripe-monitoring.jpg)

Source: [Stripe Documentation · Dispute and fraud card monitoring programs](https://docs.stripe.com/disputes/monitoring-programs) (verified December 22, 2026)

### What is true
Anthropic’s self-serve subscriptions (Pro, Max, Team) and prepaid API credits run through **Stripe** onto card networks. Per Stripe’s published rules above:

- **Count-based ratios, plus per-dispute fees**: Card networks calculate monitoring ratios by **transaction count**, not dollar size—a \$20 dispute weighs the same as a \$1,000 dispute. Once a formal dispute moves funds out of the merchant account, it counts regardless of win/loss, alongside non-refundable dispute fees.
- **Visa VAMP (Visa Acquirer Monitoring Program)**: Combines monthly disputes (`TC15`) and early fraud warnings (`TC40`) divided by total settled card payments. Non-compliant starts at **5 events and a 0.5% ratio**; Excessive in the US, EU, UK, Canada, and APAC kicks in at **1,500 events and a 1.5% ratio**.
- **Mastercard ECP / ECM (Excessive Chargeback Program)**: Hitting **100–299 monthly disputes and a 1.5%–2.99% ratio** places a merchant in ECM, with monthly fines scaling from **\$1,000** (months 2–3) up to **\$100,000/month** (**\$200,000/month** under HECM at 300+ disputes and 3%+), requiring 3 consecutive compliant months to exit.
- **Card networks can revoke card acceptance**: As Stripe explicitly warns: *"Failure to comply with the requirements of a program within the specified time period can result in the network refusing to process further payments to you. This can put your ability to accept any credit card payments at risk."* For a small or mid-sized SaaS relying on one Stripe account, crossing that line can indeed cut off cash flow.

### What is exaggerated
Consumer chargebacks alone will **not** bankrupt or shut down Anthropic as a company: its largest revenue streams flow through enterprise invoicing, AWS Bedrock, and Google Cloud Vertex AI (outside consumer card ratios), and high-volume merchants have large transaction denominators and pre-dispute auto-refund tools (such as Visa RDR).

**Where it genuinely matters**: For a paying user charged \$20–\$200 (or prepaid API credits) whose account is disabled days or minutes later with no refund, a *Services Not Rendered* chargeback is the **most effective lawful way to get your money back**—while imposing real per-case dispute costs and compliance pressure against no-refund ban waves.

---

## 2. Eligibility & Legal Boundaries

1. **Legitimate affected customers only**: File a dispute **only** if you genuinely paid for a service period or balance, had access unilaterally revoked, and were refused a refund for unrendered service (or suffered duplicate/erroneous billing). **Never subscribe deliberately to trigger a chargeback or fabricate evidence**—friendly fraud violates banking laws, harms your own credit/Stripe risk profile, and will lose the dispute.
2. **Account recovery vs. refund—pick one**: Filing a bank chargeback almost guarantees permanent blacklisting of your Anthropic account, email, and card, and freezes internal support tickets. If you still want your account and chat history reinstated, **appeal first and do not file a chargeback**. Proceed below only once you are ready to walk away and recover your funds.
3. **App Store / Google Play exception**: Mobile in-app subscriptions are billed by Apple or Google. Request a refund directly at [reportaproblem.apple.com](https://reportaproblem.apple.com/) or Google Play order history—charging back Apple or Google directly can lock your Apple ID or Google account.

---

## 3. Four-Step Chargeback Playbook

### Step 1: Gather 4 pieces of evidence (combine into one PDF)
1. **Stripe Invoice / Receipt**: Showing the charge amount, date, invoice number, and paid billing period (e.g., `Dec 18, 2026 – Jan 18, 2027`).
2. **Posted Bank Statement Entry**: Showing the charge has settled/posted on your card.
3. **Timestamped Account Lockout Screenshot**: Showing `Your account has been disabled` on `claude.ai` or `console.anthropic.com`, proving access was cut off during your paid billing cycle.
4. **Merchant Refund Refusal (or Non-Response)**: Screenshot of support refusing to refund unused time (or your sent ticket left unanswered after 5–7 business days).

### Step 2: Send one formal human refund demand first
Card networks require cardholders to attempt merchant resolution before filing a *Services Not Rendered* dispute. Even if a bot rejects it, that rejection becomes your strongest evidence:

```text
Subject: Refund Request for Unrendered Paid Service - Invoice #[YOUR_INVOICE_ID]

Hello Billing Team,

On [CHARGE_DATE], I was charged $[AMOUNT] for [Claude Pro / Max / API credits] covering [BILLING_PERIOD].

On [BAN_DATE], my account ([YOUR_EMAIL]) was abruptly disabled by an automated review, cutting off access to the paid service immediately. Because the service I paid for is no longer being provided, I request a refund (or prorated refund) of $[AMOUNT] to my original payment method within 5 business days.

[Optional for EU/UK users: Under applicable EU/UK consumer protection rules for digital services, retaining payment while refusing to supply the contracted service entitles the consumer to a refund.]

If you decline to refund payment for unrendered services, please confirm in writing so I can provide this record to my card issuer.
```

### Step 3: File a *Services Not Rendered* dispute with your card issuer
Contact your **issuing bank** (not Stripe customer support—Stripe cannot manually override a merchant’s refund decision without a bank dispute):

- **Select the exact dispute category & reason code (do NOT report it as a stolen card!)**:
  - Category: **Services Not Rendered / Cancelled Recurring Service**
  - **Visa**: **`Reason Code 13.1` (Merchandise / Services Not Received)**
  - **Mastercard**: **`Reason Code 4853` (Cardholder Dispute – Not Provided)**
  - *Why this matters*: Claiming "unauthorized / stolen card" fails easily when the merchant submits your login IP and 3DS logs. Filing under **`13.1 / 4853`** matches the exact facts: you authorized payment for a month/year of service, and the merchant cut off delivery while keeping the money.
- **Statement for your bank’s dispute form**:

```text
On [CHARGE_DATE], merchant Anthropic charged $[AMOUNT] for a paid subscription covering [BILLING_PERIOD] (Invoice #[NUMBER]). On [BAN_DATE], shortly after taking payment, the merchant unilaterally disabled my account and terminated all access without delivering the paid service period. I contacted the merchant on [TICKET_DATE] requesting a refund for the unrendered service, and the merchant refused on [REPLY_DATE] (receipt, lockout screenshot, and correspondence attached). I am filing a dispute under Services Not Rendered (Visa Reason Code 13.1 / Mastercard 4853) to recover payment for unprovided services.
```

### Step 4: Log your case publicly & notify consumer regulators

![BANNED BY ANTHROPIC public archive](../assets/preview/banned-by-anthropic.jpg)

Source: [bannedbyanthropic.com](https://bannedbyanthropic.com) · Open repository [maxkle1nz/banned-by-anthropic-public](https://github.com/maxkle1nz/banned-by-anthropic-public)

- **Public ledger**: Record your redacted incident at [bannedbyanthropic.com](https://bannedbyanthropic.com) (`RECORD MY CASE`), and consult [banwave.io](https://banwave.io) for EU SEPA recall notes.
- **US FTC**: File a consumer report on post-payment lockouts at [reportfraud.ftc.gov](https://reportfraud.ftc.gov/).
- **EU / UK & national watchdogs**: EU residents can report digital-service non-performance via [ECC-Net](https://commission.europa.eu/live-work-travel-eu/consumer-rights-and-complaints/resolve-your-consumer-complaint/european-consumer-centres-network-ecc-net_en) or national consumer authorities.

---

*Disclaimer: This document summarizes published card-network dispute rules and consumer remedies for informational purposes only and is not legal or financial advice. Only file disputes for genuine transactions where paid services were withheld.*
