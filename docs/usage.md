# 使用与验收 / Adoption checklist

## 选用文件

1. 区分你能控制的标的。列出自有内容、权利人、联合作者、受让范围、已发布版本与另有许可的部分。企业还应区分向客户提供产品和采购供应商服务。
2. 查看 [目录](../kit/README.md)。自愿声明、受限许可、合同附件、网站抓取偏好分别处理不同问题。每份可单独阅读，保留名称和版本以便识别。
3. 合同需填权利人、范围、日期、通知地址、主合同和相对方。另行核对适用法律、管辖、优先语言、删除和备份期限、签约权限及接受证据。导出稿本身不构成签署。
4. 对外展示时另列版权和第三方通知。若采用受限许可，检查包管理器、发布页及模型卡中的原许可标识。禁止用标准 MIT 标识代替定制条款。
5. 自管网站先备份原规则，再逐个主机检查覆盖范围、CDN 缓存和更具体的 Allow。监测误拦及用户主动请求。必要时恢复原文件。

## 脚本

```sh
python3 scripts/export.py --list
python3 scripts/export.py mit --lang en
python3 scripts/export.py robots --lang zh
python3 scripts/robots.py --mode background --file ./robots.txt
python3 scripts/robots.py --mode training
python3 scripts/proposal.py --project example/project --notice mit --lang zh
python3 scripts/check.py
```

导出支持 `zh`、`en` 和 `both`（默认）。单语言导出仅含选定正文及适用示例。双语导出保留说明和来源。导出脚本拒绝覆盖同名文件。

爬虫脚本只输出候选文本。默认拒绝训练抓取和搜索索引，可只选训练或搜索。读取本地文件时发现目标组已存在会停止，留给站长审核路径级例外。不得用同一路径重定向输入和输出。

提案工具只在终端打印单个仓库的本地草稿。不会抓取仓库列表、检查权限、打开 PR 或发送通知。提交前按 [Skill](../skills/no-claude-proposal/SKILL.md) 核实维护者邀请、既有讨论和用户授权。

## English

Choose a document by purpose. Identify authors, third-party rights, earlier grants and which version is covered. For contracts, verify authority, governing law, language, notice, retention, deletion and evidence of assent. Check packaging metadata. Confirm that existing site rules and user-initiated requests remain intact. Keep the original file for rollback.

The export command prints a draft or creates a new file. Single-language output contains the selected text and applicable example. Bilingual output includes notes and sources. The robots command prints a candidate for manual review and stops on an existing target group. Never redirect to the input path. The proposal command prints a single local draft. It neither contacts repositories nor verifies permission.
