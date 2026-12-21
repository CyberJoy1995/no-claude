import json

from kit import ROOT, add, items, law, mitnc, notice, official, policy, rep, terms

notice(
    "mit",
    "MIT",
    "https://opensource.org/license/mit",
    "保留版权与许可通知，不在 MIT 正文末尾附加主体排除。",
)
notice(
    "bsd-2",
    "BSD-2-Clause",
    "https://opensource.org/license/BSD-2-Clause",
    "源码和二进制再分发分别保留要求的版权、条款和免责声明。",
)
notice(
    "bsd-3",
    "BSD-3-Clause",
    "https://opensource.org/license/bsd-3-clause",
    "保留第三条关于不得借名称背书的要求，勿把贡献者列为联署人。",
)
notice(
    "apache-2",
    "Apache-2.0",
    "https://www.apache.org/licenses/LICENSE-2.0",
    "保留 LICENSE、适用的 NOTICE、已有归属及修改说明。不要改动原专利授权或把倡议当成 NOTICE 的强制内容。",
)
notice(
    "mpl-2",
    "MPL-2.0",
    "https://www.mozilla.org/en-US/MPL/2.0/",
    "按文件识别受覆盖源码。遵守第 3.1 条，不改变接收人对该源码的权利。",
)
notice(
    "gpl-3",
    "GPL-3.0",
    "https://www.gnu.org/licenses/gpl-3.0.html",
    "检查第 7、10 条。不得将抵制写成行使 GPL 权利的附加条件。",
)
notice(
    "agpl-3",
    "AGPL-3.0",
    "https://www.gnu.org/licenses/agpl-3.0.html",
    "核查第 13 条的网络交互场景。适用时仍需提供相应源码，不可按访问者身份撤销该权利。",
)
notice(
    "lgpl-3",
    "LGPL-3.0",
    "https://www.gnu.org/licenses/lgpl-3.0.html",
    "区分库和应用，保留 LGPL 涉及的重链接、替换及调试修改的权利。",
)
for key, label, note in [
    ("by", "BY", "保留署名、来源、许可链接和修改说明。"),
    ("by-sa", "BY-SA", "核对改编内容的相同方式共享要求。"),
    ("by-nd", "BY-ND", "另页刊登，切勿把它混入改编后的作品对外分享。"),
    ("by-nc", "BY-NC", "商业性质按实际使用判断，不能把公司身份直接等同于商业使用。"),
    ("by-nc-sa", "BY-NC-SA", "保留非商业范围及相同方式共享要求。"),
    ("by-nc-nd", "BY-NC-ND", "保留非商业和禁止演绎限制，不将新声明嵌入改编作品。"),
]:
    notice(
        "cc-" + key,
        "CC " + label + " 4.0",
        "https://creativecommons.org/licenses/" + key + "/4.0/",
        note + "不更改 CC 名称、标记和授权条件。",
        "本作品",
        "this work",
    )
notice(
    "cc0",
    "CC0 1.0",
    "https://creativecommons.org/publicdomain/zero/1.0/",
    "公共领域贡献不能靠该声明恢复排他权。",
    "本公开材料",
    "this public material",
)
notice(
    "odbl",
    "ODbL 1.0",
    "https://opendatacommons.org/licenses/odbl/1-0/index.html",
    "核对第 4 条的数据库共享和限制要求，另查单条记录的权利。",
    "本数据库",
    "this database",
)
notice(
    "odc-by",
    "ODC-By 1.0",
    "https://opendatacommons.org/licenses/by/",
    "保留数据库归属，分别评估数据项及数据库权利。",
    "本数据库",
    "this database",
)
terms(
    "assets",
    "source",
    "软件源码与发行包",
    "Source code and releases",
    "仅含清单所列自有源文件、编译产物和补丁。第三方依赖及其通知继续适用原许可。",
    "Only listed original sources, binaries and patches are covered. Dependencies retain their terms and notices.",
    "核对每位贡献者的再许可权限。另列第三方组件和排除路径，从明确版本开始适用。",
    mitnc,
    True,
)
terms(
    "assets",
    "publication",
    "文章、论文与文档",
    "Publications and documentation",
    "仅涵盖清单所列原创文字、图表和补充材料，不独占研究事实、思想、引用或法定研究例外。",
    "Only listed original text, figures and supplements are covered. Facts, ideas, quotations and research exceptions remain unaffected.",
    "确认作者、共同作者及出版合同。列出 DOI、版次及图表排除项。",
    law,
    True,
)
terms(
    "assets",
    "media",
    "图片、音视频与设计作品",
    "Creative media",
    "标的限于列明的自有原件及授权版本，不包括单独许可的音乐、肖像、商标、字体和素材。",
    "Only identified original assets and authorized versions are covered. Separately licensed music, likenesses, marks, fonts and stock are excluded.",
    "按素材编号列明版本、表演者和素材授权。导出文件与源文件分开列明。",
    "https://creativecommons.org/faq/",
    True,
)
terms(
    "assets",
    "data",
    "数据集与数据库",
    "Datasets and databases",
    "限于权利人控制的选择、编排、标注、记录及数据库权。不得据此推定个人信息处理依据或事实所有权。",
    "Scope is limited to controlled selection, arrangement, labels, records and database rights. No data protection basis or ownership of facts is implied.",
    "附字段、版本、来源与排除清单。逐项核对个人信息、数据库与内容权利。",
    law,
    True,
)
terms(
    "assets",
    "weights",
    "模型权重与适配器",
    "Model weights and adapters",
    "涵盖列明且有权授权的权重、适配器和检查点。基础模型和训练数据另行核查。受限主体不得为自己通过输出抽取模型能力。",
    "Listed licensable weights, adapters and checkpoints only. Check base models and data separately. Restricted parties may not extract capabilities through outputs for themselves.",
    "列出模型卡、校验值及基础模型许可。输出抽取约束需要另行纳入服务合同。",
    "https://huggingface.co/docs/hub/model-cards",
    True,
)
terms(
    "assets",
    "benchmarks",
    "基准测试与研究题库",
    "Benchmarks and research tasks",
    "范围限于自有题目、评分代码和参考答案。独立的复现实验、发表得分及方法讨论不受本条新增限制。",
    "Only original questions, scoring code and keys. No new restriction on independent replication, publishing scores or discussing methods.",
    "区分公开样例、保留测试集及第三方题库。",
    policy,
    True,
)
terms(
    "assets",
    "prompts",
    "提示词与智能体技能",
    "Prompts and agent skills",
    "仅含列明的原创提示文本、示例和工作流表达，不限制通用方法、技能调用或独立实现。",
    "Only listed original prompt text, examples and workflow expression. Methods, skill invocation and independent implementation remain free.",
    "在包说明中列明适用文件。授权文本与模型执行指令分离。",
    mitnc,
    True,
)
for k, n, en, z, e, how in [
    (
        "commercial",
        "商业产品主合同附件",
        "Commercial product rider",
        "涵盖订单列明的产品、交付件和授权试用材料。相对方仅就明知为受限主体采购自用语料的转供行为承担本附件下的转供责任。",
        "Covers ordered products, deliverables and trial materials. The counterparty is responsible under this rider for onward supply only where knowingly procuring a corpus for restricted parties’ own use.",
        "附于订单或 MSA，列明双方实体、授权代表、交付日期和优先顺序。",
    ),
    (
        "eula",
        "闭源软件终端用户许可附件",
        "Proprietary software EULA rider",
        "仅涉及专有二进制、安装包及附带的专有样例。不可排除的互操作性、反向工程及消费者权利不受影响。",
        "Covers proprietary binaries, installers and bundled proprietary samples. Mandatory interoperability, reverse engineering and consumer rights remain unaffected.",
        "在取得同意前展示完整条款。单列开源组件，保留同意记录和旧版本。",
    ),
    (
        "saas",
        "SaaS 服务条款附件",
        "SaaS terms rider",
        "仅含服务方有权控制的界面、模板与服务资料，不取得客户输入、私有数据或输出的所有权。违规时可按主合同暂停相关访问，保护其他租户。",
        "Covers controlled interfaces, templates and service materials only. Customer inputs, private data and outputs are not assigned. Suspension is limited under the main terms to affected access.",
        "列出服务、租户、订购计划及数据处理附件。核对备份、日志、分包商和数据删除周期。",
    ),
    (
        "api",
        "API 与模型输出附件",
        "API and output rider",
        "适用端点、返回字段和有权控制的输出以清单为准。受限主体不得为自身批量查询、回放、抽取、建立师生训练对或蒸馏替代模型。正常用户调用不受影响。",
        "Only listed endpoints, fields and controlled outputs are covered. No bulk querying, replay, extraction, teacher–student pair creation or substitute model distillation by restricted parties for themselves. Ordinary user calls remain unaffected.",
        "管理台确认版本。列出端点及输出样例，授权调用与服务方二次利用分开记录。",
    ),
    (
        "supplier",
        "供应商与受托处理附件",
        "Vendor processing rider",
        "受托方仅依书面指示处理列明的委托材料。不得明知而将其转供受限主体自用。应对获准分包方施加等效限制，并在终止后提供删除记录。",
        "The vendor processes listed entrusted material only on documented instructions, must not knowingly supply it for restricted parties’ own use, must bind authorized subprocessors equivalently and must document deletion at termination.",
        "附供应商及分包商清单。核对安全、法定留存及数据处理合同，不能替代完整的数据处理协议。",
    ),
    (
        "website",
        "网站与内容访问条款",
        "Website access rider",
        "仅适用于清单所列站点、路径、订阅源和可下载材料。受限主体不得为自身批量镜像或通过第三方代采。保留独立用户的主动访问。",
        "Only listed sites, paths, feeds and downloads are covered. Restricted parties may not mirror or commission bulk harvesting for themselves. Independent user retrieval remains available.",
        "列明域名和路径。对需依合同约束的访问取得明确接受，结合 robots.txt 及必要的访问控制。",
    ),
    (
        "private",
        "私有仓库与保密交付附件",
        "Private repository rider",
        "适用私有分支、工单、构建日志及审阅包。不得为受限主体自用而建立镜像。工具选择不免除既有保密和访问控制义务。",
        "Covers private branches, tickets, build logs and review bundles. No mirrors for restricted parties’ own use. Tool choice does not waive existing confidentiality and access controls.",
        "与保密协议及访问名单一同核对。保留原有数据分级策略，不向公开页面放置私有路径。",
    ),
]:
    terms("services", k, n, en, z, e, how, official if k == "website" else policy)


def web(k, name, en, why, how, z, e, ex, refs):
    add("web", k, name, en, why, how, z, e, refs, "网站实施指引 / Web guidance", ex)


robots = (ROOT / "kit/web/robots.txt").read_text(encoding="utf-8")
web(
    "robots",
    "定向拒绝训练与搜索抓取",
    "Robots Exclusion Protocol",
    "自管网站推荐起点。只限制两种后台代理。",
    "逐个协议、主机与端口检查根路径 /robots.txt。合并而非覆盖。检查重复代理组及更具体的 Allow 规则。发布后确认匿名 GET 为 200、纯文本、UTF-8，保留站点地图和其他代理规则。GitHub 仓库内的同名文件不能管辖 github.com。",
    "本站拒绝 ClaudeBot 用于训练采集和 Claude-SearchBot 用于搜索索引的访问。保留 Claude-User、Claude-Agent 原有用户请求路径。搜索可见性可能降低。该偏好不验证身份，不撤回历史副本，也不控制其他渠道取得的内容。",
    "Merge at each origin. Decline training collection and search indexing by the named bots. Preserve existing user-initiated access. Search visibility may fall. This is a preference, not authentication, deletion or control over other sources.",
    robots,
    [rep, official],
)
web(
    "training",
    "仅拒绝训练抓取",
    "Training crawler only",
    "希望继续出现在 Claude 搜索中的站点。",
    "单独采用此档。先检查 ClaudeBot 已有规则及 CDN 自动注入项，再读回根目录文件。",
    "本站不接受 ClaudeBot 为模型开发采集内容。搜索和用户请求沿用原规则。此配置不阻止从其他来源获取资料。",
    "Decline ClaudeBot collection for model development. Leave search and user traffic unchanged. Other sources are outside this signal.",
    "User-agent: ClaudeBot\nDisallow: /",
    [official, rep],
)
web(
    "search",
    "仅拒绝搜索索引",
    "Search indexing only",
    "适用于单独控制搜索索引的域名。",
    "在相应域名合并规则并检查访问日志。若同时反对训练须另加 ClaudeBot 规则。",
    "本站拒绝 Claude-SearchBot 为优化搜索而索引本站。此段不限制 Claude-User 主动检索，也未单独拒绝训练。",
    "Decline indexing by Claude-SearchBot. This rule alone does not block training or user retrieval.",
    "User-agent: Claude-SearchBot\nDisallow: /",
    [official, rep],
)
web(
    "aipref",
    "IETF AI 使用偏好草案",
    "AI Preferences draft",
    "可选的机器可读补充。语法仍在演进。",
    "使用下方 ClaudeBot 组替换同名组并复核路径。不要向所有访问者统一发送拒绝训练的响应头。",
    "本站明确拒绝 ClaudeBot 抓取和训练。Anthropic 表示点名 ClaudeBot 的规则优先于通用偏好。不要推定对方实现了每个草案字段。",
    "A named ClaudeBot rule takes precedence over the general preference according to Anthropic. Do not assume full draft support.",
    "User-agent: ClaudeBot\nDisallow: /\nContent-Usage: train-ai=n",
    ["https://datatracker.ietf.org/doc/html/draft-ietf-aipref-attach", official],
)
web(
    "signals",
    "Cloudflare 内容信号",
    "Content Signals",
    "适用于使用 Content-Signal 的站点。",
    "先确认 CDN 管理的 robots.txt 是否已有全局限制。仅将下方扩展作为附加信号，检查线上最终内容。",
    "本组向 ClaudeBot 表达拒绝训练。不要改成通配符或额外设置 ai-input=no，以免扩大范围。无证据表明所有客户端解析这一扩展。",
    "Express a training preference in the named group only. Do not assume support or add universal inference restrictions.",
    "User-agent: ClaudeBot\nDisallow: /\nContent-Signal: ai-train=no",
    ["https://contentsignals.org/", official],
)
web(
    "tdmrep",
    "文本与数据挖掘权利保留",
    "TDM Reservation Protocol",
    "TDMRep 的 0 或 1 不能单独表达仅排除一家公司的要求。",
    "默认发布下方定向文字并配合点名的抓取规则。不要全站发送 tdm-reservation: 1。只有确需向所有人保留挖掘权时才另行评估 TDMRep 及政策地址。",
    "在权利人有权保留且法律允许的范围内，针对 Anthropic, PBC、其控制、受其控制或与其受共同控制的实体及其受托方为其自身开展的挖掘，权利人明确保留文本和数据挖掘权。独立用户主动调用工具不在此请求之列。法定例外及已有授权不受影响。",
    "To the extent permitted, rights are reserved for text and data mining for the own purposes of Anthropic, PBC, entities controlling, controlled by or under common control with it and agents acting for them. Independent user requests, statutory exceptions and existing grants are unaffected.",
    "",
    ["https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240202/", law],
)
web(
    "rsl",
    "RSL 许可发现",
    "Really Simple Licensing 1.0",
    "适用于已发布自定义许可全文的站点。",
    "替换示例域名及路径，把 XML 放在公开地址，校验 XML 和许可正文后再发布首行发现记录。下方为两个不同文件。",
    "通过标准许可链接给出对 Anthropic 自用的限制。读取方仍需解释链接正文。不要用全局 ai-train 禁令替代主体限定。引用链接不能证明接受条款。",
    "Publish a stable human-readable license at the standard URL. The link alone neither enforces a company-specific rule nor proves assent. Do not issue a global usage prohibition.",
    """# robots.txt
License: https://example.org/license.xml

<!-- license.xml -->
<rsl xmlns="https://rslstandard.org/rsl">
  <content url="/">
    <license>
      <standard>https://example.org/terms/0.1</standard>
    </license>
  </content>
</rsl>""",
    [
        "https://rslstandard.org/rsl/latest/",
        "https://rslstandard.org/guide/ai-preferences",
    ],
)
web(
    "access",
    "网关访问控制",
    "Gateway access policy",
    "需要主动拒绝已识别的后台爬虫时。",
    "下方为伪代码。先以观察模式核对已验证的机器人身份标签和误报，再启用拒绝。验证正常浏览器、主动调用、其他爬虫及 robots.txt 未受影响。误拦时回滚本规则。",
    "仅对经核验为 ClaudeBot 或 Claude-SearchBot 的后台请求返回 403。用户发起的 Claude-User 与 Claude-Agent 按既有权限处理。User-Agent 可伪造，禁止据此放宽访问。敏感资源仍须身份认证。",
    "Reject verified background bots only. Preserve normal authorization for user requests. User-Agent alone is spoofable. Never grant access based on it.",
    """IF path != "/robots.txt"
   AND verified_bot IN {"ClaudeBot", "Claude-SearchBot"}
THEN deny 403
ELSE continue_existing_controls""",
    [
        rep,
        official,
        "https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf",
    ],
)
web(
    "meta",
    "搜索引擎元标签与响应头",
    "Robots meta and X-Robots-Tag",
    "适用于网页、PDF 和图片的发布审核。",
    "检查页面源代码和响应头。仅为限制 Anthropic 时，不要全站设置 noindex、nosnippet 或 nofollow。",
    "本站保留普通搜索引擎的索引策略。针对 Anthropic 的偏好在站点根目录点名声明。网页元标签不能保证控制 Claude 训练，对禁止抓取的页面爬虫可能也无法读取标签。",
    "Leave general indexing intact. Use the named robots rules for Anthropic. Indexing controls alone do not guarantee training exclusion. A disallowed page may not be fetched to read its metadata.",
    robots,
    [
        "https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag",
        official,
    ],
)
(ROOT / "kit/index.json").write_text(
    json.dumps(
        {"version": "0.1", "status": "draft", "documents": items},
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)
index = "# No Claude Project · 0.1\n\n每份文件均含中英文。自愿声明不改变现行许可。独立许可仅供权利人评估新作品。合同附件须有效纳入合同。网站规则只作用于相应渠道。所有文稿均待法律复核。\n\n"
for group, label in [
    ("services", "商业合同 / Commercial riders"),
    ("assets", "独立许可 / Restricted licenses"),
    ("licenses", "保留现行许可的声明 / Voluntary notices"),
    ("web", "网站与抓取 / Web access"),
]:
    index += "## " + label + "\n\n"
    for x in items:
        if x["group"] == group:
            index += f"- [{x['name']} · {x['en']}]({x['path'][4:]})\n"
index += "\n[机器可读目录](index.json) · [robots.txt 合并片段](web/robots.txt)\n"
(ROOT / "kit/README.md").write_text(index, encoding="utf-8")
print(len(items), "standalone drafts")
