# Cloudflare 内容信号 / Content Signals

No Claude Project · signals · 0.1 · 2026-12-21 · 讨论稿 / Draft

**网站实施指引 / Web guidance**　适用于使用 Content-Signal 的站点。

## 使用说明 / Before use

先确认 CDN 管理的 robots.txt 是否已有全局限制。仅将下方扩展作为附加信号，检查线上最终内容。

仅在有管理权限的网站评估配置。测试后再启用，保留原配置以便回滚。

Test only on origins you administer. Keep existing rules for rollback.

不得覆盖第三方权利、既有授权或强制性法律规定。商业采用前请由适用法域的法律顾问复核。

Check existing grants, third-party rights and mandatory law with qualified local counsel before adoption. This draft has not been legally reviewed.

## 中文文本

本组向 ClaudeBot 表达拒绝训练。不要改成通配符或额外设置 ai-input=no，以免扩大范围。无证据表明所有客户端解析这一扩展。

## English text

Express a training preference in the named group only. Do not assume support or add universal inference restrictions.

## 配置示例 / Example

```text
User-agent: ClaudeBot
Disallow: /
Content-Signal: ai-train=no
```

## 参考资料 / References

- <https://contentsignals.org/>
- <https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler>
