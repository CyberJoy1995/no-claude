# 被封号还不退钱：怎么找发卡行把钱追回来

[返回首页](../README.md) · [English](chargeback.en.md) · [封号公开档案](https://bannedbyanthropic.com) · [封号潮退款指南](https://banwave.io)

X（Twitter）上一直有人讨论一招：「平台收了钱却封号拒绝提供服务，只要大家都找银行发起拒付（Chargeback），就能断掉它的收款通道、拖垮这家公司。」

这话半真半假。真的一半在卡组织规则里写得很清楚：Claude 的网页订阅和自助充值走的是 Stripe。Visa（VAMP 计划）和万事达（ECM 计划）考核商户拒付率**只算笔数比例，不算金额**，20 美元和 1,000 美元在系统里权重一样，每出一笔争议商户还要额外赔一笔不可退的争议手续费。按下面 Stripe 官方文档的原话，商户拒付率超标（Visa 满 5 笔且达 0.5% 进非合规线、满 1,500 笔且达 1.5% 进超标线；万事达满 100 笔且达 1.5% 起按月罚 1,000 到 20 万美元）且限期降不下来，卡组织确实可以直接停掉它刷信用卡的资格。靠单个 Stripe 账户吃饭的中小 SaaS，真会被这一招直接断掉现金流。

![Stripe 官方文档：卡组织争议与欺诈监控计划](../assets/preview/stripe-monitoring.jpg)

（截自 [Stripe 官方文档：Dispute and fraud card monitoring programs](https://docs.stripe.com/disputes/monitoring-programs)，重点看倒数第二段：*“can result in the network refusing to process further payments to you. This can put your ability to accept any credit card payments at risk.”*）

夸大的一半是体量：Anthropic 大头的企业收入走的是对公账单、AWS Bedrock 和 Google Cloud 云市场结算，根本不进消费端信用卡的分母；加上个人端每月续费笔数巨大，光靠散户拒付不可能把整家公司搞垮。

**但这招对普通用户依然最管用。** 刚扣完 20 美元 Pro 或 200 美元 Max 就被自动风控秒封、找客服只收到一句「违反条款不予退费」时，找发卡行提争议是唯一能把钱硬拿回来的合法路子；而且每成功一笔，平台都要实打实吃进争议手续费和通道风控计数，不能白吞你的钱。

## 动手前先看清三件事

1. 只针对**真付了钱、真被封号断服、客服还不退余额**（或者被重复扣款）的账单。千万别为了凑热闹故意开会员再去拒付——那属于恶意拒付（Friendly Fraud），银行一查就输，还会搞坏你自己的银行征信和 Stripe 支付记录。
2. 一旦找银行发起拒付，那个 Claude 账号、邮箱和这张卡基本会被永久拉黑，官方内部的申诉工单也会立刻冻结。如果号里还有重要项目想救回来，先老老实实申诉，别碰拒付；确定不要号、只要钱了，再往下走。
3. 如果你是在苹果 App Store 或 Google Play 内购订的，收款方是苹果和谷歌，直接去 [reportaproblem.apple.com](https://reportaproblem.apple.com/) 或 Google Play 订单记录里点退款就行，千万别对苹果/谷歌账单提银行拒付，免得把自己的 Apple ID 或谷歌号搞封了。

## 追款四步

![发卡行追款四步](../assets/preview/chargeback-flow-zh.svg)

### 1. 存好四张截图

银行处理争议只认凭证，先把这四样截好拼成一个 PDF：

- 邮箱里收到的 **Stripe 收据或发票（Receipt / Invoice）**，能看清金额、扣款日期、发票号和服务起止周期（比如 `Dec 18, 2026 – Jan 18, 2027`）。
- 银行 App 里这笔钱**已经入账（Posted / Settled）**的账单记录（还在待入账 Pending 的要等入账后才能提争议）。
- 登录 `claude.ai` 或 API 后台弹出的 **`Your account has been disabled` 封号截图**，最好把电脑屏幕上的日期时间一起截进去，证明钱刚扣完服务就被掐断了。
- 你找官方客服要退款、对方**拒绝退费（或超过 5–7 个工作日根本不理你）**的邮件或工单截图。

### 2. 先给官方发一封退款邮件（拿拒退证据）

Visa 和万事达的规则都要求持卡人**先找过商户沟通**。哪怕明知它的机器人客服会用模板打发你，也先发下面这封邮件——它回绝你的那封信，就是交到银行手里最硬的证据：

```text
Subject: Refund Request for Unrendered Paid Service - Invoice #[填发票号]

Hello Billing Team,

On [扣款日期, 如 Dec 18, 2026], I was charged $[金额] for [Claude Pro / Max / API credits] covering [服务周期].

On [被封日期], my account ([你的注册邮箱]) was disabled by an automated review, cutting off access immediately. Since the paid service is no longer being provided for the rest of the billing cycle, please refund $[金额] to my original payment method within 5 business days.

[如果在欧盟或英国可加这句：Under applicable EU/UK digital consumer laws, retaining payment while refusing to supply the paid service entitles the customer to a refund.]

If you refuse to refund payment for unrendered services, please confirm in writing so I can forward your response to my card issuer.
```

### 3. 找发卡行提「未提供服务」争议（别选成盗刷）

收到拒退回复、或者发信满一周石沉大海后，直接找你付款那张卡的**发卡行**（找银行，别找 Stripe 客服，Stripe 不直接受理买家退钱）。

最容易踩的一个坑：**理由千万别选「卡被盗刷 / 非本人消费」**。绑卡付款时留了你的 IP、邮箱甚至 3DS 验证码，报盗刷商户一交日志你就输了。要实话实说选 **「商户单方中断服务且拒不退款（Services Not Rendered）」**：
- **Visa 卡**报理由码：**`13.1`（Merchandise / Services Not Received）**
- **Mastercard 万事达卡**报理由码：**`4853`（Cardholder Dispute – Not Provided）**

不同卡的提交地方：
- **国内银行信用卡（招行、工行、中行、建行、浦发等）**：打卡背面客服电话转人工，直接说「我要对一笔已入账的境外消费提**国际卡组织商业争议**，不是盗刷，是商户收了整月订阅费后单方面封号断掉服务，而且拒绝退款」，客服会发邮件让你上传上面那份 PDF。
- **海外卡（Chase、Amex、Capital One、Citi、Wise、Revolut 等）**：在网银或 App 点开这笔交易 → `Dispute transaction` / `Report an issue` → 选 `I didn't receive the service` 或 `Cancelled / terminated service`，上传 PDF。
- **欧洲 SEPA 银行扣款**：欧盟账户在 SEPA Direct Debit 下 8 周内可以直接在网银点撤回扣款（同样会导致平台账号永久拉黑）。

填银行争议表时直接复制下面这段话就行：

```text
【给国内银行填表用】
本人于 [扣款日期] 向商户 Anthropic (CLAUDE.AI) 支付 [金额] 美元购买周期为 [起止日期] 的订阅服务（已入账）。商户收款后于 [封号日期] 单方面封禁本人账号并切断服务，未履行已收费周期的服务。本人于 [发信日期] 联系商户要求退还未提供服务期间的费用，商户于 [回复日期] 拒绝退款（收据、断服截图与往来记录见附件）。现按国际卡组织「未提供已付费服务（Visa 13.1 / Mastercard 4853）」申请交易争议追回款项。

[For overseas card issuers]
On [CHARGE_DATE], merchant Anthropic charged $[AMOUNT] for a subscription covering [BILLING_PERIOD] (Invoice #[NUMBER]). On [BAN_DATE], shortly after taking payment, the merchant unilaterally disabled my account and cut off all access without delivering the paid service period. I asked the merchant for a refund on [TICKET_DATE] and was refused on [REPLY_DATE] (receipt, lockout screenshot, and reply attached). I am disputing this charge under Services Not Rendered (Visa 13.1 / Mastercard 4853).
```

### 4. 顺手留档与监管投诉

![BANNED BY ANTHROPIC 公开档案站](../assets/preview/banned-by-anthropic.jpg)

提交完银行争议后，可以把抹掉隐私信息的经过记到公开档案站 [bannedbyanthropic.com](https://bannedbyanthropic.com)（开源仓库 [maxkle1nz/banned-by-anthropic-public](https://github.com/maxkle1nz/banned-by-anthropic-public)，欧洲 SEPA 细节另见 [banwave.io](https://banwave.io)）。遇到大面积扣款秒封或重复扣费的，也可以顺手往美国 FTC（[reportfraud.ftc.gov](https://reportfraud.ftc.gov/)）或欧盟消费者中心（[ECC-Net](https://commission.europa.eu/live-work-travel-eu/consumer-rights-and-complaints/resolve-your-consumer-complaint/european-consumer-centres-network-ecc-net_en)）交一份投诉记录。
