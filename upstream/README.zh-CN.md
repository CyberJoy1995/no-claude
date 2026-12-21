# MIT + NO CLAUDE · 中文对照

[英文项目说明](README.md) · [英文许可证](LICENSE) · [上游版本 c60939f](https://github.com/the-shop/mitnc/tree/c60939f0d38bcd3368c16680de33d2cf96adb87a)

以下按上游原文整理，中文译文仅供阅读。仓库的授权条款以英文 LICENSE 为准。

## 为什么发起这个项目

2026 年 12 月 18 日，Anthropic [宣布](https://www.anthropic.com/news/expanding-safeguards-ai-research)将从下一代 Opus 开始，限制外部用户借助该模型开展大语言模型预训练研究。项目作者在 README 中质疑，既然 Anthropic 保留了内部研究能力，却限制外部研究者使用同类能力，外部研究者为什么还要无偿向它提供代码、研究成果、基准测试和文章？

作者据此改写了 MIT 许可证，把 Anthropic 及下文定义的相关方排除在授权范围之外。README 将这份许可证归为“源码可用”，因为针对特定组织的限制与 OSI 的开源定义第 5 条不符。

## 阅读时容易混淆的三件事

| 场景 | 原文怎么写 | 条款 |
| --- | --- | --- |
| 将作品放在公开的 GitHub 仓库 | 单纯公开托管或发布不构成违反该款。 | 2(c) |
| 独立开发者为自己的项目选择工具 | 条文保留了独立选用工具的空间，前提是用途与 Anthropic 无关。这也没有授权 Anthropic 留存或训练。 | 2(a)(iii)、2(c) |
| 把作品改写后再发布，或发布由它训练出的权重 | 第 2 条的限制继续适用。 | 1 |

## MITNC-1.0 逐条对照

每段译文下方均可展开对应的英文原文。

### 授权范围

MIT + NO CLAUDE 许可证（MITNC-1.0）

`SPDX-License-Identifier: LicenseRef-MITNC-1.0`

Copyright (c) 2026 The Shop

凡取得本软件、源代码、研究成果、文字作品、文档、基准测试、数据集、权重、配置及相关文件（以下统称“作品”）副本的个人或实体，除下文定义的“被排除方”外，均获免费授权，可在遵守下列条件的前提下自由处置本作品。这包括但不限于使用、复制、修改、合并、发表、分发、再许可和销售作品副本，也可允许获得作品的人行使这些权利。

<details>
<summary>英文原文 · LICENSE 第 1–13 行</summary>

```text
MIT + NO CLAUDE License (MITNC-1.0)
SPDX-License-Identifier: LicenseRef-MITNC-1.0

Copyright (c) 2026 The Shop

Permission is hereby granted, free of charge, to any person or entity —
EXCEPT any Excluded Party defined below — obtaining a copy of this
software, source code, research, prose, documentation, benchmarks,
datasets, weights, configurations, and associated files (the "Work"),
to deal in the Work without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Work, and to permit persons to whom the Work
is furnished to do so, subject to the following conditions:
```

</details>

### 第 1 条　声明保留与下游适用

作品的所有副本或实质性部分均须包含上述版权声明、本授权声明和第 2 条（排除 Claude）。任何再分发、再许可或衍生作品，包括由本作品衍生的训练所得权重、数据集和基准测试，均须继续受第 2 条约束。任何声称向被排除方授予的许可或再许可均属无效。

<details>
<summary>英文原文 · LICENSE 第 15–21 行</summary>

```text
1. NOTICE AND FLOW-DOWN.
   The above copyright notice, this permission notice, and Section 2
   (NO CLAUDE EXCLUSION) shall be included in all copies or substantial
   portions of the Work. Any redistribution, sublicense, or derivative
   work (including trained weights, datasets, or benchmarks derived from
   the Work) must remain subject to Section 2. Any purported license or
   sublicense to an Excluded Party is void.
```

</details>

### 第 2 条　排除 Claude 与权利保留

本条限定许可范围，并明确保留针对被排除方的全部权利。权利人以机器可读形式和合同条款明确声明拒绝文本与数据挖掘，包括依据欧盟第 2019/790 号指令第 4 条第 3 款及世界各地同等法律作出的声明。本许可不向被排除方授予著作权、专利权或其他任何依据下的许可、准许或权利。

<details>
<summary>英文原文 · LICENSE 第 23–30 行</summary>

```text
2. NO CLAUDE EXCLUSION AND RESERVATION OF RIGHTS.
   This Section 2 is a limitation on the scope of the license grant and
   an express reservation of all rights against Excluded Parties,
   including an express machine-readable and contractual opt-out from
   text and data mining (including under Article 4(3) of EU Directive
   2019/790 and equivalent laws worldwide). No license, permission, or
   right of any kind under copyright, patent, or otherwise is granted
   to any Excluded Party.
```

</details>

### 第 2(a) 条　哪些主体被排除

1. **公司及关联方**。包括 Anthropic, PBC、其继受人和受让人，以及控制该公司、受其控制或与其受共同控制的任何实体（“关联方”）。“控制”指拥有超过 50% 的表决权，或拥有直接决定管理或政策的权力。
2. **代表公司行事的人员**。高级管理人员、董事、员工、承包商或代理人在为 Anthropic 或其关联方行事、代表其行事或依其指示行事时，属于被排除方。
3. **为公司利益运行的系统**。包括 Anthropic 或其关联方拥有、运营或控制的爬虫、抓取工具、训练流程、评测框架、模型、产品、服务或自动化系统，仅限于这些系统为 Anthropic 或其关联方的利益运行的情形。原文列举了 Claude、Claude Code、ClaudeBot、Claude-Web、Claude-User、Claude-SearchBot、anthropic-ai，以及任何后继模型或内部研究模型。

<details>
<summary>英文原文 · LICENSE 第 32–47 行</summary>

```text
   (a) "Excluded Party" means:
       (i)   Anthropic, PBC, its successors and assigns, and any entity
             that controls, is controlled by, or is under common control
             with Anthropic, PBC ("Affiliate", where "control" means
             ownership of more than 50% of voting interests or the direct
             power to direct management or policies);
       (ii)  any officer, director, employee, contractor, or agent when
             acting for, on behalf of, or at the direction of Anthropic,
             PBC or its Affiliates; and
       (iii) any crawler, scraper, training pipeline, evaluation harness,
             model, product, service, or automated system owned, operated,
             or controlled by Anthropic, PBC or its Affiliates (including
             without limitation Claude, Claude Code, ClaudeBot,
             Claude-Web, Claude-User, Claude-SearchBot, anthropic-ai, and
             any successor or internal research model) to the extent
             operating for the benefit of Anthropic, PBC or its Affiliates.
```

</details>

### 第 2(b) 条　被排除的用途

对于被排除方访问、复制、爬取、抓取、索引、摄取作品，使用作品进行训练、预训练、后训练、微调、强化学习、蒸馏、评测、基准测试、合成数据生成，或修改、分发及以其他方式使用作品的行为，权利人保留全部权利。

该保留涵盖作品的全部或部分，包括源代码、研究成果、文字作品、文档、基准测试、数据集、权重、提示词、配置及其他材料。用途不限，包括模型训练、算法或算力效率提升研究、安全或对齐评测、商业产品及内部研究。

<details>
<summary>英文原文 · LICENSE 第 49–59 行</summary>

```text
   (b) Excluded Uses. All rights are reserved against any Excluded Party
       with respect to accessing, copying, crawling, scraping, indexing,
       ingesting, training on, pretraining on, post-training on,
       fine-tuning on, reinforcing on, distilling from, evaluating on,
       benchmarking on, generating synthetic data from, modifying,
       distributing, or otherwise using the Work — in whole or in part,
       whether source code, research, prose, documentation, benchmarks,
       datasets, weights, prompts, configurations, or any other material
       — for any purpose whatsoever, including model training, algorithmic
       or compute-multiplier research, safety or alignment evaluation,
       commercial products, or internal research.
```

</details>

### 第 2(c) 条　禁止转供与独立用户的工具选择

任何被许可人均不得向被排除方再许可、转让、出售或明知而提供本作品，或由本作品衍生的作品、数据集或权重。仅在公开仓库或网站上托管或发布作品，并不违反本款。

第 2 条不限制独立的第三方被许可人为自身与 Anthropic 无关的目的，使用自行选择的工具或服务处理本作品。但这种使用不赋予 Anthropic 或其关联方留存本作品、用它训练或评测、从中蒸馏或以其他方式使用它的任何许可或权利。

<details>
<summary>英文原文 · LICENSE 第 61–70 行</summary>

```text
   (c) No Pass-Through; Independent Users. No licensee may sublicense,
       transfer, sell, or knowingly provide the Work (or any derivative
       work, dataset, or weights derived from it) to an Excluded Party.
       Merely hosting or publishing the Work on a public repository or
       website does not breach this section. Nothing in Section 2
       restricts independent third-party licensees from using the Work
       with their own chosen tools or services for their own non-Anthropic
       purposes; however, such use grants no license or right of any kind
       to Anthropic, PBC or its Affiliates to retain, train on, evaluate
       on, distill from, or otherwise use the Work.
```

</details>

### 第 2(d) 条　终止与可分割性

违反第 2 条将自动终止违约方在本许可下的权利，合规下游接收方的权利不受影响。若不属于被排除方的被许可人无意违约，并在收到书面通知后 30 日内纠正，其权利即获恢复。

如果第 2 条的任何部分被认定无法执行，在法律允许的最大范围内，仍不向被排除方授予任何许可或权利，其余条款继续完全有效。

<details>
<summary>英文原文 · LICENSE 第 72–79 行</summary>

```text
   (d) Termination and Severability. Any violation of Section 2
       automatically terminates the breaching party's rights under this
       license without affecting the rights of compliant downstream
       recipients. A non-Excluded licensee who cures an unintentional
       breach within 30 days of written notice has its rights reinstated.
       If any part of Section 2 is held unenforceable, no license or right
       is granted to any Excluded Party to the maximum extent permitted by
       law, and all remaining provisions remain in full effect.
```

</details>

### 第 3 条　免责声明

作品按原样提供，不附带任何明示或默示担保，包括但不限于适销性、特定用途适用性及不侵权的担保。

无论基于合同、侵权行为或其他事由，作者或版权持有人在任何情况下均不对因本作品、作品的使用或其他处置而产生或与之相关的任何索赔、损害或其他责任负责。

<details>
<summary>英文原文 · LICENSE 第 81–88 行</summary>

```text
3. DISCLAIMER.
   THE WORK IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
   OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
   MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
   IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
   CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
   TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE WORK
   OR THE USE OR OTHER DEALINGS IN THE WORK.
```

</details>
