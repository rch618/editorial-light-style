---
name: editorial-light-style
description: >-
  Transform ANY single uploaded image (photo, portrait, product shot, scene,
  screenshot, or rough sketch) into a rich, text-free, New Yorker / Monocle
  architectural-light editorial illustration with fine tactile paper grain
  (deep slate petrol-teal shadows, warm sunlit ivory shafts, and restrained
  muted terracotta accents). Preserves the source image's natural framing,
  spatial depth, and human posture (no awkward forced head-turns, no pitch-black
  blob silhouettes). Supports Codex CLI built-in image_gen (no API key), OpenAI
  Images API, or native multimodal agent tools.
license: CC-BY-NC-SA-4.0
metadata:
  author: rch618
  repository: https://github.com/rch618/editorial-light-style
  version: "2.3.2"
---

# Editorial Light Style · 青曦纸画（一图转深青暖光棉纸杂志插画风）

Upload **any single image** (a photograph, portrait, street scene, workspace, product, screenshot, or sketch) and transform it into a cohesive, refined **architectural-light editorial illustration** inspired by *The New Yorker* and *Monocle*:

- **Rich Yet Restrained（简约但不简单）**: Preserves the uploaded image's authentic architectural depth, framing scale, and atmospheric richness while stripping out visual clutter, signage, text, and brand logos — never flattening the scene into an empty cartoon box.
- **Locked Palette & Dry-Paper Grain**: Deep slate petrol-teal shadows (`#182830` / `#223843`), sweeping warm sunlit ivory light shafts (`#F3EAD8`), and restrained muted terracotta accents (`#C4553A`) applied organically to existing elements in the photo, unified by fine tactile paper grain.
- **Natural Human Posture & Cohesive Matte-Painted Faces (v2.2)**: Preserves any person's **natural original posture and facing direction** (never twisting heads backward, never painting black mannequin blobs), while deliberately painting skin, hair, and features in the **exact same simplified 3–4 plane matte dry-pastel / gouache brushwork** as the room — soft implied eyes/brows, zero photographic skin pores or glossy eye highlights, zero "photo face pasted onto an illustration" mismatch.
- **Strictly Zero Text & Zero Brand Logos**: Wipes all street signs, UI overlays, watermarks, and laptop/device logos cleanly blank; when erasing large typography on a hero product label or magazine cover, replaces it with a balanced text-free geometric color-block panel in the locked palette rather than an awkward empty blank patch.

---

## Core Modes

### Mode 1 · One-Image Style Transfer（核心模式：上传任意一张图即可生成）
1. **Analyze the uploaded image visually**:
   - Keep the real subject, spatial structure, natural camera distance, and natural human orientation.
   - Strip 100% of text, signage, watermarks, brand logos, and distracting clutter.
   - Follow [references/restyle-guide.md](./references/restyle-guide.md) for portrait, street, product, and screenshot handling.
2. **Choose restyle mode**:
   - `direct` *(default — recommended)*: Rich tactile *New Yorker* editorial restyle — preserves the source photo's architectural depth, rich atmospheric character, and natural human posture/direction while converting lighting, palette, and paper-grain medium to match [assets/style_anchor_main.png](./assets/style_anchor_main.png).
   - `minimalist` *(optional)*: Edward Hopper radical geometric simplification — strips away wall patterns/micro-details and pulls the camera back for extreme negative space and a bold terracotta geometric plane.
   - `elevate` *(optional)*: Extracts core symbolic motifs to compose a fresh spacious visual metaphor.
   - Optional flag `--no-person`: Removes people cleanly for an empty architectural still-life.
3. **Dual-Reference Inputs**:
   - **Image 1 (Content, Framing & Posture Source)**: The user's uploaded image.
   - **Image 2 (Style, Grain & Palette Anchor ONLY)**: [assets/style_anchor_main.png](./assets/style_anchor_main.png) (or [assets/style_anchor_curtain.png](./assets/style_anchor_curtain.png)). Never copy unrelated anchor geometry (arches, dome lamp, auditorium steps, right-edge red wall) into Image 1's scene.

### Mode 2 · Concept-to-Image（纯文字主题直出）
When no input image is provided, craft a unified architectural light composition following [references/visual-dna.md](./references/visual-dna.md) with [assets/style_anchor_main.png](./assets/style_anchor_main.png) as style anchor.

---

## Execution Paths (Universal · Cross-Platform)

### Path A · Local OpenAI Codex CLI（首选 · 内置 `image_gen` 免 API Key）
Run [scripts/stylize.py](./scripts/stylize.py) (auto-discovers `codex` on macOS, Linux, and Windows including Microsoft Store `OpenAI.Codex`):

```bash
# 0. Verify environment and bundled anchors
python scripts/stylize.py --self-check

# 1. Transform ANY uploaded image (default: direct mode, auto ratio, medium effort)
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --ratio 5:2

# 2. Optional: Hopper ultra-minimalist geometric pull-back mode
python scripts/stylize.py \
  --input "/path/to/user_image.jpg" \
  --mode minimalist \
  --ratio 5:2

# 3. Optional: empty scene without people
python scripts/stylize.py \
  --input "/path/to/photo.jpg" \
  --no-person \
  --ratio 16:9
```

Supported `--ratio` presets:
- `auto` *(default)* — matches input aspect ratio (`5:2`, `16:9`, `3:2`, `1:1`, or `2:3`)
- `5:2` / `x` — X Article banner (`1535×614`, anti-fisheye reframing + dark bottom-left safe zone)
- `wechat` / `2.35:1` — WeChat header (`1536×654`) · `16:9` (`1536×864`) · `3:2` / `full` (`1536×1024`) · `1:1` (`1024×1024`) · `2:3` / `portrait` (`1024×1536`)

Reliability, lighting & speed flags: `--light auto|left|right|top|back` (default `auto`, adapts Tyndall beam angle to Image 1 instead of mechanically copying the anchor's upper-right diagonal), `--effort low|medium|high` (default `medium`), `--timeout 240`, `--retries 1`.

### Path B · OpenAI Images API（无 Codex CLI 时的通用 API 模式）
```bash
python scripts/stylize.py --backend openai --input "/path/to/user_image.jpg" --ratio 5:2
```

### Path C · Native Agent Image-Gen Tool
Load **both** the user's image and [assets/style_anchor_main.png](./assets/style_anchor_main.png) into context and apply the prompt blueprint in [references/restyle-guide.md](./references/restyle-guide.md).

---

## Mandatory Visual Quality Gate（交付前必检 5 项）

Inspect the final image visually before delivery:
1. **Zero Text & Zero Brand Logos**: Signage, screens, paper, and laptop lids are 100% blank.
2. **Natural Posture & Painterly Face Integration**: Human subjects keep their natural original facing direction (zero awkward head-turns, zero pitch-black mannequin heads), integrated seamlessly with soft painterly chiaroscuro shading and paper grain.
3. **Rich Depth Without Clutter**: Preserves atmospheric architecture, subtle texture, and depth while staying firmly in the locked deep slate petrol-teal + warm sunlit ivory + restrained muted terracotta palette.
4. **Zero Anchor Leakage**: No copied arches, dome lamps, auditorium stairs, or artificial right-edge red walls from the anchor image.
5. **Clean Framing & Safe Zone**: Zero fish-eye shrinking on wide crops; calm dark slate-teal bottom-left corner for `5:2` X Article badges.

---

## License & Attribution

Licensed under **CC BY-NC-SA 4.0** (Personal / non-commercial use permitted; derivative updates must remain open-source under the same license with attribution to `rch618`; commercial use requires a separate commercial license). See [LICENSE](./LICENSE) and [NOTICE](./NOTICE).
