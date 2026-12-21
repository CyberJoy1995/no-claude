# 仅拒绝训练抓取 / Training crawler only

No Claude Project · training · 0.1 · 2026-12-21 · 讨论稿 / Draft

**网站实施指引 / Web guidance**　希望继续出现在 Claude 搜索中的站点。

## 使用说明 / Before use

单独采用此档。先检查 ClaudeBot 已有规则及 CDN 自动注入项，再读回根目录文件。

仅在有管理权限的网站评估配置。测试后再启用，保留原配置以便回滚。

Test only on origins you administer. Keep existing rules for rollback.

不得覆盖第三方权利、既有授权或强制性法律规定。商业采用前请由适用法域的法律顾问复核。

Check existing grants, third-party rights and mandatory law with qualified local counsel before adoption. This draft has not been legally reviewed.

## 中文文本

本站不接受 ClaudeBot 为模型开发采集内容。搜索和用户请求沿用原规则。此配置不阻止从其他来源获取资料。

## English text

Decline ClaudeBot collection for model development. Leave search and user traffic unchanged. Other sources are outside this signal.

## 配置示例 / Example

```text
User-agent: ClaudeBot
Disallow: /
```

## 参考资料 / References

- <https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler>
- <https://www.rfc-editor.org/rfc/rfc9309.html>
