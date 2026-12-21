<p align="center"><img src="assets/cover.png" width="100%" alt="No Claude Project。我们愿意开源作品，但是不代表认同了霸权协议！"></p>

# No Claude Project

[English](README.en.md)　·　[其他语言](translations/README.md)　·　[公开信](docs/position.zh-CN.md)　·　[40 份独立文件](kit/README.md)　·　[原帖与出处](assets/SOURCES.md)

**我们希望 Anthropic 在用大家公开的成果训练模型时，也让其他人有机会开展同样的研究。**

很多人第一次跑通实验，靠的是别人公开的代码、论文和数据。今天这些成果能帮助公司训练模型。我们担心，明天想用同一批工具做研究的学生、作者和小团队，却只能站在门外。

## 发生了什么

2026 年 12 月 18 日，Anthropic [宣布](https://www.anthropic.com/news/expanding-safeguards-ai-research)，从下一代 Opus 开始，将拦截大语言模型预训练研究请求，包括小模型实验。它解释了降低训练成本的新方法扩散可能带来的安全风险，也明确说明内部研究模型不受这些限制。普通编程不在这项措施的目标范围内。

12 月 19 日，The Shop 发布 [MIT + NO CLAUDE](https://github.com/the-shop/mitnc)。它以许可条款回应这一政策，拒绝向 Anthropic 及其特定关联方授权。我们从这里出发，分别处理作者公开表态、作品授权、商业合同和网站采集。

我们的诉求是让研究限制可以被检验、申诉和复审，让作者知道谁在使用作品、为了什么、保留多久。我们反对把大家积累的知识变成少数公司独占的研究优势。

[读完整公开信](docs/position.zh-CN.md)　·　[查看与 MITNC 的差别](docs/analysis.zh-CN.md)

## 先选适合自己的文件

| 你的情况 | 可直接阅读的草案 | 采用后的范围 |
| --- | --- | --- |
| 已有开源项目，想保留原许可 | [MIT](kit/licenses/mit.md) · [Apache-2.0](kit/licenses/apache-2.md) · [GPL](kit/licenses/gpl-3.md) · [BSD](kit/licenses/bsd-3.md) | 表达意愿，现行权利不变 |
| 发布新作品，拥有完整授权权利 | [源码](kit/assets/source.md) · [论文](kit/assets/publication.md) · [设计和音视频](kit/assets/media.md) | 对特定主体设限的独立许可 |
| 公开研究材料 | [数据集](kit/assets/data.md) · [权重](kit/assets/weights.md) · [题库](kit/assets/benchmarks.md) | 分别列明权属、版本与排除项 |
| 出售软件或提供服务 | [商业合同](kit/services/commercial.md) · [闭源软件](kit/services/eula.md) · [SaaS](kit/services/saas.md) · [API](kit/services/api.md) | 需有效纳入双方接受的合同 |
| 管理网站、文档或下载站 | [抓取指引](kit/web/robots.md) · [训练爬虫](kit/web/training.md) · [网关](kit/web/access.md) | 声明偏好或配置访问控制 |

**0.1 讨论稿**　每份文件含中英文、使用说明、适用范围与参考资料。尚未经过法律审核。请根据适用法律、权属和已签合同核对。含主体排除的许可不符合 [OSI 开源定义第 5 条](https://opensource.org/osd)。请勿将它标成标准 MIT、Apache、GPL 或 CC。

## 两分钟上手

### 保留已有许可

从[声明目录](kit/README.md)选出对应文件，将所需语言的声明贴到 README 的独立段落。保留原 LICENSE、NOTICE 和第三方归属。声明不能收回此前已授予的权利。

### 自管网站

把[这个片段](kit/web/robots.txt)合并到每个对应站点根目录的 `/robots.txt`，不要覆盖已有文件。

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-SearchBot
Disallow: /
```

第一组针对训练采集，第二组针对搜索索引。如果希望继续出现在 Claude 搜索中，只用第一组。两组都未指定用户主动请求的 Claude-User 或 Claude-Agent。规则不会删除已取得的副本。请核对 [Anthropic 的说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)和[协议的边界](https://www.rfc-editor.org/rfc/rfc9309.html)。

### 导出并填写文件

用 Python 3.9 或更新版本在仓库根目录执行。只依赖标准库。脚本不联网，不替换项目许可，也不覆盖现有文件。

```sh
python3 scripts/export.py mit --lang zh --out statement.md
python3 scripts/export.py api --lang both --holder '示例公司' \
  --scope '服务 v2，限自有接口返回字段' --date '2027-01-01' \
  --contact 'legal@example.org' --agreement '示例客户，主合同第 01 号' \
  --out api-review.md
```

[机器可读目录](kit/index.json)　·　[操作与核对清单](docs/usage.md)　·　[提案 Skill](skills/no-claude-proposal/SKILL.md)

## 常见问题

**我能继续让 Claude Code 修改代码吗？**<br>
可以。草案允许处理独立用户主动发起的请求，不要求开发者核查平台设置。另有保密或隐私义务时仍须遵守。草案也无法保证服务商实际执行了删除。

**我发布的 MIT 项目真的能禁止 Anthropic 使用吗？**<br>
仅发布声明做不到。需要先查清权属和已有授权。对有权另行授权的新内容，可以评估受限许可。已有独立授权、第三方内容与法定例外仍需单独处理。

**我可以为其他项目提议加入吗？**<br>
先看维护者是否愿意讨论这个议题。只对明确邀请或自己控制的项目准备单独的文档提案。克隆、安装、使用文件都不会触发自动提交。欢迎贡献翻译、条款案例和错误更正，见[参与指南](CONTRIBUTING.md)。

## 来源与许可

保留 The Shop 的[原始提交](https://github.com/the-shop/mitnc/commit/c60939f0d38bcd3368c16680de33d2cf96adb87a)、[原说明](upstream/README.md)和[许可原文](LICENSE)。本仓库沿用 MITNC-1.0，受限源码可见。模板中的拟议条款只供选择和审阅，不自动替换本仓库或使用者项目的许可。第三方图标、公开帖文及 [Unicode 数据](translations/UNICODE-LICENSE.txt)按各自权利和条款处理。
