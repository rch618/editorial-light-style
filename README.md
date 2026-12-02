# Editorial Light Style · 一图转「无字建筑光影杂志风」通用 Agent Skill

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

> **只需要上传任意一张图片**（照片、人像、封面、桌面静物、截图或草图），即可一键转绘为克制高级的 **《纽约客 / Monocle》建筑光影与细纸纹杂志风插画**：深石油青 `#182830` + 暖象牙光束 `#F3EAD8` + 哑光陶土红 `#C4553A`，**严格零文字、不画正脸、自带构图安全区**。

![Main Style Anchor](./assets/style_anchor_main.png)

---

## 视觉效果一览

| 主锚图 · 建筑光影纵深 | 副锚图 · 一幕之隔反差 |
| --- | --- |
| ![Style Anchor Main](./assets/style_anchor_main.png) | ![Style Anchor Curtain](./assets/style_anchor_curtain.png) |

| 示例 · 单一物件延展成空间 | 示例 · 递进门廊与光 |
| --- | --- |
| ![Example Paper to Stage](./assets/showcase_examples/example_paper_to_stage.png) | ![Example Doors of Light](./assets/showcase_examples/example_doors_of_light.png) |

---

## 核心特性

- **一图即转（Upload 1 Image → Instant Restyle）**：直接发一张任意参考图给 AI Agent，自动保留核心主体与空间层次、剔除杂乱背景与文字商标、把人物自然重塑为克制的侧后背影（绝不画“黑头剪影人偶”），并锁死深青 + 暖白 + 陶土红三色盘与细腻纸纹肌理（内置防锚图串图与防鱼眼拉远保护）。
- **双模式切换**：
  - `direct`（默认忠实转绘）：忠实保留原图构图结构与主体，只做风格、光影与材质蜕变；
  - `elevate`（意象升华）：提取原图核心符号，重构为更有留白与叙事张力的宽幅杂志头图。
- **多平台一键裁切**：原生支持 `auto`（贴合原图比例）、`5:2`（X Article `1535×614`，左下角预留深色角标安全区）、`wechat`（公众号 `2.35:1`）、`16:9`、`3:2`、`1:1`、`2:3`。
- **多 Agent / 多引擎通用**：
  - 原生兼容 **OpenAI Codex（CLI / Desktop，内置 `image_gen` 免 API Key）**；
  - 支持 **OpenAI Images API（`--backend openai` + `OPENAI_API_KEY`）**；
  - 兼容 **Antigravity、Claude Code、Cursor** 等所有支持 `SKILL.md` 规范的 AI Agent。

---

## 快速安装

### 方式一：通过 `skills` CLI 一键安装（推荐）

```bash
npx skills add rch618/editorial-light-style
```

### 方式二：手动克隆到对应 Agent 技能目录

```bash
# 任选你正在使用的 Agent 全局技能目录：
# Antigravity:   ~/.gemini/config/skills/editorial-light-style
# OpenAI Codex:  ~/.codex/skills/editorial-light-style
# Claude Code:   ~/.claude/skills/editorial-light-style
# Universal:     ~/.agents/skills/editorial-light-style

git clone https://github.com/rch618/editorial-light-style.git ~/.agents/skills/editorial-light-style
```

---

## 使用方式

### 1. 在对话里直接用（最简单）

装好 Skill 后，直接在 Antigravity / Codex / Claude Code 对话框里**上传任意一张图片**并说：

> “用 `editorial-light-style` 把这张图转成这种风格”
> “把这张图按 `editorial-light-style` 转成 X 文章 `5:2` 封面”

### 2. 命令行脚本调用（`scripts/stylize.py`）

需要 Python 3.10+ 及 `Pillow`（`pip install pillow`）：

```bash
# 1. 检查本机 Codex CLI / 锚图 / Pillow 环境
python scripts/stylize.py --self-check

# 2. 上传任意一张图，默认走本机 Codex CLI 内置 image_gen（免 API Key，默认 --effort medium 提速约 2-3 倍）
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --out-dir "./output" \
  --ratio 5:2 \
  --effort medium

# 3. 意象升华模式 + 自定义微调提示
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --mode elevate \
  --ratio 16:9 \
  --note "保留左侧台灯，把右侧打开成温暖的建筑光柱"

# 4. 无 Codex CLI 时，切换 OpenAI Images API（需先配置 OPENAI_API_KEY）
python scripts/stylize.py \
  --backend openai \
  --input "./my_photo.jpg" \
  --out-dir "./output" \
  --ratio auto
```

---

## 仓库结构

```text
editorial-light-style/
├── SKILL.md                     # Agent Skill 主说明（含双图转绘与验收流）
├── assets/
│   ├── style_anchor_main.png    # 主风格锚图（锁色盘、光影与细纸纹肌理）
│   ├── style_anchor_curtain.png # 副锚图（侧幕反差构图参考）
│   └── showcase_examples/       # 风格演示图
├── references/
│   ├── visual-dna.md            # 精确色值、质感规范与多平台比例安全区
│   └── restyle-guide.md         # 各类上传图（照片/人像/静物/截图/草图）转绘手册
├── scripts/
│   └── stylize.py               # 跨平台一键转绘与裁切脚本（Codex CLI / OpenAI API）
├── LICENSE                      # CC BY-NC-SA 4.0 国际许可协议全文
└── NOTICE                       # 署名出处与商业授权声明
```

---

## 开源许可与商业授权（License）

本项目采用 **[CC BY-NC-SA 4.0（知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可协议）](./LICENSE)**，详见 [NOTICE](./NOTICE)：

| 场景 | 许可条款 |
| --- | --- |
| **个人非商业使用** | **允许** — 个人学习、研究与个人非商业创作可免费使用。 |
| **修改、更新与二次分发** | **必须开源并署名出处** — 任何更新、修改或衍生版本均必须署名原作者 **`rch618`**、附带本仓库地址 `https://github.com/rch618/editorial-light-style`，并以相同的 **CC BY-NC-SA 4.0** 协议公开开源。 |
| **商业使用** | **需要商业许可** — 任何商业用途（企业/机构商用、商业客户交付、付费产品/SaaS 集成、卖课打包等）均需提前联系作者获取书面商业授权（请在本仓库提交 Issue 联系）。 |

---

*Created & curated by [rch618](https://github.com/rch618).*
