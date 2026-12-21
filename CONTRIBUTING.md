# 参与 / Contribute

欢迎贡献真实案例、翻译和勘误。引用原始条款、版本和公开链接。请勿提交客户数据、未经许可的签名、合同原件、密钥或个人联系方式。

- 修改协议模板时，在 `scripts/kit.py` 改共用条款，在 `scripts/catalogue.py` 改独立适用范围。运行 `python3 scripts/catalogue.py`。说明会影响哪些主体、资产、旧版本、例外和现有许可。
- 翻译倡议时，在 `translations/statement.json` 和 `translations/notices.tsv` 同步补充语言标签和译文，再运行 `python3 scripts/languages.py`。同时核对生成的 `notices/` 和 `NO-CLAUDE.md`。不要把倡议译稿标为正式法律译本。
- 提交前运行 `python3 scripts/check.py`。在提案中标注译者或审校者愿意公开的身份、来源和仍有疑问的用词。不要替别人声明支持。
- 邀请其他项目参与时，遵循各自的贡献规则及 [GitHub 可接受使用政策](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)。不批量投递，不把推广或自动执行要求嵌进第三方项目。

## English

We welcome corrections, real-world cases and translations. Include public primary sources and remove confidential or identifying information. Never submit signatures for someone else.

Edit shared terms in `scripts/kit.py` and document-specific language in `scripts/catalogue.py`. Regenerate with `python3 scripts/catalogue.py`. For translations, update both files in `translations` named above and run `python3 scripts/languages.py`. Check the generated standalone notices and the bilingual file. Describe the effect on prior versions, users and rights. Run `python3 scripts/check.py` and identify any wording that still needs review. Follow the receiving project's invitation and contribution rules. Do not send mass proposals.
