---
name: editorial-light-style
description: >-
  Transform ANY single uploaded image (photo, portrait, product shot, scene,
  screenshot, or rough sketch) into a cohesive, text-free, face-free editorial
  architectural-light illustration with fine paper grain (deep slate petrol-teal,
  warm sunlit ivory, and muted terracotta accent — New Yorker / Monocle feature
  header aesthetic). Also supports text-to-cover creation. Works natively with
  OpenAI Codex CLI built-in image_gen (no API key needed), OpenAI Images API,
  or any multimodal agent image-generation tool.
license: CC-BY-NC-SA-4.0
metadata:
  author: rch618
  repository: https://github.com/rch618/editorial-light-style
  version: "1.1.0"
---

# Editorial Light Style · 一图转「无字建筑光影杂志风」通用 Skill

Upload **any single image** (a photograph, scene, workspace, portrait, product, sketch, or existing cover) and automatically transform it into a cohesive, understated **architectural-light editorial illustration** inspired by *The New Yorker* and *Monocle* feature headers:

- **Signature Palette**: Deep slate petrol-teal (`#182830` / `#223843`) + warm sunlit ivory (`#F3EAD8`) + muted terracotta accent (`#C4553A`)
- **Signature Texture**: Fine tactile paper grain with poetic geometric shafts of light
- **Restraint Rules**: Strictly **zero text / zero brand logos** anywhere, **zero close-up faces** (human subjects are naturally reframed from a calm back-view or three-quarter rear angle — never blacked-out mannequin heads), and **zero anchor-element leakage** (apply the terracotta accent organically to one existing surface/object in the user's photo rather than copying the anchor's arches or right-edge red wall)

---

## Core Modes

### Mode 1 · One-Image Style Transfer（核心模式：上传任意一张图即可生成）
When the user uploads or points to **any image**:
1. **Analyze the uploaded image** (read it visually first):
   - Identify the **core subject, spatial layout, key focal objects, and emotional direction** (left-to-right flow, foreground vs. background depth).
   - Strip away messy clutter, UI overlays, watermarks, captions, and visual noise.
   - Follow [references/restyle-guide.md](./references/restyle-guide.md) to translate portraits, scenes, products, or screenshots cleanly without close-up faces or stray text.
2. **Choose the restyle strength** (default: **Direct Restyle**):
   - `direct` *(default)*: Preserve the uploaded image's main subject layout and spatial structure while completely transforming its medium, lighting, texture, and palette to match [assets/style_anchor_main.png](./assets/style_anchor_main.png).
   - `elevate` *(when the user asks for more creative metaphor / cover redesign)*: Extract only the core symbolic elements from the uploaded image and rebuild them into a spacious architectural light composition.
3. **Generate using Dual-Reference Inputs**:
   - **Image 1 (Content / Structure Source)**: The user's uploaded image.
   - **Image 2 (Style, Grain & Palette Anchor ONLY)**: [assets/style_anchor_main.png](./assets/style_anchor_main.png) (or [assets/style_anchor_curtain.png](./assets/style_anchor_curtain.png) when a dramatic curtain/wall contrast split fits better).

### Mode 2 · Concept-to-Image（纯文字主题直出）
When the user provides only an article title, paragraph, or theme with no input image, craft one unified architectural light metaphor following [references/visual-dna.md](./references/visual-dna.md) and pass [assets/style_anchor_main.png](./assets/style_anchor_main.png) as the style anchor.

---

## Execution Paths (Universal · Cross-Platform)

Pick the best available path in the user's environment:

### Path A · Local OpenAI Codex CLI（首选 · 内置 `image_gen` 免 API Key）
Run the bundled cross-platform helper script [scripts/stylize.py](./scripts/stylize.py) (auto-discovers `codex` on macOS, Linux, and Windows including Microsoft Store `OpenAI.Codex`):

```bash
# 0. Verify environment and bundled anchors
python scripts/stylize.py --self-check

# 1. Transform ANY uploaded image into this style (matches input aspect ratio or crops to target)
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --out-dir "./output" \
  --name "styled_cover" \
  --mode direct \
  --ratio 5:2

# 2. Optional: guide emphasis with a short note
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --out-dir "./output" \
  --note "Keep the desk lamp on the left and open the right background into warm light beams" \
  --ratio 16:9
```

Supported `--ratio` presets (tip: default `--ratio auto` preserves natural proportions best; when turning a tall `4:3`/`1:1`/`2:3` photo into an ultra-wide `5:2` banner, `stylize.py` automatically enables anti-fisheye architectural reframing):
- `auto` *(default for general restyling)* — picks the closest clean ratio to the input image (`5:2`, `16:9`, `3:2`, `1:1`, or `2:3`)
- `5:2` / `x` — X Article banner (`1535×614`, dark clean bottom-left badge safe zone)
- `wechat` / `2.35:1` — WeChat Official Account header (`1536×654`)
- `16:9` — Widescreen header / YouTube / Blog (`1536×864`)
- `3:2` / `full` — Full landscape master (`1536×1024`)
- `1:1` — Square editorial artwork (`1024×1024`)

Optional speed/quality flag: `--effort low|medium|high` (default `medium` — cuts Codex CLI runtime by ~50–65% vs. `xhigh` while keeping full `image_gen` visual quality).

### Path B · OpenAI Images API（无 Codex CLI 时的通用 API 模式）
If Codex CLI is not installed and the user has `OPENAI_API_KEY` set:

```bash
python scripts/stylize.py \
  --backend openai \
  --input "/path/to/user_image.jpg" \
  --out-dir "./output" \
  --ratio 5:2
```

### Path C · Native Agent Image-Gen Tool（直接在 Codex / ChatGPT / Antigravity / 其他 Agent 对话内调用）
If running inside an agent that already has a built-in image editing/generation tool (such as Codex Desktop `image_gen` or Antigravity `image-generator`):
1. Load **both** the user's uploaded image and [assets/style_anchor_main.png](./assets/style_anchor_main.png) into context.
2. Follow the dual-reference prompt blueprint in [references/restyle-guide.md](./references/restyle-guide.md) (explicitly labeling Image 1 = *Subject/Composition Source* and Image 2 = *Style, Texture & Palette Anchor ONLY*).
3. Crop to the requested aspect ratio using Pillow if needed.

---

## Mandatory Visual Quality Gate（交付前必检 4 项）

Before delivering the final file to the user, inspect the output image visually:
1. **Zero Text**: Confirm no stray letters, Chinese characters, watermarks, or fake UI labels leaked from the original image.
2. **Zero Close-Up Faces**: Confirm any human figure is a tasteful, distant faceless silhouette (or cleanly omitted).
3. **Palette & Grain Fidelity**: Confirm the image stays firmly inside the deep slate petrol-teal + warm sunlit ivory + restrained terracotta accent palette with fine tactile paper grain (no neon saturation, no glossy plastic 3D, no raw snapshot look).
4. **Clean Framing & Safe Zone**: Confirm key focal points are unclipped; for `5:2` X Article banners, verify the bottom-left corner stays calm dark slate-teal for platform badges.

---

## License & Attribution

Licensed under **CC BY-NC-SA 4.0** (Personal / non-commercial use permitted; derivative updates must remain open-source under the same license with attribution to `rch618`; commercial use requires a separate commercial license). See [LICENSE](./LICENSE) and [NOTICE](./NOTICE).
