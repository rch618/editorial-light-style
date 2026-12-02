# 青曦纸画 · Editorial Light Style

> **一图转「深青暖光棉纸杂志插画风」通用 Agent Skill** — 只需要上传任意一张图片，即可一键转绘为克制高级、层次丰富的《纽约客 / Monocle》建筑光影与细棉纸纹杂志插画。

<p align="left">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

[![Version: 2.3.2](https://img.shields.io/badge/Version-v2.3.2-223843.svg)](https://github.com/rch618/editorial-light-style)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-C4553A.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
[![Agents: Codex · Antigravity · Claude Code · Cursor](https://img.shields.io/badge/Agents-Codex%20%7C%20Antigravity%20%7C%20Claude%20Code%20%7C%20Cursor-182830.svg)](#快速安装)

上传**任意一张图片**（照片、人像、美食静物、产品微距、建筑风景、纯黑白老照或草图），即可完整保留原图的空间纵深、环境层次与人物自然朝向（绝不强行扭头、不画黑头假人），以 **深石油青 `#182830` + 暖象牙丁达尔斜射光 `#F3EAD8` + 克制陶土红 `#C4553A` + 高克重干棉纸纹** 统一整幅质感，**严格零文字、无品牌商标**。

```bash
# 一行命令安装（支持 Antigravity / OpenAI Codex / Claude Code / Cursor）
npx skills add rch618/editorial-light-style
```

![Main Style Anchor](./assets/style_anchor_main.png)

---

## 实拍原图 → 一键转绘前后对比（Before → After）

### 1. 风景、古典建筑与真实人像
![Before After Scenes](./assets/showcase_examples/before_after_scenes.jpg)

### 2. 白底压暗、大字几何重绘与纯黑白重着色
![Before After Hard Cases](./assets/showcase_examples/before_after_hardcases.jpg)

---

## 风格母版与纯文字意象示例

| 主锚图 · 建筑光影纵深 | 副锚图 · 一幕之隔反差 |
| --- | --- |
| ![Style Anchor Main](./assets/style_anchor_main.png) | ![Style Anchor Curtain](./assets/style_anchor_curtain.png) |

| 示例 · 单一物件延展成空间 | 示例 · 递进门廊与光 |
| --- | --- |
| ![Example Paper to Stage](./assets/showcase_examples/example_paper_to_stage.png) | ![Example Doors of Light](./assets/showcase_examples/example_doors_of_light.png) |

---

## 核心特性（`v2.3.2` 封板）

- **高阶典藏棉纸质感 · 多向自适应丁达尔光影（`v2.3.2`）**：完整保留原图的空间纵深、建筑骨架与主体张力，以**高克重棉质版画纸肌理、材质侧光微触感与柔和丝绒丁达尔暖光**重塑全图；新增**自适应与定向控光开关（`--light auto|left|right|top|back`）**，默认顺应原图自然光源自动选光向（左上斜光、正顶中轴垂光、逆光晚霞或右上斜光），彻底告别机械重复单一角度。
- **亮底压暗 + 大字无痕几何重绘（`v2.3.1`）**：遇到惨白大理石桌面或浅色棚拍底，自动压暗成深石油青底并保持食物暖金食欲；彻底剥离招牌、钟面数字、拉丁铭文与硬件 LOGO，对主视觉产品标签或杂志封面上的大号印刷字，自动重绘为**平衡无字的三色几何色块**，告别“抹字后留一块空白贴纸”的违和感。
- **人脸与环境 100% 笔触统一（不扭头、不黑头、不留油光照片脸）**：保留原图人物的自然原始朝向与景别，把肤质、发丝与五官统一收进 3–4 层哑光干粉彩/水粉明暗色块与同款纸纹颗粒里；需要纯空镜时可加 `--no-person`。
- **三种模式按需切换**：
  - `direct`（默认推荐）：丰富纸纹光影转绘（保层次、保景别、自然朝向不扭头）；
  - `minimalist`（可选）：霍珀式极简大减法与拉远留白风；
  - `elevate`（可选）：提取原图核心符号自由重构空间隐喻。
- **多平台一键裁切 + 超时自动重试**：原生支持 `auto`、`5:2`（X Article `1535×614`，左下角暗部避让 `𝕏 文章` 标签）、`wechat`（`2.35:1`）、`16:9`、`3:2`、`1:1`、`2:3`，内置 `--effort medium` 提速与 `--timeout / --retries` 防卡顿重试保护。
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

> “用青曦纸画（`editorial-light-style`）把这张图转绘一下”  
> “把这张图按青曦纸画风格转成 X 文章 `5:2` 封面，暖光从左上角打过来”

### 2. 命令行脚本调用（`scripts/stylize.py`）

需要 Python 3.10+ 及 `Pillow`（`pip install pillow`）：

```bash
# 1. 检查本机 Codex CLI / 锚图 / Pillow 环境
python scripts/stylize.py --self-check

# 2. 上传任意一张图，默认走本机 Codex CLI 内置 image_gen（免 API Key，自动适配原图光向）
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --out-dir "./output" \
  --ratio 5:2 \
  --light auto \
  --effort medium

# 3. 精准指定丁达尔光向（left 左上 / right 右上 / top 正顶垂落 / back 逆光）
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --ratio 3:2 \
  --light top

# 4. 意象升华模式 + 自定义微调提示
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --mode elevate \
  --ratio 16:9 \
  --note "保留左侧台灯，把右侧打开成温暖的建筑光柱"

# 5. 无 Codex CLI 时，切换 OpenAI Images API（需先配置 OPENAI_API_KEY）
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
├── README.md                    # 英文主文档（GitHub 默认首页）
├── README_CN.md                 # 简体中文完整文档
├── SKILL.md                     # Agent Skill 主说明（含双图转绘与验收流）
├── assets/
│   ├── style_anchor_main.png    # 主风格锚图（锁色盘、光影与细纸纹肌理）
│   ├── style_anchor_curtain.png # 副锚图（侧幕反差构图参考）
│   └── showcase_examples/       # 风格演示图与中英双语 Before → After 展板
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

*注：演示对比图中的测试源照片均来自公开免费图库（Unsplash / Wikimedia Commons），仅用于展示「青曦纸画」风格转绘效果。*

*Created & curated by [rch618](https://github.com/rch618).*
