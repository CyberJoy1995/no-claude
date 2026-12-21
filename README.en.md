# No Claude Project

[中文](README.md) · [Languages](translations/README.md) · [Open letter](docs/position.en.md) · [Document library](kit/README.md) · [Sources](assets/SOURCES.md)

**When Anthropic trains models on publicly shared work, we want other people to have the opportunity to do the same research.**

On December 18, 2026, Anthropic [announced plans](https://www.anthropic.com/news/expanding-safeguards-ai-research) to block external LLM pretraining research starting with its next Opus, including small experiments. It described safety risks and an exemption for its own internal research models. Ordinary coding is outside the intended scope.

The next day, The Shop published [MIT + NO CLAUDE](https://github.com/the-shop/mitnc). This project explores how authors can respond without asking developers to stop using Claude.

## Choose a document

| Goal | Starting point | Effect |
| --- | --- | --- |
| Keep existing open-source terms | [MIT](kit/licenses/mit.md), [GPL](kit/licenses/gpl-3.md), [Apache](kit/licenses/apache-2.md) | Voluntary request only |
| License a new work you control | [Code](kit/assets/source.md), [papers](kit/assets/publication.md), [media](kit/assets/media.md) | Party-specific restriction |
| Publish research assets | [Data](kit/assets/data.md), [weights](kit/assets/weights.md), [benchmarks](kit/assets/benchmarks.md) | Check rights in each layer |
| Negotiate terms | [Commercial](kit/services/commercial.md), [EULA](kit/services/eula.md), [SaaS](kit/services/saas.md), [API](kit/services/api.md) | Requires assent |
| Manage your website | [Training only](kit/web/training.md), [training and search](kit/web/robots.md), [gateway](kit/web/access.md) | A signal or an access control |

These 40 bilingual drafts are pending legal review. No notice retracts existing permission. Check contributor rights, mandatory exceptions and prior grants. Party-specific exclusions fall outside the [Open Source Definition](https://opensource.org/osd). Never insert them into a standard license.

## Use the kit

Run these examples from the project root with Python 3.9+. The scripts use only the standard library. Output files must be new.

```sh
python3 scripts/export.py mit --lang en --out statement.md
python3 scripts/export.py source --lang en --holder 'Example contributors' \
  --scope 'Original source files in v2, excluding vendor/' \
  --date 2027-01-01 --contact legal@example.org --out draft.md
```

For a website, merge [the rules](kit/web/robots.txt) at the root of each origin and inspect existing exceptions. They address training and indexing without specifically blocking Claude-User or Claude-Agent. Read [Anthropic’s crawler documentation](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler). A preference does not secure a private resource or delete prior copies.

[Browse IDs](kit/index.json) · [Contribute](CONTRIBUTING.md) · [Prepare one invited proposal](skills/no-claude-proposal/SKILL.md)

This repository preserves The Shop's [original text](upstream/README.md) and [MITNC-1.0](LICENSE) terms. It is source-available. Third-party material retains its own terms, including the [Unicode data](translations/UNICODE-LICENSE.txt). No template changes a project's license automatically.
