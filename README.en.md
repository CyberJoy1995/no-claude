<div align="center">

[![No Claude · Even without Claude, humanity will keep exploring the stars.](assets/banner-en.png)](https://fckclaude.com/)

**We share our work as open source. That does not mean we accept hegemonic terms!**

[![World signature wall](https://fckclaude.com/badge/wall.svg)](https://fckclaude.com/) [![No Claude](badge.svg)](#2-add-badge--statement)

**[World signature wall](https://fckclaude.com/)** · [Add to project](#stop-claude-from-reading-or-using-your-source-code--add-to-your-project) · [Countermeasures](#countermeasures-continuously-updated) · [Background](#background) · [40 draft clauses](kit/README.md) · [Releases](https://github.com/CyberJoy1995/no-claude/releases)

[中文](README.md) · [English](translations/en.md) · [Français](translations/fr.md) · [Русский](translations/ru.md) · [Español](translations/es.md) · [العربية](translations/ar.md) · [Deutsch](translations/de.md) · [日本語](translations/ja.md) · [한국어](translations/ko.md) · [Português](translations/pt.md)<br>
[हिन्दी](translations/hi.md) · [Bahasa Indonesia](translations/id.md) · [繁體中文](translations/zh-Hant.md) · [Italiano](translations/it.md) · [Türkçe](translations/tr.md) · [Tiếng Việt](translations/vi.md) · [Nederlands](translations/nl.md) · [Polski](translations/pl.md) · [Українська](translations/uk.md) · [فارسی](translations/fa.md)

</div>

---

## Stop Claude From Reading or Using Your Source Code — Add to Your Project

### 1. Send to Your AI Agent

Send this line to your coding AI (Antigravity, Codex, Cursor, OpenCode, Claude Code, etc.):

```text
Read https://github.com/CyberJoy1995/no-claude/blob/main/AGENTS.md , check this project's license, preview the matching No Claude setup, and write it after I confirm.
```

The agent checks your current license first: existing open-source projects get `NO-CLAUDE.md` and the badge without touching `LICENSE`, while your own new projects can switch to a license that excludes Anthropic. Details in [Agent guide](docs/agents.md) and [Skill](skills/no-claude-proposal/SKILL.md).

### 2. Add Badge & Statement

[![No Claude](badge.svg)](NO-CLAUDE.md)

For existing MIT, Apache-2.0, or GPL projects, leave `LICENSE` untouched and drop this line into your README (the badge links back here so others can adopt it; the text link points to the statement):

```markdown
[![No Claude](https://raw.githubusercontent.com/CyberJoy1995/no-claude/main/badge.svg)](https://github.com/CyberJoy1995/no-claude) · [No Anthropic Training](https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/NO-CLAUDE.md)
```

You can also put [NO-CLAUDE.md](NO-CLAUDE.md) ([20 languages](translations/README.md); more snippets in [USE.md](USE.md)) in your repo root.

### 3. Block Anthropic From Using Your Code & Data

For your own new project (or with all contributors’ agreement), replace `LICENSE` with [MITNC-1.0](https://github.com/the-shop/mitnc) (public repos are picked up automatically by [mitncpulse.dev](https://mitncpulse.dev)), or export a matching version from our [40 bilingual drafts](kit/README.md) ([code](kit/assets/source.md), [datasets](kit/assets/data.md), [weights](kit/assets/weights.md), [benchmarks](kit/assets/benchmarks.md), [papers](kit/assets/publication.md), [commercial & API contracts](kit/services/api.md)):

```sh
python3 scripts/export.py --list
python3 scripts/export.py source --lang en --holder 'Rightsholder' --scope 'v1.0' \
  --date '2027-01-01' --contact 'legal@example.org' --out LICENSE-DRAFT.md
```

---

## Countermeasures (Continuously Updated)

Submit new tools, blocklists, and verified cases via [CONTRIBUTING.md](CONTRIBUTING.md) (last updated: 2026-12-21):

| Area | Projects / Guides | What they do |
| :--- | :--- | :--- |
| MITNC license | [the-shop/mitnc](https://github.com/the-shop/mitnc) | Canonical `MITNC-1.0` license (20k+ stars), excluding Anthropic and affiliates |
| License family | [PerryLink NC License Family](https://github.com/PerryLink/nc-licenses) | Seven source-available licenses (GPLNC / AGPLNC / GPL2NC / MPLNC / LGPLNC / EUPLNC / BYNC) adding No-Claude terms to copyleft or attribution bases; public adoption exists for GPLNC, AGPLNC and BYNC |
| Trackers | [mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) · [awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) · [declauded](https://github.com/delip/declauded) | Live dashboard ([mitncpulse.dev](https://mitncpulse.dev)), 400+ verified adopters list, and opt-out badges |
| Repo guards | [no-claude/guard](https://github.com/no-claude/guard) · [no-claude-md](https://github.com/Learnmore-smart/no-claude-md) | One-command `.claudeignore`, refusal `CLAUDE.md`, `.claude/settings.json`, `robots.txt`, `tdmrep.json`, and GitHub Action |
| Edge middleware | [Learnmore-smart/no-claude-middleware](https://github.com/Learnmore-smart/no-claude-middleware) | Zero-dependency L7 blocker for Workers, Next.js, Express, Hono, Fastify, and Node |
| IP & networks | [anthropic-ip-blocklist](https://github.com/xaronnn/anthropic-ip-blocklist) · [LEXUGE/robotic](https://github.com/LEXUGE/robotic) · [ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | Anthropic IPv4/IPv6, ASN, and crawler UA blocklists (Cloudflare WAF, Nginx, `nftables`) |
| Firewalls & tarpits | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) · [nepenthes-py](https://github.com/NEPENTHESWEB/nepenthes-py) · [Pyison](https://github.com/JonasLong/Pyison) · [Sarracenia](https://github.com/amenyxia/Sarracenia) | Web AI challenge firewall and Markov-maze tarpits draining uncooperative scrapers |
| Forensics | [tornikeo/declaude](https://github.com/tornikeo/declaude) | Read-only scanner for silent overrides, planted rules, hidden denials, and secret leaks left by Claude |
| Attribution | [anascs12/no-claude-coauthor](https://github.com/anascs12/no-claude-coauthor) · [Zingzy/no-claude-coauthor](https://github.com/Zingzy/no-claude-coauthor) · [ediiloupatty/declaude](https://github.com/ediiloupatty/declaude) | Git hooks, plugins, and history scrubbers removing `Co-Authored-By: Claude` |
| Ban & chargeback | [Tutorial & Templates](docs/chargeback.en.md) · [banned-by-anthropic](https://github.com/maxkle1nz/banned-by-anthropic-public) · [banwave.io](https://banwave.io) | Step-by-step Visa `13.1` / MC `4853` chargeback guide (with Stripe rule screenshots) and lockout archive ([bannedbyanthropic.com](https://bannedbyanthropic.com)) |
| Claude-free | [xvirobotics/metabot](https://github.com/xvirobotics/metabot) | Self-hosted multi-model agent workspace (1k+ stars) under `MITNC-1.0` |

### Block Web Crawlers (`robots.txt`)

Merge [these rules](kit/web/robots.txt) into `/robots.txt` at your site root (keep only the first block to remain in Claude Search; see [Anthropic crawler docs](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) · [Gateway policy](kit/web/access.md)):

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

### Banned Without Refund: Card Chargeback Guide

**[Step-by-step guide, Stripe rule screenshots & dispute templates →](docs/chargeback.en.md)**

Claude’s web subscriptions run through Stripe. Visa and Mastercard penalize merchants by **dispute count ratio**, not dollar size—a \$20 dispute counts the same as \$1,000, adds a per-dispute fee, and sustained breaches can cost a merchant its card acceptance. Anthropic’s enterprise revenue runs through AWS and Google Cloud billing, so individual chargebacks won’t bankrupt it, but when you get locked out right after paying and support refuses a refund, a bank dispute gets your money back and makes the platform eat real dispute fees (only dispute genuine locked-out charges—never subscribe just to charge back):

1. If you still want the account and chat history back, appeal first and leave your bank out of it—a chargeback permanently blacklists the account and card and freezes open tickets.
2. Once you just want your money back, save your Stripe invoice, posted bank entry, and ban screenshot, and send one billing ticket asking to refund the unused paid period (cite EU/UK 14-day rules where applicable; refund App Store / Google Play purchases through Apple or Google).
3. When support refuses or ignores you, file a dispute with your card issuer under **Services Not Rendered (Visa `13.1` / Mastercard `4853`)**—do not report the card as stolen, or payment IP logs will sink your claim.
4. Log a redacted report at [bannedbyanthropic.com](https://bannedbyanthropic.com) and file with the US FTC or EU ECC-Net if you have time.

---

## Background

On December 18, 2026, Anthropic [announced](https://www.anthropic.com/news/expanding-safeguards-ai-research) that starting with its next Opus it will block external LLM pretraining research (including small-scale experiments) while leaving its own internal research models uncapped—training on the world’s open code and papers, then closing the door on outside researchers. The next day, The Shop released [MITNC-1.0](https://github.com/the-shop/mitnc).

At the same time, developers have long faced heavy-handed account bans and billing lockouts: paying Pro, Max, and Team subscribers and pre-funded API accounts abruptly disabled by automated sweeps, prorated refunds denied under boilerplate terms, and appeals stuck in bot support loops. This repository targets those one-sided platform practices, leaving individual developers free to choose their own tools. See [Open letter](docs/position.en.md) · [MITNC analysis (ZH)](docs/analysis.zh-CN.md) · [Public sources](assets/SOURCES.md).

---

## World Signature Wall

<div align="center">
  <a href="https://fckclaude.com/">
    <img src="assets/preview/en-default.jpg" alt="World signature wall · Map" width="880">
  </a>
</div>

## Notes

Adding a statement leaves your existing open-source license untouched and cannot revoke prior permissions. Entity-excluding licenses (`MITNC-1.0`) fall outside [Open Source Definition §5](https://opensource.org/osd) and are source-available—do not label them as standard MIT, Apache, GPL, or CC. Our [40 bilingual drafts](kit/README.md) ([JSON index](kit/index.json) · [checklist](docs/usage.md)) are 0.1 discussion drafts pending legal review. Preserves The Shop’s [original commit](https://github.com/the-shop/mitnc/commit/c60939f0d38bcd3368c16680de33d2cf96adb87a), [README](upstream/README.md), and [MITNC-1.0](LICENSE); third-party assets and [Unicode data](translations/UNICODE-LICENSE.txt) keep their own terms, and the signature wall is maintained separately. Verify [v0.1.0-preview.1](https://github.com/CyberJoy1995/no-claude/releases/tag/v0.1.0-preview.1) with `SHA256SUMS`; cite via [CITATION.cff](CITATION.cff).
