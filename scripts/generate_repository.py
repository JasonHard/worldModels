from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

MODELS = [
    ("WM-001", "Incentives", "激励机制", "人会系统性地响应奖励、惩罚、身份、声誉和约束。"),
    ("WM-002", "Information Asymmetry", "信息不对称", "当一方知道更多信息时，交易、权力和判断都会发生倾斜。"),
    ("WM-003", "Feedback Loops", "反馈回路", "结果会反过来影响原因，形成强化或抑制的循环。"),
    ("WM-004", "Path Dependence", "路径依赖", "早期选择会改变后续选择空间，使系统沿既有路径持续演化。"),
    ("WM-005", "Principal-Agent Problem", "委托代理问题", "委托人与代理人的目标、信息和风险承担不一致时会产生偏差。"),
    ("WM-006", "Survivorship Bias", "幸存者偏差", "只观察留下来的样本，会高估成功规律并低估失败因素。"),
    ("WM-007", "Confirmation Bias", "确认偏差", "人更容易寻找、相信和记住支持既有观点的信息。"),
    ("WM-008", "Opportunity Cost", "机会成本", "选择一件事的真实成本，是被放弃的最佳替代选择。"),
    ("WM-009", "Trade-offs", "权衡取舍", "重要选择通常不是好与坏，而是不同价值之间的交换。"),
    ("WM-010", "Marginal Effect", "边际效应", "新增一单位投入或行动带来的变化，决定下一步是否值得。"),
    ("WM-011", "Network Effects", "网络效应", "一个系统的价值会随着参与者数量和连接密度变化。"),
    ("WM-012", "Game Theory", "博弈论", "当结果取决于多方策略互动时，最佳选择必须考虑他人的反应。"),
    ("WM-013", "Systems Thinking", "系统思维", "理解局部行为，需要观察结构、关系、边界和反馈。"),
    ("WM-014", "Trust", "信任", "信任降低协作成本，但也需要机制、记录和可验证性支撑。"),
    ("WM-015", "Second-order Thinking", "二阶思维", "不仅看直接结果，还要看结果之后的结果。"),
    ("WM-016", "Pareto Principle", "二八法则", "少数关键因素常常贡献大部分结果。"),
    ("WM-017", "Compounding", "复利", "小的持续增量在足够长时间后会产生非线性结果。"),
    ("WM-018", "Leverage", "杠杆", "借助资本、代码、媒体、组织或制度放大个人与系统的作用。"),
    ("WM-019", "Optionality", "选择权", "在不确定世界中，保留低成本、高上行空间的选择具有巨大价值。"),
    ("WM-020", "Anti-fragility", "反脆弱", "有些系统不仅能承受波动，还会从冲击中变强。"),
    ("WM-021", "Constraints", "约束条件", "限制不是附属条件，而是塑造行为和创新方向的核心力量。"),
    ("WM-022", "Incentive Compatibility", "激励相容", "当个体追求自身利益时，也能推动系统目标实现。"),
    ("WM-023", "Power & Responsibility", "权力与责任", "权力决定影响范围，责任决定权力是否可被系统长期接受。"),
    ("WM-024", "Information Flow", "信息流", "信息如何产生、过滤、传递和失真，决定系统的感知与行动质量。"),
    ("WM-025", "Decision Making", "决策", "决策是在不完整信息、约束和风险下选择行动路径。"),
    ("WM-026", "Risk", "风险", "风险来自不确定性、暴露程度、脆弱性和错误代价的组合。"),
    ("WM-027", "Probability", "概率", "概率用不确定性的语言表达信念、频率和下注强度。"),
    ("WM-028", "Emergence", "涌现", "复杂整体性质可能来自简单个体规则和局部互动。"),
    ("WM-029", "Nash Equilibrium", "纳什均衡", "当每一方在他人策略不变时都无意单独改变，系统达到稳定状态。"),
    ("WM-030", "Goodhart's Law", "古德哈特定律", "指标一旦成为目标，就会失去作为好指标的能力。"),
]

READING_LIST = [
    "Thinking, Fast and Slow",
    "Poor Charlie's Almanack",
    "The Great Mental Models",
    "The Fifth Discipline",
    "Antifragile",
    "The Black Swan",
    "Skin in the Game",
    "Influence",
    "Super Thinking",
    "Seeking Wisdom",
    "The Lessons of History",
    "Why Nations Fail",
    "The Beginning of Infinity",
    "Algorithms to Live By",
    "High Output Management",
]

CORE_RELATIONS = {
    "WM-001": ["WM-022", "WM-005", "WM-030", "WM-014", "WM-012"],
    "WM-002": ["WM-005", "WM-024", "WM-014", "WM-026", "WM-025"],
    "WM-003": ["WM-013", "WM-015", "WM-017", "WM-030", "WM-028"],
    "WM-004": ["WM-021", "WM-017", "WM-019", "WM-013", "WM-025"],
    "WM-005": ["WM-001", "WM-002", "WM-022", "WM-014", "WM-023"],
    "WM-006": ["WM-007", "WM-027", "WM-026", "WM-025", "WM-024"],
    "WM-007": ["WM-006", "WM-025", "WM-027", "WM-002", "WM-030"],
    "WM-008": ["WM-009", "WM-010", "WM-025", "WM-019", "WM-021"],
    "WM-009": ["WM-008", "WM-021", "WM-025", "WM-026", "WM-015"],
    "WM-010": ["WM-008", "WM-016", "WM-017", "WM-025", "WM-030"],
    "WM-011": ["WM-017", "WM-018", "WM-028", "WM-004", "WM-012"],
    "WM-012": ["WM-029", "WM-001", "WM-014", "WM-023", "WM-022"],
    "WM-013": ["WM-003", "WM-024", "WM-028", "WM-021", "WM-015"],
    "WM-014": ["WM-002", "WM-005", "WM-012", "WM-023", "WM-024"],
    "WM-015": ["WM-003", "WM-009", "WM-025", "WM-026", "WM-030"],
    "WM-016": ["WM-010", "WM-018", "WM-021", "WM-025", "WM-008"],
    "WM-017": ["WM-003", "WM-004", "WM-010", "WM-011", "WM-018"],
    "WM-018": ["WM-011", "WM-016", "WM-017", "WM-019", "WM-023"],
    "WM-019": ["WM-008", "WM-020", "WM-026", "WM-027", "WM-021"],
    "WM-020": ["WM-019", "WM-026", "WM-003", "WM-021", "WM-015"],
    "WM-021": ["WM-004", "WM-009", "WM-013", "WM-019", "WM-020"],
    "WM-022": ["WM-001", "WM-005", "WM-012", "WM-030", "WM-023"],
    "WM-023": ["WM-005", "WM-012", "WM-014", "WM-022", "WM-024"],
    "WM-024": ["WM-002", "WM-013", "WM-014", "WM-023", "WM-030"],
    "WM-025": ["WM-008", "WM-009", "WM-015", "WM-026", "WM-027"],
    "WM-026": ["WM-002", "WM-019", "WM-020", "WM-025", "WM-027"],
    "WM-027": ["WM-006", "WM-007", "WM-019", "WM-025", "WM-026"],
    "WM-028": ["WM-003", "WM-011", "WM-013", "WM-017", "WM-029"],
    "WM-029": ["WM-012", "WM-001", "WM-014", "WM-022", "WM-030"],
    "WM-030": ["WM-001", "WM-003", "WM-007", "WM-022", "WM-024"],
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def model_dir(model):
    code, en, zh, _ = model
    return f"{code} {en}（{zh}）"


def model_map():
    return {m[0]: m for m in MODELS}


def ensure_bidirectional_relations():
    relations = {code: set(values) for code, values in CORE_RELATIONS.items()}
    for code, values in list(relations.items()):
        for other in values:
            relations.setdefault(other, set()).add(code)
    for i, model in enumerate(MODELS):
        code = model[0]
        relations.setdefault(code, set())
        offset = 1
        while len(relations[code]) < 5:
            candidate = MODELS[(i + offset) % len(MODELS)][0]
            if candidate != code:
                relations[code].add(candidate)
                relations.setdefault(candidate, set()).add(code)
            offset += 1
    return {code: sorted(values) for code, values in relations.items()}


RELATIONS = ensure_bidirectional_relations()
MODELS_BY_CODE = model_map()


def link_for(code, context="root"):
    m = MODELS_BY_CODE[code]
    prefixes = {
        "root": "models/",
        "doc": "../models/",
        "model": "../",
    }
    prefix = prefixes[context]
    label = f"{m[0]} {m[1]}（{m[2]}）"
    return f"[{label}]({prefix}{model_dir(m)}/README.md)"


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def heading(title):
    return f"# {title}\n"


def model_readme(model):
    code, en, zh, definition = model
    related = RELATIONS[code]
    related_links = "\n".join(f"- {link_for(item, context='model')}" for item in related)
    title = f"{code} {en}（{zh}）"
    return f"""
# {title}

## 一句话定义

{definition}

## 为什么存在

现实世界中的资源、信息、时间、注意力和权力从来不是均匀分布的。{zh}之所以反复出现，是因为个体在局部信息和有限理性下行动，而系统会把这些行动累积成可观察的规律。

## 核心思想

- 先看结构，再看事件。
- 先找重复机制，再看单次结果。
- 观察谁获益、谁承担成本、谁拥有信息、谁能改变规则。
- 区分短期效果和长期后果。
- 用跨领域案例验证模型，而不是用单一故事证明模型。

## 如何识别

- 同类问题在不同领域反复出现。
- 表面原因很多，但背后有稳定的行为模式。
- 参与者的目标、信息、约束或反馈发生系统性偏移。
- 结果与直觉相反，或短期合理行为带来长期副作用。

## 历史案例

- 制度变迁中，既有利益格局如何放大或压制{zh}。
- 战争、贸易或外交中，信息、激励与权力结构如何改变行动。
- 技术扩散过程中，早期条件如何影响后续社会选择。

## 商业案例

- 平台、市场与组织设计如何利用或误用{zh}。
- 销售、定价、绩效和治理机制如何改变行为。
- 创业公司在增长、效率和风险之间如何做取舍。

## 软件工程案例

- 架构决策如何通过约束、反馈和维护成本长期影响系统。
- 指标、流程和工具如何改变工程团队的真实行为。

## AI 案例

- 模型训练、评估指标和数据分布如何体现{zh}。
- AI 产品中的人机协作、反馈采集和风险控制如何受该模型影响。

## 日常生活案例

- 学习、职业选择和关系维护中，{zh}如何影响长期结果。
- 时间分配、习惯形成和消费决策中，如何识别该模型。

## 常见误区

- 把模型当成万能解释，忽略具体领域知识。
- 只找支持案例，不找反例。
- 用事后解释替代事前预测。
- 忽略边界条件和第二层后果。

## 边界条件

这个模型不能单独解释所有结果。使用时需要同时检查信息质量、制度环境、时间尺度、样本选择和外部冲击。

## 关联模型

{related_links}

## 推荐阅读

### Books

- The Great Mental Models
- Poor Charlie's Almanack
- Super Thinking

### Articles

- 待补充：跨学科文章、经典案例复盘、研究综述。

### Videos

- 待补充：课程、公开演讲、案例讲解。

### Papers

- 待补充：学术论文、经典模型原始文献。

## 我的理解

> 留空。用于长期积累自己的观察、反例和使用经验。
"""


def model_subfile(model, kind):
    code, en, zh, _ = model
    title_map = {
        "history": "历史案例",
        "business": "商业案例",
        "engineering": "软件工程案例",
        "life": "日常生活案例",
        "references": "参考资料",
        "related": "关联模型",
    }
    title = title_map[kind]
    if kind == "related":
        items = "\n".join(f"- {link_for(item, context='model')}" for item in RELATIONS[code])
        return f"# {title}\n\n{items}\n"
    if kind == "references":
        return f"""# {title}

## Books

- The Great Mental Models
- Poor Charlie's Almanack
- Super Thinking

## Articles

- 待补充

## Videos

- 待补充

## Papers

- 待补充
"""
    return f"""# {title}

## 观察问题

在{title}中，{zh}通常不是孤立出现的。记录案例时优先回答：

- 谁在行动？
- 谁拥有信息？
- 谁获得收益？
- 谁承担成本？
- 反馈如何改变下一轮行为？

## 案例 1

- 背景：待补充
- 模型：{en}（{zh}）
- 解释：待补充
- 反例：待补充

## 案例 2

- 背景：待补充
- 模型：{en}（{zh}）
- 解释：待补充
- 反例：待补充

## 案例 3

- 背景：待补充
- 模型：{en}（{zh}）
- 解释：待补充
- 反例：待补充
"""


def root_readme():
    index = "\n".join(f"- {link_for(m[0])}" for m in MODELS)
    return f"""# World Models

> A Cross-disciplinary Knowledge Operating System  
> 一个跨学科的世界模型知识系统。

本 Repository 不收集零散知识，而是沉淀能够跨历史、商业、软件工程、政治、经济、AI 和日常生活反复迁移的世界运行规律。

## 核心原则

- Model > Knowledge：记录模型，不记录孤立知识。
- Cross-disciplinary：每个模型至少能够解释三个以上领域。
- Knowledge Graph：模型之间必须互相关联。
- Cases > Definitions：定义尽量短，案例尽量多。
- Everything is reusable：每个模型都要说明适用场景、误区和边界。

## 模型索引

{index}

## 快速入口

- [项目哲学](docs/philosophy.md)
- [路线图](docs/roadmap.md)
- [学习路线](docs/learning_path.md)
- [知识图谱入口](docs/knowledge_graph.md)
- [模型模板](templates/model_template.md)
- [阅读清单](books/reading_list.md)

## 命名规范

统一使用 `WM-序号 英文名（中文名）`，例如：

```text
WM-001 Incentives（激励机制）
WM-002 Information Asymmetry（信息不对称）
```

## 长期目标

让任何历史事件、商业案例、组织问题、AI 技术、投资决策或人生选择，都能映射到一组可复用、可组合、可迁移的 World Models。
"""


def project_spec():
    return """# PROJECT_SPEC.md

# World Models

> World Models
>
> A Cross-disciplinary Knowledge Operating System
>
> 一个跨学科的世界模型知识系统。

本文件是 Repository 的产品规格与维护原则。详细内容见：

- [README](README.md)
- [项目哲学](docs/philosophy.md)
- [路线图](docs/roadmap.md)
- [模型模板](templates/model_template.md)

## Repository Goal

建立一个可以维护几十年的 Git Repository。它不是读书笔记、历史总结或管理学课程，而是一个属于自己的 World Knowledge Operating System。

## Core Philosophy

1. Model > Knowledge
2. Cross-disciplinary
3. Knowledge Graph
4. Cases > Definitions
5. Everything is reusable

## Initial Models

初始化包含 30 个核心模型，详见 [README](README.md#模型索引)。
"""


def philosophy():
    return """# Philosophy

World Models 只研究世界运行规律，不堆积领域知识。

## Model > Knowledge

案例是入口，模型才是可迁移资产。一个历史事件本身不是目标，它能够揭示的规律才值得沉淀。

## Cross-disciplinary

模型必须能够跨领域解释问题。若一个概念只能解释单一行业或单一事件，它应留在案例库，而不是进入模型库。

## Knowledge Graph

每个模型都必须链接到其他模型。长期来看，本仓库应该是一张知识网络，而不是一张知识列表。

## Cases > Definitions

定义保持短，案例保持丰富。人真正记住和调用模型，通常依靠具体场景。

## Everything is reusable

每个模型都要回答：什么时候想到它？什么时候不能用？它解释什么？它不能解释什么？
"""


def roadmap():
    return """# Roadmap

## v1.0 Repository Framework

- 30 Core Models
- Templates
- Reading List
- README
- Knowledge Graph Entry

## v2.0 Knowledge Base Expansion

- 100 Models
- 500+ Cases
- Tags
- Cross References
- Better Case Index

## v3.0 Interactive System

- Interactive Website
- Visualization
- AI Search
- Graph View
- Learning Path
- Automatic Cross Linking
- Personal Notes
"""


def learning_path():
    groups = [
        ("基础决策", ["WM-008", "WM-009", "WM-010", "WM-025", "WM-027"]),
        ("人的行为", ["WM-001", "WM-007", "WM-014", "WM-015", "WM-030"]),
        ("组织与制度", ["WM-002", "WM-005", "WM-022", "WM-023", "WM-024"]),
        ("系统与复杂性", ["WM-003", "WM-004", "WM-013", "WM-028", "WM-020"]),
        ("增长与战略", ["WM-011", "WM-016", "WM-017", "WM-018", "WM-019"]),
        ("竞争与风险", ["WM-012", "WM-026", "WM-029", "WM-006", "WM-021"]),
    ]
    body = ["# Learning Path", "", "建议按从个人决策到复杂系统的顺序学习。", ""]
    for name, codes in groups:
        body.append(f"## {name}")
        body.append("")
        body.extend(f"- {link_for(code, context='doc')}" for code in codes)
        body.append("")
    return "\n".join(body)


def knowledge_graph():
    lines = ["# Knowledge Graph", "", "本页是知识图谱入口。每个模型页的 `关联模型` 都是图谱边。", "", "## Mermaid Preview", "", "```mermaid", "graph TD"]
    for code, related in RELATIONS.items():
        for other in related:
            if code < other:
                lines.append(f'  {code.replace("-", "_")}["{code}"] --> {other.replace("-", "_")}["{other}"]')
    lines.extend(["```", "", "## 模型节点", ""])
    lines.extend(f"- {link_for(m[0], context='doc')}" for m in MODELS)
    return "\n".join(lines)


def template():
    return """# WM-000 Model Name（中文名）

## 一句话定义

一句话讲清楚。

## 为什么存在

为什么世界会出现这个规律？

## 核心思想

- 控制在 3~7 条。

## 如何识别

现实中看到哪些信号，应该想到这个模型？

## 历史案例

至少三个。

## 商业案例

至少三个。

## 软件工程案例

至少两个。

## AI 案例

至少两个。

## 日常生活案例

至少两个。

## 常见误区

什么时候不要滥用。

## 边界条件

这个模型解释不了什么？

## 关联模型

至少 5 个，双向引用。

## 推荐阅读

### Books

### Articles

### Videos

### Papers

## 我的理解

留空。方便长期积累。
"""


def reading_list():
    return "# Reading List\n\n" + "\n".join(f"- {book}" for book in READING_LIST) + "\n"


def changelog():
    return """# Changelog

## 0.1.0

- 初始化 Repository Framework。
- 添加 30 个 Core Models。
- 添加模型模板、阅读清单、学习路线和知识图谱入口。
"""


def contributing():
    return """# Contributing

## 添加模型前

- 确认它不是单一领域知识。
- 确认它至少能解释三个以上领域。
- 确认它能与至少 5 个已有模型建立关联。

## 写作规则

- 定义短，案例多。
- 先写可复用规律，再写领域案例。
- 每个案例都要记录边界和反例。
- 所有模型必须使用 `templates/model_template.md`。

## 命名规则

```text
WM-序号 English Name（中文名）
```

## 关联规则

新增关联时，需要维护双向引用。
"""


def license_text():
    return """MIT License

Copyright (c) 2026 World Models

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def gitignore():
    return """# OS
.DS_Store
Thumbs.db

# Editors
.idea/
.vscode/

# Generated caches
__pycache__/
.pytest_cache/
"""


def generate():
    write(ROOT / "README.md", root_readme())
    write(ROOT / "PROJECT_SPEC.md", project_spec())
    write(ROOT / "LICENSE", license_text())
    write(ROOT / "CHANGELOG.md", changelog())
    write(ROOT / "CONTRIBUTING.md", contributing())
    write(ROOT / ".gitignore", gitignore())
    write(ROOT / "docs" / "philosophy.md", philosophy())
    write(ROOT / "docs" / "roadmap.md", roadmap())
    write(ROOT / "docs" / "learning_path.md", learning_path())
    write(ROOT / "docs" / "knowledge_graph.md", knowledge_graph())
    write(ROOT / "templates" / "model_template.md", template())
    write(ROOT / "books" / "reading_list.md", reading_list())
    for case_dir in ["history", "business", "software", "politics", "economics"]:
        write(ROOT / "cases" / case_dir / "README.md", f"# {case_dir.title()} Cases\n\n用于沉淀跨模型案例。\n")
    write(ROOT / "assets" / ".gitkeep", "")
    for model in MODELS:
        base = ROOT / "models" / model_dir(model)
        write(base / "README.md", model_readme(model))
        for name in ["history", "business", "engineering", "life", "related", "references"]:
            write(base / f"{name}.md", model_subfile(model, name))
        write(base / "assets" / ".gitkeep", "")


if __name__ == "__main__":
    generate()
