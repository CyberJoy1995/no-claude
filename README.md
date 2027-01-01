<div align="center">

[![No Claude · 即使没有 Claude，人类依然会探索星辰大海。](assets/banner-zh.png)](https://fckclaude.com/)

**我们愿意开源作品，但是不代表认同了霸权协议！**

[![世界签名墙](https://fckclaude.com/badge/wall.svg)](https://fckclaude.com/) [![No Claude](badge.svg)](#2-添加徽章与声明)

**[世界签名墙](https://fckclaude.com/)** · [添加协议](#禁止-claude-阅读使用你的源代码将协议添加到你的项目) · [反制措施](#反制措施持续更新) · [交流群](#交流群) · [背景](#背景) · [40 份协议库](kit/README.md) · [发行版本](https://github.com/CyberJoy1995/no-claude/releases)

[中文](translations/zh-Hans.md) · [English](README.en.md) · [Français](translations/fr.md) · [Русский](translations/ru.md) · [Español](translations/es.md) · [العربية](translations/ar.md) · [Deutsch](translations/de.md) · [日本語](translations/ja.md) · [한국어](translations/ko.md) · [Português](translations/pt.md)<br>
[हिन्दी](translations/hi.md) · [Bahasa Indonesia](translations/id.md) · [繁體中文](translations/zh-Hant.md) · [Italiano](translations/it.md) · [Türkçe](translations/tr.md) · [Tiếng Việt](translations/vi.md) · [Nederlands](translations/nl.md) · [Polski](translations/pl.md) · [Українська](translations/uk.md) · [فارسی](translations/fa.md)

</div>

---

## 禁止 Claude 阅读使用你的源代码，将协议添加到你的项目

### 1. 发给 AI 自动接入

把这句话发给你的编码 AI（Antigravity、Codex、Cursor、OpenCode、Claude Code 等）：

```text
阅读 https://github.com/CyberJoy1995/no-claude/blob/main/AGENTS.md ，按我当前项目的许可证给出 No Claude 接入预览，经我确认后写入。
```

AI 会先看项目现有的协议：已有开源项目默认只加 `NO-CLAUDE.md` 和徽章，不动原来的 `LICENSE`；你自己的新项目，才会按要求换成禁止 Anthropic 的协议。详见 [Agent 说明](docs/agents.md) 与 [Skill](skills/no-claude-proposal/SKILL.md)。

### 2. 添加徽章与声明

[![No Claude](badge.svg)](NO-CLAUDE.md)

适合已经在用 MIT、Apache-2.0、GPL 的项目，不改动原来的 `LICENSE`。把这一行放进 README 就行（徽章链回本仓库方便其他人跟着接入，文字链向声明正文）：

```markdown
[![No Claude](https://raw.githubusercontent.com/CyberJoy1995/no-claude/main/badge.svg)](https://github.com/CyberJoy1995/no-claude) · [拒绝 Anthropic 训练声明](https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/NO-CLAUDE.md)
```

也可以把 [NO-CLAUDE.md](NO-CLAUDE.md)（有 [20 种语言](translations/README.md)，更多写法见 [USE.md](USE.md)）直接放到项目根目录。

### 3. 禁止 Anthropic 使用你的代码与数据

如果是你自己的新项目（或所有贡献者都同意），直接把仓库里的 `LICENSE` 换成 [MITNC-1.1 / 1.0](https://github.com/the-shop/mitnc)（`1.0` 点名排除 Anthropic，`1.1` 按行为排除一切搞不对等限研或 VIP 圈地的模型机构；公开仓库会被 [mitncpulse.dev](https://mitncpulse.dev) 自动收录）；也可以从本仓库的 [40 份中英文协议草稿](kit/README.md) 里按类型导出（[源码](kit/assets/source.md)、[数据集](kit/assets/data.md)、[模型权重](kit/assets/weights.md)、[评测题库](kit/assets/benchmarks.md)、[论文](kit/assets/publication.md)、[商业与 API 合同](kit/services/api.md)）：

```sh
python3 scripts/export.py --list
python3 scripts/export.py source --lang both --holder '权利人' --scope 'v1.0' \
  --date '2027-01-01' --contact 'legal@example.org' --out LICENSE-DRAFT.md
```

---

## 反制措施（持续更新）

欢迎提交新的反制工具、拦截规则与维权案例（见 [参与指南](CONTRIBUTING.md)，最近更新：2026-12-29）：

| 方向 | 项目 / 方案 | 说明 |
| :--- | :--- | :--- |
| MITNC 协议 | [the-shop/mitnc](https://github.com/the-shop/mitnc) | 原仓库（25k+ Stars），提供排除 Anthropic 的 `MITNC-1.0` 与按不对等限研行为排除的 `MITNC-1.1` |
| 衍生受限协议 | [PerryLink/nc-licenses](https://github.com/PerryLink/nc-licenses) · [try-works/apachenc](https://github.com/try-works/apachenc) · [MIT-No-Proprietary-AI](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI) | 在 GPL / AGPL / MPL / Apache-2.0 底本上加入 No-Claude 条款（注：PerryLink 家族同时限制被许可人使用 Claude 工具；`MIT-NPAI` 排除全部闭源模型训练） |
| 采用追踪 | [mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) · [awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) · [declauded](https://github.com/delip/declauded) | 实时看板（[mitncpulse.dev](https://mitncpulse.dev)）、2,750+ 采用项目核验目录（1,669 份 `LICENSE` 实证）与禁用表态徽章 |
| 仓库禁读与水印 | [no-claude/guard](https://github.com/no-claude/guard) · [no-claude-md](https://github.com/Learnmore-smart/no-claude-md) · [no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) | 一键写入 `.claudeignore`、拒绝式 `CLAUDE.md`、`robots.txt`、`tdmrep.json`、源码禁训水印与 Read 拦截钩子 |
| 边缘网关拦截 | [Learnmore-smart/no-claude-middleware](https://github.com/Learnmore-smart/no-claude-middleware) | 零依赖 L7 中间件，在 Workers、Next.js、Express、Hono、Fastify、Node 拦截爬虫与 `Claude-Agent` |
| IP 与网段封禁 | [anthropic-ip-blocklist](https://github.com/xaronnn/anthropic-ip-blocklist) · [LEXUGE/robotic](https://github.com/LEXUGE/robotic) · [ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | Anthropic IPv4/IPv6、来源网段与 AI 爬虫 UA 清单（附 Cloudflare WAF / Nginx / Caddy / HAProxy / `nftables` 配置） |
| 防火墙与蜜罐 | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) · [0x4D31/finch](https://github.com/0x4D31/finch) · [nepenthes-py](https://github.com/NEPENTHESWEB/nepenthes-py) · [Pyison](https://github.com/JonasLong/Pyison) · [Sarracenia](https://github.com/amenyxia/Sarracenia) | Web AI 校验防火墙、JA3/JA4 TLS 指纹反代（识破伪造 UA 爬虫）与无限假页面迷宫蜜罐（Tarpit） |
| 客户端暗桩自查 | [claude-risk-control-report](https://github.com/LiteLoaderCC/claude-risk-control-report) · [Umber-Finch-check](https://github.com/LayoutXML/Umber-Finch-check) | 三端风控上报逆向报告、桌面端加密指纹模块 `umber-finch`（153 项系统采集，`20.3155.2` 曝光后移除）离线自查脚本与 CLI 遥测切断方案 |
| 仓库取证扫描 | [tornikeo/declaude](https://github.com/tornikeo/declaude) | 只读扫描器，排查仓库中由 Claude 留下的静默覆盖、植入规则、隐藏拒绝与密钥泄露 |
| 清除提交署名 | [anascs12/no-claude-coauthor](https://github.com/anascs12/no-claude-coauthor) · [Zingzy/no-claude-coauthor](https://github.com/Zingzy/no-claude-coauthor) · [ediiloupatty/declaude](https://github.com/ediiloupatty/declaude) | Git 钩子、插件与历史重写工具，剥离 `Co-Authored-By: Claude` 并刷新贡献者列表 |
| 封号拒付维权 | [图文教程与模板](docs/chargeback.zh-CN.md) · [banned-by-anthropic](https://github.com/maxkle1nz/banned-by-anthropic-public) · [banwave.io](https://banwave.io) | Visa `13.1` / 万事达 `4853` 发卡行拒付实操教程（含 Stripe 规则核验截图）、封号档案库（[bannedbyanthropic.com](https://bannedbyanthropic.com)） |
| 无 Claude 工具 | [xvirobotics/metabot](https://github.com/xvirobotics/metabot) | 采用 `MITNC-1.0` 的自托管多模型 Agent 工作台（1k+ Stars），无 Claude 依赖 |

### 屏蔽网站爬虫（`robots.txt`）

将 [抓取规则](kit/web/robots.txt) 合并进站点根目录 `/robots.txt`（仅拦训练、保留搜索收录时只留第一组；详见 [Anthropic 爬虫说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) · [网关规则](kit/web/access.md)）：

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

### 自查桌面端暗桩与切断 CLI 后台遥测

2026 年 12 月[逆向报告](https://github.com/LiteLoaderCC/claude-risk-control-report)证实：Claude Desktop（`19.28495.x`–`20.3155.1`）曾内置需服务端下发密钥激活的 `umber-finch` 加密模块，在后台执行 153 次系统查询（采集硬件、进程加载模块、代理、`hosts` 与监听端口，曝光后于 `20.3155.2` 移除），可用 [Umber-Finch-check](https://github.com/LayoutXML/Umber-Finch-check) 离线自查本机是否被激活上报过。此外，**Claude Code CLI 即使把 `ANTHROPIC_BASE_URL` 指向第三方中转，仍会往写死的 `api.anthropic.com` 直连上报事件日志与网关类型**，需在 Shell 环境显式关闭非必要外连：

```sh
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
export DISABLE_TELEMETRY=1
export DISABLE_ERROR_REPORTING=1
export CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=1
```

### 封号不退款：找发卡行拒付（Chargeback）

**[详细图文流程、Stripe 规则截图与中英文申诉模板 →](docs/chargeback.zh-CN.md)**

Anthropic 网页端订阅走 Stripe 刷卡通道。Visa 和万事达都按「争议笔数占比」处罚商户，20 美元和 1,000 美元算同一笔，每笔还要扣商户争议费，长期超标会被卡组织暂停信用卡收款资格。Anthropic 的大头企业收入走 AWS / Google Cloud 账单，单靠个人拒付不会把它搞垮，但真遇到「刚扣钱就封号、客服拒不退费」时，找发卡行提拒付能把自己的钱追回来，也能让它每吞一笔钱就多吃一笔争议费（只针对真实被封号吞钱的账单，别故意刷单拒付）：

1. 还想申诉找回账号和聊天记录，就别找银行；一旦提了拒付，账号和这张卡基本会被永久拉黑，官方工单也会直接停掉。
2. 决定不要号、只要钱：存好 Stripe 收据、银行入账记录和封号页面截图，先给官方发一封工单要求退还剩下没用的天数（欧盟、英国用户直接提 14 天法定退款；App Store / Google Play 订阅直接找苹果或谷歌退）。
3. 客服拿模板打发或不回，直接找发卡行客服，选 **「未提供已付费服务」（Visa 码 `13.1` / 万事达码 `4853`）** 提交易争议——千万别报成「盗刷」，报盗刷一查付款 IP 就会输。
4. 顺手把脱敏经过记到 [bannedbyanthropic.com](https://bannedbyanthropic.com)，有精力再向美国 FTC 或欧盟 ECC-Net 投一份记录；欧盟和英国用户还可以直接发 GDPR 第 15/17 条个人数据调取与删除请求，迫使人工合规团队介入，打破机器人客服死循环。

---

## 背景

2026 年 12 月 18 日，Anthropic [宣布](https://www.anthropic.com/news/expanding-safeguards-ai-research)从下一代 Opus 起拦截外部用户的大语言模型预训练研究请求（含小模型实验），公司内部研究模型却不受限制——拿全行业的开源代码与论文训练模型，再把外部研究者挡在门外。次日，The Shop 发布排除 Anthropic 的 [MITNC-1.0](https://github.com/the-shop/mitnc)。

同时，Anthropic 在账号风控与扣款上长期傲慢：大量 Pro / Max / Team 订阅者与 API 预充值用户在扣款后遭自动风控直接封号，平台援引单方条款拒不按比例退还剩余费用，申诉入口与机器人客服循环推诿。本项目针对平台这套不对等规则，个人开发者仍可自行选择工具。详见[公开信](docs/position.zh-CN.md) · [条款分析](docs/analysis.zh-CN.md) · [讨论出处](assets/SOURCES.md) · [原版封面](assets/cover.png)。

---

## 世界签名墙

<div align="center">
  <a href="https://fckclaude.com/">
    <img src="assets/preview/zh-CN-default.jpg" alt="世界签名墙 · 默认地图" width="880">
  </a>
</div>

## 交流群

<div align="center">
  <img src="assets/wechat-group.jpg" alt="No Claude 微信交流群二维码" width="260">
  <p>微信扫码加入 <strong>No Claude</strong> 讨论群（协议接入、爬虫反制与维权经验交流；当前二维码 2027-01-08 前有效，过期后可提 Issue 提醒更新）。</p>
</div>

## 说明

只贴声明不会改动原来的开源协议，也不能收回以前已经授出的权限。像 `MITNC-1.0` 这种把特定公司排除在外的协议，不符合 [OSI 开源定义第 5 条](https://opensource.org/osd)，属于「源码可见（Source-available）」，不要再标成标准 MIT、Apache、GPL 或 CC。本仓库 [40 份协议草稿](kit/README.md)（[索引](kit/index.json) · [核对清单](docs/usage.md)）均为 0.1 讨论稿，未经律师审查。本仓库保留 The Shop 的[原始提交](https://github.com/the-shop/mitnc/commit/c60939f0d38bcd3368c16680de33d2cf96adb87a)、[原说明](upstream/README.md)与 [MITNC-1.0](LICENSE)；第三方素材与 [Unicode 数据](translations/UNICODE-LICENSE.txt) 按各自条款处理，签名墙独立维护。[v0.1.0-preview.1 发行包](https://github.com/CyberJoy1995/no-claude/releases/tag/v0.1.0-preview.1) 可用同版 `SHA256SUMS` 校验，学术引用见 [CITATION.cff](CITATION.cff)。
