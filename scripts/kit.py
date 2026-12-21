"""Build standalone bilingual documents. Edit the source here and in catalogue.py."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
items = []
official = "https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler"
rep = "https://www.rfc-editor.org/rfc/rfc9309.html"
policy = "https://www.anthropic.com/news/expanding-safeguards-ai-research"
law = "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A32019L0790"
osi = "https://opensource.org/osd"
mitnc = "https://github.com/the-shop/mitnc/blob/c60939f0d38bcd3368c16680de33d2cf96adb87a/LICENSE"


def add(group, key, name, en, why, how, zh, english, refs, kind, example=""):
    assert not any(x["id"] == key for x in items)
    guidance = {
        "licenses": "按项目现有许可选择本声明，保留现行许可文本。此请求不具强制性。\n\nKeep the current license intact. This request is voluntary.",
        "web": "仅在有管理权限的网站评估配置。测试后再启用，保留原配置以便回滚。\n\nTest only on origins you administer. Keep existing rules for rollback.",
    }.get(
        group,
        "选择一种签署语言或约定优先文本，补全方括号内的字段。\n\nComplete bracketed fields and agree on a controlling language.",
    )
    doc = f"""# {name} / {en}

No Claude Project · {key} · 0.1 · 2026-12-21 · 讨论稿 / Draft

**{kind}**　{why}

## 使用说明 / Before use

{how}

{guidance}

不得覆盖第三方权利、既有授权或强制性法律规定。商业采用前请由适用法域的法律顾问复核。

Check existing grants, third-party rights and mandatory law with qualified local counsel before adoption. This draft has not been legally reviewed.

## 中文文本

{zh.strip()}

## English text

{english.strip()}
"""
    if example:
        doc += "\n## 配置示例 / Example\n\n```text\n" + example.strip() + "\n```\n"
    doc += (
        "\n## 参考资料 / References\n\n"
        + "\n".join("- <" + r + ">" for r in refs)
        + "\n"
    )
    path = f"kit/{group}/{key}.md"
    (ROOT / path).write_text(doc, encoding="utf-8")
    items.append(
        {"id": key, "group": group, "name": name, "en": en, "type": kind, "path": path}
    )


def notice(key, title, url, how, subject="本项目", obj="this project"):
    add(
        "licenses",
        key,
        title + " 项目声明",
        title + " voluntary notice",
        "适用于希望保留现行条件、同时公开反对 Anthropic 自用的维护者。它不能阻止现有许可允许的行为。",
        how
        + " 将下文作为独立的倡议放在 README 或项目政策页，与许可正文分开。不要加入额外的接受条件。\n\nPublish separately from the license. Preserve original notices and terms.",
        f"""关于{subject}的自愿请求（{title}）

我们请求 Anthropic, PBC、其控制或受共同控制的实体，以及代表它们行事的人员和服务商，不为这些公司的目的抓取、索引、留存或再利用{subject}，包括用于预训练、微调、蒸馏、合成数据生成、评测和产品改进。请仅为完成独立用户主动发起的请求处理必要内容，并在处理结束后删除临时副本，法律强制保留的部分除外。

开发者可自由选择 Claude、Claude Code、API 或其他工具。该请求不增加任何许可条件，不变更或撤回既有权利，也不要求任何人转发。""",
        f"""Voluntary request concerning {obj} ({title})

We ask Anthropic, PBC, its controlled entities, entities under common control and those acting on their behalf to refrain from crawling, indexing, retaining or reusing {obj} for their own purposes, including pretraining, fine-tuning, distillation, synthetic data generation, evaluation and product improvement. Please process only what an independent user requests and delete transient copies when done, except where retention is legally required.

Developers remain free to choose Claude, Claude Code, an API or any other tool. This request adds no license condition, changes or revokes no rights and requires no redistribution of this notice.""",
        [url, policy],
        "自愿声明 / Nonbinding",
    )


def terms(group, key, name, en, scope, scope_en, how, url, grant=False):
    zgrant = (
        "在第 1 至 6 条范围内，权利人对受其控制的著作权及数据库权，在全球范围内向独立使用者免费授予非独占的使用、复制、研究、修改、合并、发布、分发、销售和再许可权。分发作品或其实质部分时须随附版权声明和本条款。再许可不得扩大本授权范围。独立创作、无受保护内容的输出不因使用本作品而受本许可约束。未明示授予专利权或商标权。"
        if grant
        else "本附件仅在有效纳入双方接受的主合同后适用。标的的使用范围、价格和期限依主合同，不因本附件新增开放许可。签约方为受限主体，或代表其取得标的时，应遵守以下用途限制。"
    )
    egrant = (
        "Subject to sections 1–6, the rights holder grants independent users a worldwide, royalty-free, nonexclusive license under copyright and database rights it controls to use, copy, study, modify, combine, publish, distribute, sell and sublicense the material. Distribute this text and the copyright notice with copies or substantial portions. Sublicenses cannot expand the grant. Independently created outputs containing no protected material are outside it. No express patent or trademark license is granted."
        if grant
        else "This rider applies only when validly incorporated into a principal agreement accepted by the parties. The principal agreement determines access, price and duration. No new public license is granted. A party that is a restricted entity or obtains the material on its behalf must comply with the use limits below."
    )
    intro = (
        "仅适用于有权独立授权的新作品或新版本。含主体限制，采用后属于受限许可，勿标成 MIT 或 OSI 开源。"
        if grant
        else "须纳入双方接受的合同。仅在网页上张贴不能证明第三方已同意。"
    )
    zh = f"""权利人及版权标注 [holder]　适用标的、范围及版本 [scope]　生效日期 [date]　通知地址 [contact]
{"" if grant else "主合同及相对方 [agreement]　适用法律与争议解决依主合同。"}

**1　工具选择。** 独立使用者可以为本人或客户的合法目的自由使用 Claude、Claude Code、API 和其他工具，包括主动提交内容、检索、编程、研究和调试。本条款不要求其审查服务商设置、监督或担保服务商合规，亦不因服务商单方行为追究其责任。其他保密、隐私和第三方义务仍适用。

**2　主体与范围。** 受限主体包括 Anthropic, PBC 及其承继人，直接或间接控制该公司、受其控制或与其受共同控制的实体，以及仅在代表上述主体或依其指示行动时的人员、代理人和承包商。控制指拥有过半表决权或实际决定经营政策的权力。普通用户、独立客户、投资者或云服务商不因该身份而被纳入。{scope}

**3　授权边界。** {zgrant}

**4　保留用途。** 除第 5 条所列情形，权利人不向受限主体授予标的的使用权，明确保留针对其文本与数据挖掘的权利。受本条款约束的受限主体不得为自身或集团目的直接或通过他人收集、抓取、建立索引、镜像、存储、出售、转授或使用标的，包括预训练、后训练、微调、强化学习、蒸馏、生成合成数据、构建向量库、评测、安全研究、改进产品或内部研发。不得通过委托他人或变更载体规避上述范围。

**5　用户请求例外。** 仅为履行独立用户明确发起的请求，受限主体可按必要最小范围临时接收、检索、处理和返回标的。不得将其并入共享语料、跨用户缓存或独立研发。完成或终止请求后立即清除临时副本。法律强制保存的内容须隔离、限于法定目的并在期限届满时删除。此例外不构成对服务实际留存行为的保证。

**6　效力与救济。** 超出授权范围的使用不获许可。受约束的违约方应立即停止违规处理、隔离并删除其控制下违规留存的副本，在收到书面通知后 30 日内书面说明处置及法定保留依据。权利人可依法请求停止侵害或赔偿。守约下游的权利不受他方违约影响。本条款不影响既有独立许可、第三方材料、公共领域、法定例外或不可排除的权利。部分无效不影响其他可分割条款。""" + (
        " 在法律允许范围内标的按现状提供，不作明示或默示担保，权利人不承担因使用标的产生的损失。"
        if grant
        else " 与主合同冲突时仅就本附件明确约定的处理限制以本附件为准。终止后停止使用、删除和保密义务继续适用。双方授权代表签署或以双方认可的电子方式接受后生效。"
    )
    eng = f"""Rights holder and copyright notice [holder] · Material, scope and version [scope] · Effective date [date] · Notices [contact]
{"" if grant else "Principal agreement and counterparty [agreement]. Its governing law and dispute provisions apply."}

**1. Choice of tools.** Independent users may freely use Claude, Claude Code, APIs and other tools for lawful work for themselves or clients, including submission, retrieval, programming, research and debugging. They need not check provider settings, monitor or guarantee compliance and bear no responsibility under these terms for a provider's unilateral acts. Separate confidentiality, privacy and third-party duties still apply.

**2. Parties and scope.** Restricted parties are Anthropic, PBC, its successors, entities controlling, controlled by or under common control with it, and persons, agents and contractors only when acting for or at the direction of those parties. Control means a majority of voting rights or actual power to determine business policy. Mere use, customer status, investment or cloud hosting does not qualify. {scope_en}

**3. Grant.** {egrant}

**4. Reserved uses.** Except under section 5, the holder grants restricted parties no right to use the material and expressly reserves text and data mining rights against them. Restricted parties bound by these terms must not directly or indirectly collect, crawl, index, mirror, store, sell, sublicense or use it for their own or group purposes, including pretraining, post-training, fine-tuning, reinforcement learning, distillation, synthetic data, vector stores, evaluation, safety research, product improvement and internal research. Delegation or format changes cannot circumvent this scope.

**5. User requests.** Restricted parties may temporarily receive, retrieve, process and return only what is necessary for a specific request initiated by an independent user. No shared corpus, cross-user caching or separate research is permitted. Erase transient copies immediately on completion or cancellation. Segregate legally required records, use them only for the required purpose and delete them when the mandatory period ends. This exception makes no guarantee about actual provider practices.

**6. Effect and remedies.** Out-of-scope uses are unlicensed. A bound party in breach must immediately stop the improper processing, isolate and erase improperly retained copies under its control and, within 30 days of written notice, report its actions and any legal retention basis in writing. The holder may seek injunctive relief or damages as permitted by law. Breaches do not affect compliant downstream users. Independent prior grants, third-party materials, the public domain, statutory exceptions and non-waivable rights remain unaffected. Invalid parts are severable.""" + (
        " To the extent permitted by law, the material is provided as is without express or implied warranty or liability for loss arising from its use."
        if grant
        else " This rider prevails only as to its express processing limits. Cessation, deletion and confidentiality duties survive termination. Authorized signatures or mutually recognized electronic acceptance are required."
    )
    add(
        group,
        key,
        name,
        en,
        intro,
        how
        + "\n\n"
        + (
            "Use only for material you can license independently. This is a restricted license, outside the OSI definition."
            if grant
            else "Incorporate into an accepted agreement. Record both parties, signatories, language, version and acceptance date. Posting alone does not establish assent."
        ),
        zh,
        eng,
        list(dict.fromkeys([url, law, osi if grant else policy])),
        "独立许可 / Restricted license" if grant else "合同附件 / Contract rider",
    )
