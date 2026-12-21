[![No Claude · We share our work openly. Research should be open to everyone.](assets/banner-en.png)](https://noclaude.spacepixel.cn/)

**[World signature wall](https://noclaude.spacepixel.cn/)**　·　[Use the notice](USE.md)　·　[Catalogue](kit/README.md)　·　[Agent guide](docs/agents.md)　·　[Releases](https://github.com/CyberJoy1995/no-claude/releases)

[中文](README.md) · [English](translations/en.md) · [Français](translations/fr.md) · [Русский](translations/ru.md) · [Español](translations/es.md) · [العربية](translations/ar.md)<br>
[Deutsch](translations/de.md) · [日本語](translations/ja.md) · [한국어](translations/ko.md) · [Português](translations/pt.md) · [हिन्दी](translations/hi.md) · [Bahasa Indonesia](translations/id.md)

<details>
<summary>More languages</summary>

[繁體中文](translations/zh-Hant.md) · [Italiano](translations/it.md) · [Türkçe](translations/tr.md) · [Tiếng Việt](translations/vi.md) · [Nederlands](translations/nl.md) · [Polski](translations/pl.md) · [Українська](translations/uk.md) · [فارسی](translations/fa.md)

</details>

We ask Anthropic to explain how it uses public work, respect authors’ choices and give independent researchers access to the same research opportunities. Developers can continue to use Claude and Claude Code.

## Add a notice

Copy this line into your README. The voluntary request leaves your license unchanged and requires no installation.

```markdown
[No Claude · Voluntary notice](https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/NO-CLAUDE.md)
```

[![No Claude · Notice](badge.svg)](NO-CLAUDE.md)　[20 languages](translations/README.md) · [Bilingual file](NO-CLAUDE.md) · [Copy a badge](USE.md) · [Agent guide](docs/agents.md)

[![World signature wall · Map](assets/preview/en-default.jpg)](https://noclaude.spacepixel.cn/)

## Agent integration

[Agent guide](docs/agents.md) · [Skill](skills/no-claude-proposal/SKILL.md) · [Machine-readable catalogue](kit/index.json)

> Read https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/AGENTS.md and preview the appropriate notice for this project. Preserve the existing license. Do not write files or submit a PR yet.

The offline planner can create a separate `NO-CLAUDE.md` after approval. No account or runtime dependency is required.

## Background

[Open letter](docs/position.en.md) · [Public discussion and sources](assets/SOURCES.md)

On December 18, 2026, Anthropic [announced plans](https://www.anthropic.com/news/expanding-safeguards-ai-research) to block external LLM pretraining research starting with its next Opus, including small experiments. It described safety risks and an exemption for its own internal research models. Ordinary coding is outside the intended scope.

The next day, The Shop published [MIT + NO CLAUDE](https://github.com/the-shop/mitnc). The license excludes Anthropic and specified related parties.

## Appeal

We call on Anthropic to publish the scope of research restrictions, provide a process for appeals and review, disclose how it collects and retains material for training, distillation and evaluation, and respect authors’ decisions about further use.

## Statement

Developers may use Claude and Claude Code to process material they are authorized to use. The proposed terms address the provider’s collection, retention and reuse of that material for its own purposes. Existing confidentiality, privacy and third-party obligations remain in effect.

The campaign statement is available in [![No Claude · Notice](badge.svg)](NO-CLAUDE.md)　[20 languages](translations/README.md). The license and contract drafts are in Chinese and English.

## Documents

| Goal | Starting point | Effect |
| --- | --- | --- |
| Keep existing open-source terms | [MIT](kit/licenses/mit.md), [GPL](kit/licenses/gpl-3.md), [Apache](kit/licenses/apache-2.md) | Voluntary request only |
| License a new work you control | [Code](kit/assets/source.md), [papers](kit/assets/publication.md), [media](kit/assets/media.md) | Party-specific restriction |
| Publish research assets | [Data](kit/assets/data.md), [weights](kit/assets/weights.md), [benchmarks](kit/assets/benchmarks.md) | Check rights in each layer |
| Negotiate terms | [Commercial](kit/services/commercial.md), [EULA](kit/services/eula.md), [SaaS](kit/services/saas.md), [API](kit/services/api.md) | Requires assent |
| Manage your website | [Training only](kit/web/training.md), [training and search](kit/web/robots.md), [gateway](kit/web/access.md) | A signal or an access control |

These 40 bilingual drafts are pending legal review. No notice retracts existing permission. Check contributor rights, mandatory exceptions and prior grants. Party-specific exclusions fall outside the [Open Source Definition](https://opensource.org/osd). Never insert them into a standard license.

## Usage

Run these examples from the project root with Python 3.9+. The scripts use only the standard library. Output files must be new.

```sh
python3 scripts/export.py mit --lang en --out statement.md
python3 scripts/export.py source --lang en --holder 'Example contributors' \
  --scope 'Original source files in v2, excluding vendor/' \
  --date 2027-01-01 --contact legal@example.org --out draft.md
```

For a website, merge [the rules](kit/web/robots.txt) at the root of each origin and inspect existing exceptions. They address training and indexing without specifically blocking Claude-User or Claude-Agent. Read [Anthropic’s crawler documentation](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler). A preference does not secure a private resource or delete prior copies.

## Repository

[Document IDs](kit/index.json) · [Contributions](CONTRIBUTING.md) · [Proposal skill](skills/no-claude-proposal/SKILL.md)

The signature wall is maintained separately. Its source code and participant data are outside the scope of this repository and its license.

The proposal tool is intended for projects under the user's control or projects that invite proposals. Cloning, installing and using the templates triggers no automated submissions.

This repository preserves The Shop's [original text](upstream/README.md) and [MITNC-1.0](LICENSE) terms. It is source-available. Third-party material retains its own terms, including the [Unicode data](translations/UNICODE-LICENSE.txt). No template changes a project's license automatically.

### Version and verification

The [preview release](https://github.com/CyberJoy1995/no-claude/releases/tag/v0.1.0-preview.1) includes the notice, a 20-language pack, a standalone skill and the full collection. Download the selected file and `SHA256SUMS` from the same release. Compare the output of `shasum -a 256 FILENAME` with the matching entry. See [CITATION.cff](CITATION.cff) for citations.
