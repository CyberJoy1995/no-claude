# No Claude

[中文](translations/zh-Hans.md) · [English](README.en.md) · [Français](translations/fr.md) · [Русский](translations/ru.md) · [Español](translations/es.md) · [العربية](translations/ar.md)<br>
[Deutsch](translations/de.md) · [日本語](translations/ja.md) · [한국어](translations/ko.md) · [Português](translations/pt.md) · [हिन्दी](translations/hi.md) · [Bahasa Indonesia](translations/id.md)

<details>
<summary>其他语言 · More languages</summary>

[繁體中文](translations/zh-Hant.md) · [Italiano](translations/it.md) · [Türkçe](translations/tr.md) · [Tiếng Việt](translations/vi.md) · [Nederlands](translations/nl.md) · [Polski](translations/pl.md) · [Українська](translations/uk.md) · [فارسی](translations/fa.md)

</details>

[![No Claude · Notice](badge.svg)](NO-CLAUDE.md)　[引用与徽章](USE.md) · [40 份协议与声明](kit/README.md) · [网站预览](docs/preview.md) · [版本记录](CHANGELOG.md) · [下载 v0.1.0-preview.1](https://github.com/CyberJoy1995/no-claude/releases/tag/v0.1.0-preview.1)

公开作品的用途，应当尊重作者的意愿。我们呼吁 Anthropic 说明其如何使用公开作品，并让独立研究者有机会开展同样的研究。开发者仍可使用 Claude 和 Claude Code。

## 项目引用

将这一行放进 README 即可。自愿声明独立于现有许可，无需安装工具或修改 LICENSE。

```markdown
[No Claude · 作品使用声明](https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/NO-CLAUDE.md)
```

[20 种语言的独立声明](translations/README.md)　·　[中英文文件](NO-CLAUDE.md)　·　[复制徽章](USE.md)　·　[Agent 接入](docs/agents.md)

[![No Claude 世界签名墙演示，地球与手机端星空](assets/preview/zh-CN-wall.jpg)](docs/preview.md)

[世界签名墙 · 网站预览](docs/preview.md)　画面使用虚构签名，尚未开放联署。

## Agent 接入

[接入与核对](docs/agents.md) · [Skill](skills/no-claude-proposal/SKILL.md) · [机器可读目录](kit/index.json)

> 阅读 https://github.com/CyberJoy1995/no-claude/blob/v0.1.0-preview.1/AGENTS.md ，按当前项目的许可与用途推荐声明，预览改动。保留原许可，暂不写入或提交 PR。

维护者选定后，离线工具可生成独立的 `NO-CLAUDE.md`。无需账号或运行时依赖。

## 背景

[![No Claude 与公开讨论摘录](assets/cover.png)](assets/SOURCES.md)

[公开信](docs/position.zh-CN.md)　·　[原帖与出处](assets/SOURCES.md)

2026 年 12 月 18 日，Anthropic [公布研究限制计划](https://www.anthropic.com/news/expanding-safeguards-ai-research)。从下一代 Opus 开始，外部用户借助该模型开展大语言模型预训练研究的请求将受到限制，范围包括小模型实验。公司将此归因于安全风险，其内部研究模型不受同等限制。普通编程不在这项措施的目标范围内。

12 月 19 日，The Shop 发布 [MIT + NO CLAUDE](https://github.com/the-shop/mitnc)，将 Anthropic 及特定关联方排除在授权范围之外。本项目据此整理了适用于代码、研究成果、创作内容、商业服务和网站采集的独立文件。

## 倡议

- **研究机会**　公开研究限制的适用范围、申诉渠道和复审机制，为独立研究者提供申请使用相关能力的途径。
- **作品使用**　说明作品的来源、用途和留存期限，分别披露训练、蒸馏和评测的使用方式。
- **授权范围**　尊重权利人对后续使用的选择，提供查询、拒绝和删除的渠道。

[公开信](docs/position.zh-CN.md)　·　[MITNC 条款分析](docs/analysis.zh-CN.md)

## 声明

开发者仍可使用 Claude 和 Claude Code 处理有权使用的材料。草案针对 Anthropic 及相关主体为自身目的采集、留存和使用作品的行为。保密、隐私和第三方授权义务继续适用。

自愿声明表达作者意愿，不改变现行许可。受限许可仅适用于权利人有权另行授权的内容。既有授权、第三方权利和法定例外须分别核对。

倡议和自愿声明提供 [20 种语言](translations/README.md)。许可与合同草案提供中英文对照。

## 协议

| 适用场景 | 文件 | 适用范围 |
| --- | --- | --- |
| 现有开源项目 | [MIT](kit/licenses/mit.md) · [Apache-2.0](kit/licenses/apache-2.md) · [GPL](kit/licenses/gpl-3.md) · [BSD](kit/licenses/bsd-3.md) | 表达意愿，现行权利不变 |
| 自有作品 | [源码](kit/assets/source.md) · [论文](kit/assets/publication.md) · [设计和音视频](kit/assets/media.md) | 对特定主体设限的独立许可 |
| 研究材料 | [数据集](kit/assets/data.md) · [权重](kit/assets/weights.md) · [题库](kit/assets/benchmarks.md) | 分别列明权属、版本与排除项 |
| 软件与服务 | [商业合同](kit/services/commercial.md) · [闭源软件](kit/services/eula.md) · [SaaS](kit/services/saas.md) · [API](kit/services/api.md) | 需有效纳入双方接受的合同 |
| 网站与文档 | [抓取指引](kit/web/robots.md) · [训练爬虫](kit/web/training.md) · [网关](kit/web/access.md) | 声明偏好或配置访问控制 |

**0.1 讨论稿**　每份文件含中英文、使用说明、适用范围与参考资料。尚未经过法律审核。请根据适用法律、权属和已签合同核对。含主体排除的许可不符合 [OSI 开源定义第 5 条](https://opensource.org/osd)。请勿将它标成标准 MIT、Apache、GPL 或 CC。

## 使用

### 项目声明

从[声明目录](kit/README.md)选出对应文件，将所需语言的声明贴到 README 的独立段落。保留原 LICENSE、NOTICE 和第三方归属。声明不能收回此前已授予的权利。

### 网站采集

[抓取规则](kit/web/robots.txt)可合并至对应站点根目录的 `/robots.txt`，保留已有配置。

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

第一组针对训练采集，第二组针对搜索索引。如果希望继续出现在 Claude 搜索中，只用第一组。两组都未指定用户主动请求的 Claude-User 或 Claude-Agent。规则不会删除已取得的副本。请核对 [Anthropic 的说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)和[协议的边界](https://www.rfc-editor.org/rfc/rfc9309.html)。

### 文件导出

用 Python 3.9 或更新版本在仓库根目录执行。只依赖标准库。脚本不联网，不替换项目许可，也不覆盖现有文件。

```sh
python3 scripts/export.py mit --lang zh --out statement.md
python3 scripts/export.py api --lang both --holder '示例公司' \
  --scope '服务 v2，限自有接口返回字段' --date '2027-01-01' \
  --contact 'legal@example.org' --agreement '示例客户，主合同第 01 号' \
  --out api-review.md
```

[机器可读目录](kit/index.json)　·　[操作与核对清单](docs/usage.md)　·　[提案 Skill](skills/no-claude-proposal/SKILL.md)

## 仓库

[文档目录](kit/README.md)　·　[参与指南](CONTRIBUTING.md)　·　[翻译](translations/README.md)

签名墙独立维护。网站源码和参与者数据不在本仓库及其许可范围内。

提案工具仅用于自有项目或明确邀请讨论的项目。克隆仓库、安装工具或使用模板均不会自动创建提案或提交变更。

### 来源与许可

保留 The Shop 的[原始提交](https://github.com/the-shop/mitnc/commit/c60939f0d38bcd3368c16680de33d2cf96adb87a)、[原说明](upstream/README.md)和[许可原文](LICENSE)。本仓库沿用 MITNC-1.0，受限源码可见。模板中的拟议条款只供选择和审阅，不自动替换本仓库或使用者项目的许可。第三方图标、公开帖文及 [Unicode 数据](translations/UNICODE-LICENSE.txt)按各自权利和条款处理。

### 版本与核验

[发行包](https://github.com/CyberJoy1995/no-claude/releases/tag/v0.1.0-preview.1)提供单份声明、20 种语言的声明包、独立 Skill 和完整资料。下载所需文件及同版 `SHA256SUMS`，在下载目录用 `shasum -a 256 文件名` 与清单中对应行比对。学术引用见 [CITATION.cff](CITATION.cff)。
