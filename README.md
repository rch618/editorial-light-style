# Editorial Light Style · 青曦纸画

> **Universal One-Image Agent Skill** — Transform any single uploaded image into a *New Yorker* / *Monocle* architectural-light editorial illustration with deep petrol-teal shadows, velvety warm sunlit ivory Tyndall beams, restrained terracotta accents, and fine archival cotton-paper grain.

<p align="left">
  <strong>English</strong> · <a href="./README_CN.md">简体中文</a>
</p>

[![Version: 2.3.2](https://img.shields.io/badge/Version-v2.3.2-223843.svg)](https://github.com/rch618/editorial-light-style)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-C4553A.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
[![Agents: Codex · Antigravity · Claude Code · Cursor](https://img.shields.io/badge/Agents-Codex%20%7C%20Antigravity%20%7C%20Claude%20Code%20%7C%20Cursor-182830.svg)](#quick-install)

Upload **any single image** — a photograph, portrait, overhead food shot, product macro, historic architecture, pure B&W concert photo, screenshot, or sketch — and turn it into a cohesive, text-free, museum-grade editorial illustration. It preserves authentic spatial depth and natural human posture (no awkward forced head-turns, no pitch-black mannequin heads) while locking the entire artwork into deep slate petrol-teal (`#182830`), warm sunlit ivory Tyndall light (`#F3EAD8`), restrained muted terracotta (`#C4553A`), and tactile fine cotton-paper grain.

```bash
# One-line install (Antigravity / OpenAI Codex / Claude Code / Cursor)
npx skills add rch618/editorial-light-style
```

![Main Style Anchor](./assets/style_anchor_main.png)

---

## Before → After Showcase

### 1. Landscapes, Ornate Architecture & Natural Portraits
![Before After Scenes](./assets/showcase_examples/before_after_scenes.jpg)

### 2. Bright Grounds, Bold Label Redesign & Pure Monochrome
![Before After Hard Cases](./assets/showcase_examples/before_after_hardcases.jpg)

---

## Style Anchors & Pure Concept Examples

| Primary Anchor · Architectural Light Depth | Secondary Anchor · Curtain Contrast |
| --- | --- |
| ![Style Anchor Main](./assets/style_anchor_main.png) | ![Style Anchor Curtain](./assets/style_anchor_curtain.png) |

| Concept · Single Object to Monumental Space | Concept · Progressive Doors of Light |
| --- | --- |
| ![Example Paper to Stage](./assets/showcase_examples/example_paper_to_stage.png) | ![Example Doors of Light](./assets/showcase_examples/example_doors_of_light.png) |

---

## Key Features (`v2.3.2`)

- **Archival Cotton-Paper Grain & Adaptive Multi-Direction Tyndall Light (`v2.3.2`)**: Preserves the uploaded image's authentic spatial depth, architectural character, and framing tension while unifying every surface in heavy archival cotton-rag paper tooth, fine dry-lithograph grain, deep slate petrol-teal shadows (`#182830`/`#223843`), warm sunlit ivory light shafts (`#F3EAD8`), and one restrained muted terracotta accent (`#C4553A`). Supports **adaptive & controllable lighting direction (`--light auto|left|right|top|back`)** so beams follow each photo's natural light source (upper-left, overhead central, back-lit, or upper-right) rather than repeating one fixed corner angle.
- **Bright-Ground Conversion & Text-Free Geometric Label Redesign (`v2.3.1`)**: Decisively transforms bright white marble tabletops or pale studio backdrops into deep matte petrol-teal while keeping edible food warm, golden, and appetizing. Strips 100% of street signs, clock numerals, Latin mottoes, and brand logos — and replaces wiped hero product/magazine typography with a balanced, text-free modernist geometric color-block panel instead of an awkward empty blank patch.
- **Natural Human Posture & Cohesive Matte-Painted Faces**: Always preserves every person's original facing direction and natural framing (zero forced head-turns, zero pitch-black mannequin blobs), unifying skin, hair, and features into 3–4 calm matte dry-pastel/gouache planes with continuous paper grain. Add `--no-person` for pure empty architecture.
- **Three Flexible Modes**:
  - `direct` *(default — recommended)*: Rich archival paper grain & velvety Tyndall restyle preserving depth and natural posture;
  - `minimalist` *(optional)*: Edward Hopper radical geometric simplification and monumental negative space;
  - `elevate` *(optional)*: Extracts core symbolic objects to re-compose an original spacious architectural light metaphor.
- **Multi-Platform Presets & Timeout Protection**: Built-in `auto`, `5:2` (X Article `1535×614`, keeping the bottom-left safe zone calm dark teal for platform badges), `wechat` (`2.35:1`), `16:9`, `3:2`, `1:1`, and `2:3`, plus `--effort medium` speedup and `--timeout / --retries` auto-recovery.
- **Cross-Platform & Multi-Backend**:
  - Native **OpenAI Codex CLI / Desktop** support (uses built-in `image_gen` — **no `OPENAI_API_KEY` required**);
  - Native **OpenAI Images API** fallback (`--backend openai` + `OPENAI_API_KEY`);
  - Compatible with **Antigravity, Claude Code, Cursor**, and any agent supporting the open `SKILL.md` standard.

---

## Quick Install

### Option 1 · One-Line Install via `skills` CLI (Recommended)

```bash
npx skills add rch618/editorial-light-style
```

### Option 2 · Clone Manually into Your Agent's Skill Directory

```bash
# Pick your agent's global skills directory:
# Antigravity:   ~/.gemini/config/skills/editorial-light-style
# OpenAI Codex:  ~/.codex/skills/editorial-light-style
# Claude Code:   ~/.claude/skills/editorial-light-style
# Universal:     ~/.agents/skills/editorial-light-style

git clone https://github.com/rch618/editorial-light-style.git ~/.agents/skills/editorial-light-style
```

---

## Usage

### 1. In Chat (Easiest)

Once installed, simply upload **any single image** in Antigravity, Codex, or Claude Code and say:

> "Transform this image using `editorial-light-style`"  
> "Convert this photo into an X Article `5:2` cover with `editorial-light-style`"

### 2. Via CLI Script (`scripts/stylize.py`)

Requires Python 3.10+ and `Pillow` (`pip install pillow`):

```bash
# 1. Verify local Codex CLI, bundled anchors, and Pillow
python scripts/stylize.py --self-check

# 2. Restyle any image via local Codex CLI built-in image_gen (no API key needed)
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --out-dir "./output" \
  --ratio 5:2 \
  --light auto \
  --effort medium

# 3. Control Tyndall light direction explicitly (left / right / top / back)
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --ratio 3:2 \
  --light top

# 4. Elevate mode + custom direction note
python scripts/stylize.py \
  --input "./my_photo.jpg" \
  --mode elevate \
  --ratio 16:9 \
  --note "Keep the desk lamp on the left and open the right side into warm architectural light beams"

# 5. OpenAI Images API backend (when Codex CLI is unavailable; requires OPENAI_API_KEY)
python scripts/stylize.py \
  --backend openai \
  --input "./my_photo.jpg" \
  --out-dir "./output" \
  --ratio auto
```

---

## Repository Structure

```text
editorial-light-style/
├── README.md                    # English documentation (default)
├── README_CN.md                 # Simplified Chinese documentation（简体中文文档）
├── SKILL.md                     # Agent Skill specification & visual quality gate
├── assets/
│   ├── style_anchor_main.png    # Primary style anchor (palette, Tyndall light & paper grain)
│   ├── style_anchor_curtain.png # Secondary anchor (curtain contrast composition)
│   └── showcase_examples/       # Concept demos & Before → After showcase boards
├── references/
│   ├── visual-dna.md            # Exact hex palette, texture grammar & ratio safe zones
│   └── restyle-guide.md         # Subject translation guide (portraits, food, products, scenes)
├── scripts/
│   └── stylize.py               # Cross-platform CLI (Codex built-in image_gen / OpenAI API)
├── LICENSE                      # Full CC BY-NC-SA 4.0 legal text
└── NOTICE                       # Attribution & commercial licensing terms
```

---

## License & Commercial Use

Licensed under **[CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International)](./LICENSE)** — see [NOTICE](./NOTICE):

| Use Case | Terms |
| --- | --- |
| **Personal / Non-Commercial Use** | **Permitted** — Free for personal study, research, and personal non-commercial creation. |
| **Modifications & Redistribution** | **Must stay open-source with attribution** — Any update, fork, or derivative must credit **`rch618`**, link back to `https://github.com/rch618/editorial-light-style`, and remain open-source under **CC BY-NC-SA 4.0**. |
| **Commercial Use** | **Commercial license required** — Enterprise/agency deployment, client delivery, paid SaaS/product integration, or paid course bundling requires prior written commercial permission (please open a GitHub Issue to inquire). |

*Note: Source photographs used in the Before → After demo boards are sourced from public free-to-use archives (Unsplash / Wikimedia Commons) solely to demonstrate style transfer results.*

*Created & curated by [rch618](https://github.com/rch618).*
