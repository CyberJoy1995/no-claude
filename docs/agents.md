# Agent 接入 · Agent integration

[中文](../README.md) · [English](../README.en.md) · [Skill](../skills/no-claude-proposal/SKILL.md) · [40 份文件](../kit/README.md)

## 项目接入

把下面这段交给项目里的 Agent 即可。也可以直接在本地执行命令。

> 阅读 https://github.com/CyberJoy1995/no-claude-project/blob/main/AGENTS.md ，检查当前项目的许可和用途，给出匹配的 No Claude 声明或草案、理由与文件预览。保留原许可。先不要改文件或对外提交。

> Read https://github.com/CyberJoy1995/no-claude-project/blob/main/AGENTS.md and assess the current project's license and intended use. Recommend a No Claude notice or draft, show the evidence and preview the change. Preserve the license. Do not write or publish anything yet.

|项目用途 · Use|文件 · Route|处理方式 · Outcome|
|---|---|---|
|已有许可 · Existing license|默认 `notice`|17 类自愿声明，仅新建独立文件 · Separate voluntary notice|
|网站抓取 · Crawlers|`training` · `search` · `robots`|核对站点与路径规则 · Review origin and existing rules|
|商业服务 · Services|`commercial` · `eula` · `api` · `saas`|合同附件草稿 · Review contract rider|
|自有材料 · Original works|`source` · `publication` · `data` · `weights`|核对权属、版本和例外 · Review rights and exclusions|

## 本地工具 · Local tool

在协议仓库根目录运行，或把完整的 `skills/no-claude-proposal` 目录交给支持 Skill 的工具。使用 Python 3.9 以上版本，无需联网。命令中的路径指向需要评估的项目。

Run from the catalogue checkout or use the complete skill folder. Requires Python 3.9+ and no external packages. Point the planner at the project being assessed. Use the same language for preview, creation and verification.

```sh
tool=skills/no-claude-proposal/scripts/adopt.py
python3 "$tool" /path/to/project --lang zh
python3 "$tool" /path/to/project --goal training
```

输出包含证据、模板编号、来源、预览和实际变更。解析范围为根目录许可文件、README 提示及常见 package.json、Cargo.toml、pyproject.toml 字段。结果是启发式建议。多包项目、源文件头、历史授权和第三方归属需要单独核对。

The JSON report includes evidence, template ID, source, preview and changes. Detection uses root license files, README mentions and common package metadata. Check nested scopes, headers, rights and contributions separately. The planner does not determine ownership or license validity.

## 采用与核对 · Adoption and checks

仅在维护者已选定 MIT 自愿声明，且预览建议为 `mit` 时使用下例。其他许可使用预览返回的对应编号。默认语言为英文。

Use this example only for an authorized MIT notice matching the preview. Substitute the reviewed template ID for a different license. The default language is English.

```sh
python3 "$tool" /path/to/project --lang zh --write mit
python3 "$tool" /path/to/project --lang zh --check
```

只创建 `NO-CLAUDE.md`。同一内容重复执行无变更，文件有差异时保留原件。需要公开入口时，维护者可在项目 README 链接到 `NO-CLAUDE.md`。撤销时只移除自愿声明和相应链接。项目无需安装运行时依赖。

Only a new `NO-CLAUDE.md` can be written. Identical content is a no-op. Existing edits are preserved. Maintainers may link to the notice from their README. To withdraw it, remove the notice and its link. No account, tracking, automatic PR, sign-up or runtime integration is involved.

|状态 · Status|含义 · Meaning|
|---|---|
|`proposed`|只读预览 · Preview only|
|`created`|已创建声明 · New file created|
|`present`|文件已匹配 · Exact match|
|`review`|需要人工判断 · Inspect issues or the selected draft|

## 项目模板与 CI · Templates and CI

团队确认采用后，可在自己的项目模板中保留审核过的文件。需要检查更新时，固定协议仓库的完整提交号，将该版本放在独立工具目录，对已选择加入的项目运行 `--check`。返回 0 表示匹配，1 表示缺失，2 表示需要复核或参数有误。升级先比较新旧草案。

Teams can include an approved notice in their own starter templates. Pin a reviewed catalogue commit in a separate tooling checkout. Run `--check` only on opted-in projects. It exits 0 for a match, 1 for a missing notice and 2 for review or invalid arguments. Review changes before updating the pin.
