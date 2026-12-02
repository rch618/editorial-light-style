---
name: editorial-light-style
description: >-
  Transform ANY single uploaded image (photo, portrait, product shot, scene,
  screenshot, or rough sketch) into a cohesive, text-free, Hopper / New Yorker
  minimalist architectural-light editorial illustration with fine dry-paper grain
  (deep slate petrol-teal, warm sunlit ivory light shafts, and a bold muted
  terracotta plane). Preserves natural subject posture without awkward head-turns
  or photorealistic uncanny faces. Also supports text-to-cover creation and
  optional person-free architectural scenes.
license: CC-BY-NC-SA-4.0
metadata:
  author: rch618
  repository: https://github.com/rch618/editorial-light-style
  version: "2.0.0"
---

# Editorial Light Style · 一图转「霍珀式极简建筑光影插画」通用 Skill

Upload **any single image** (a photograph, portrait, scene, workspace, product, sketch, or existing cover) and automatically distill it into a quiet, gallery-grade **minimalist architectural-light editorial illustration** in the lineage of **Edward Hopper × *The New Yorker* / *Monocle***:

- **Not a Color Filter — Radical Geometric Distillation**: Strips away busy photo micro-details (mosaic tiles, cloth wrinkles, steel truss clutter, text signage, brand logos) and rebuilds the scene out of clean, flat-plane matte gouache & dry lithograph architecture.
- **Monumental Space × Restrained Subject**: Pulls the camera back so the core subject sits gracefully at **20%–35%** scale inside calm, architectural negative space (**55%+** deep slate petrol-teal `#182830` / `#223843`).
- **Light Shafts as Hero + Bold Terracotta Plane**: Re-sculpts the mood with **1–3 crisp warm sunlit ivory light shafts** (`#F3EAD8`) and anchors **one substantial muted terracotta plane** (`#C4553A`, ~5%–15% of canvas — a wall panel, doorway, curtain, awning, or hero furniture piece).
- **Natural Pose · Editorial Face Abstraction (No Awkward Head-Turns, No Pitch-Black Mannequins)**: Preserves the subject's natural posture and facing direction from the uploaded image — softening faces through architectural pull-back + 2–3 calm matte light-and-shadow facial planes (zero photorealistic eyes/pores, zero forced twisting to face the wall, zero blacked-out blobs). Optionally supports `--no-person` for pure empty spaces.

---

## Core Modes

### Mode 1 · One-Image Editorial Distillation（核心模式：上传任意一张图即可生成）
1. **Analyze the uploaded image visually**:
   - Identify the core story, natural subject posture/direction, key spatial planes, and 1–2 signature anchor objects.
   - Discard visual noise: text, signage, brand logos, patterned wallpapers/tiles, cables, crowds, and photo micro-texture.
   - Follow [references/restyle-guide.md](./references/restyle-guide.md) to translate portraits, streetscapes, products, or screenshots cleanly.
2. **Choose restyle mode**:
   - `editorial` *(default — recommended)*: True Hopper / *New Yorker* architectural distillation — radical geometric simplification, camera pull-back for generous negative space, crisp diagonal ivory light beams, one bold terracotta architectural/furniture plane, and natural light-shadow facial abstraction (keeping original facing direction!).
   - `faithful`: Closer framing and spatial fidelity to the original photo while still applying matte paper-grain simplification, zero text, and the locked three-color palette.
   - `elevate`: Free creative architectural metaphor inspired by the uploaded image's theme.
   - Optional flag `--no-person`: Remove people completely and render a quiet "after-hours" architectural still-life.
3. **Dual-Reference Inputs**:
   - **Image 1 (Content & Posture Source)**: The user's uploaded image.
   - **Image 2 (Style, Grain & Palette Anchor ONLY)**: [assets/style_anchor_main.png](./assets/style_anchor_main.png) (or [assets/style_anchor_curtain.png](./assets/style_anchor_curtain.png) for curtain-split compositions). Never leak unrelated anchor objects (arches, dome lamp, steps, right-edge wall) into Image 1's scene.

### Mode 2 · Concept-to-Image（纯文字主题直出）
When no input image is provided, craft one unified minimalist architectural light metaphor following [references/visual-dna.md](./references/visual-dna.md) and pass [assets/style_anchor_main.png](./assets/style_anchor_main.png) as the style anchor.

---

## Execution Paths (Universal · Cross-Platform)

### Path A · Local OpenAI Codex CLI（首选 · 内置 `image_gen` 免 API Key）
Run [scripts/stylize.py](./scripts/stylize.py) (auto-discovers `codex` on macOS, Linux, and Windows including Microsoft Store `OpenAI.Codex`):

```bash
# 0. Verify environment and bundled anchors
python scripts/stylize.py --self-check

# 1. Transform ANY uploaded image (default: editorial mode, auto ratio, medium effort)
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --ratio 5:2

# 2. Pure architectural empty scene (remove people, keep space & objects)
python scripts/stylize.py \
  --input "/path/to/portrait_in_room.jpg" \
  --no-person \
  --ratio 5:2

# 3. Closer framing mode with custom direction note
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --mode faithful \
  --ratio 16:9 \
  --note "Make the storefront awning muted terracotta and cast two crisp diagonal shafts across the street"
```

Supported `--ratio` presets:
- `auto` *(default)* — picks the closest clean ratio to the input image (`5:2`, `16:9`, `3:2`, `1:1`, or `2:3`)
- `5:2` / `x` — X Article banner (`1535×614`, calm dark bottom-left safe zone for `𝕏 文章`)
- `wechat` / `2.35:1` — WeChat Official Account header (`1536×654`)
- `16:9` — Widescreen header (`1536×864`)
- `3:2` / `full` — Full landscape master (`1536×1024`)
- `1:1` — Square (`1024×1024`) · `2:3` / `portrait` — Vertical poster (`1024×1536`)

Speed/quality flag: `--effort low|medium|high` (default `medium`, ~2–3× faster than `xhigh`).

### Path B · OpenAI Images API（无 Codex CLI 时的通用 API 模式）
```bash
python scripts/stylize.py --backend openai --input "/path/to/user_image.jpg" --ratio 5:2
```

### Path C · Native Agent Image-Gen Tool
Load **both** the user's image and [assets/style_anchor_main.png](./assets/style_anchor_main.png) into context and apply the prompt blueprint in [references/restyle-guide.md](./references/restyle-guide.md).

---

## Mandatory Visual Quality Gate（交付前必检 5 项）

Inspect the final image visually before delivery:
1. **Zero Text & Zero Brand Logos**: Screens, laptop lids, storefronts, and signs are 100% blank.
2. **True Geometric Minimalism (Not a Photo Filter)**: Busy tiles, trusses, cloth wrinkles, and clutter are simplified into clean flat matte gouache/lithograph planes with uniform fine paper grain.
3. **Natural Posture & Tactful Face Abstraction**: Original human orientation feels natural (no forced twisting to face the wall, no pitch-black blob head, no uncanny photorealistic face).
4. **Bold Light Shafts & Substantial Terracotta Plane**: 1–3 crisp warm sunlit ivory shafts shape the space, and muted terracotta appears as one intentional architectural/furniture plane (5%–15% of frame), never an invisible speck.
5. **Clean Framing & Safe Zone**: Unclipped key anchors; for `5:2` X Article banners, calm dark slate-teal bottom-left corner and zero fish-eye distortion.

---

## License & Attribution

Licensed under **CC BY-NC-SA 4.0** (Personal / non-commercial use permitted; derivative updates must remain open-source under the same license with attribution to `rch618`; commercial use requires a separate commercial license). See [LICENSE](./LICENSE) and [NOTICE](./NOTICE).
