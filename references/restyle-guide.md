# One-Image Style Transfer Guide（任意上传图转绘指南 · v2.1）

This guide defines how to transform **any single uploaded image** into our rich, tactile **New Yorker / Monocle architectural-light editorial illustration style** — preserving the depth and character of the original scene while unifying lighting, palette, and dry-paper grain.

---

## 1. Core Principles（简约但不简单）

1. **Preserve Authentic Depth & Architectural Richness**:
   - Keep the recognizable spatial structure, architectural character, and natural scale of the uploaded photo. Do **not** strip an interesting room or street down into a barren, empty flat-color box.
   - Remove genuine visual noise: text signs, billboards, brand logos, watermarks, UI borders, and cluttered foreground trash.
2. **Transform Lighting, Palette & Tactile Medium**:
   - Unify the scene in **deep slate petrol-teal shadows (`#182830` / `#223843`)**, **warm sunlit ivory directional light beams (`#F3EAD8`)**, and **restrained muted terracotta-rust accents (`#C4553A`)** applied organically to existing surfaces or objects inside the uploaded photo (an awning, vase, armchair, door frame, or drapery).
   - Coat the entire artwork in consistent, fine **painterly dry-paper / lithograph grain**.
   - **Strict Anti-Leakage**: NEVER copy unrelated objects from `style_anchor_main.png` (such as curved ceiling arches, hanging dome lamps, auditorium steps, or an artificial right-edge red wall).
3. **Natural Human Posture & Cohesive Matte-Painted Faces（v2.2 人脸专项优化 · 不扭头、不黑头、不留照片级写实脸）**:
   - **Always preserve natural orientation**: Keep the person's natural original facing direction and posture from Image 1 (never twist a frontal person to face the wall; never paint their head solid pitch-black).
   - **Unify the face into the exact same matte dry-pastel / gouache illustration medium** as the architecture — eliminating the "photographic face pasted onto a painted room" mismatch:
     - **3–4 calm matte tonal planes only**: Paint skin and hair as clean simplified color planes (warm sunlit ivory highlight + muted terracotta-ochre midtone + cool slate-teal shadow across the far cheek/eye socket), coated in the **same visible fine dry-paper grain** as the walls.
     - **Economy of facial features**: Retain natural likeness rhythm (head contour, hair mass, glasses rim, beard/jawline silhouette, calm natural expression), while **simplifying eyes, eyelashes, and mouth into understated, soft painterly strokes/shadows** — strictly **zero photographic skin pores, zero glossy wet eye highlights, zero hyper-detailed hair strands**.
     - **Chiaroscuro veil**: Use directional warm ivory rim light vs. gentle cool slate-teal half-shadow across the face so even direct front-facing portraits feel poetic, timeless, and completely free of AI uncanny valley.
     - For extreme tight close-up selfies, add modest editorial breathing room (~15%–20% space around head and shoulders) so light shafts and environment frame the figure naturally without shrinking them to a tiny dot.

---

## 2. Universal Subject Translation Matrix（全题材适配指南 · v2.3）

| Uploaded Subject Type | Special Editorial Rule |
| --- | --- |
| **Urban Street / Architecture / Interior** | Strip signs, cables, and brand logos; preserve spatial depth; place muted terracotta on one existing awning, curtain, brick, or furniture piece. |
| **Portraits & People (Frontal or Action)** | Keep natural original facing posture (zero forced head-turns, zero pitch-black heads); unify skin, hair, and eyes into 3–4 matte dry-pastel planes with continuous paper grain. |
| **Bright-White Flat-Lay / Overhead Food & Product** | **Dark-Ground Conversion + Appetizing Warm Guard**: Decisively transform bright white marble/studio tabletops into **deep matte slate petrol-teal (`#182830`/`#223843`)** so the mood stays cohesive across the whole style family — while keeping edible food (waffles, honey, pastries, berries, coffee) warm, golden-ivory, ochre, and muted terracotta (**never tint food green-blue!**). |
| **Nature / Mountains / Ocean / Forests** | Preserve grand natural scale and water/snow reflections; sweep warm sunlit ivory beams across peaks or mist, cool shadows into deep petrol-teal, and place restrained terracotta on one organic element (cabin window frame, boat sail, autumn leaves, or ridge glow). |
| **Pets & Animals** | **Eliminate shallow-camera bokeh blur & floating blank frames**: Dissolve messy background posters/wall clutter completely into calm deep slate petrol-teal shadow walls (never leave weird blank empty frames floating behind the pet!). Replace blurry out-of-focus foreground paws/ledges with crisp, tactile dry-pastel brushwork, strong deep-teal vs. warm-ivory window beam contrast, and calm luminous illustrated eyes. |
| **Retro Objects / Close-Up Macro Products** | **Anti-Macro-Photo & Smart Erasure**: Do NOT copy shallow DSLR lens bokeh or photorealistic glossy leather/pebbled-plastic micro-texture — paint leather, fabric mesh, and chrome in crisp, deliberate matte gouache & archival cotton-rag lithograph planes. Wipe all dial numbers, magazine titles, and cover faces cleanly: turn dials into subtle **number-free minimalist concentric ticks**, and turn underlying magazines/books into **tasteful text-free abstract geometric color-block covers** (never an awkward, raw blank white sheet!). |

## 3. Three Flexible Modes

| Mode | Best For | Visual Behavior |
| --- | --- | --- |
| `direct` *(default)* | Almost all real photos (streets, offices, portraits, workspaces, products) | Keeps rich architectural depth, character, framing scale, and natural human posture; transforms medium, chiaroscuro light beams, palette, and paper grain cleanly with zero text/logos. |
| `minimalist` | Ultra-clean conceptual covers (Edward Hopper pull-back style) | Strips micro-textures (tiles, trusses, cloth folds), pulls camera back for 55%+ architectural negative space, and anchors one large geometric terracotta plane. |
| `elevate` | Turning a rough idea/photo into a symbolic cover | Extracts only key symbolic objects and invents a fresh spacious architectural light composition. |

---

## 3. Dual-Reference Prompt Blueprint (For Native Agent `image_gen` Calls)

```text
Transform Image 1 (user's uploaded content, framing & posture source) into a rich, tactile New Yorker / Monocle editorial illustration matching the visual medium of Image 2 (style_anchor_main.png — Style, Grain & Color Palette Anchor ONLY).

- From Image 1 (Content & Natural Posture Source): Preserve the core subject, authentic architectural depth, atmospheric room/street character, and natural human posture/facing direction. Do NOT strip the scene into a barren empty box, and do NOT force a front-facing person to twist around backward.
- From Image 2 (Style, Grain & Palette Anchor ONLY): Match its refined painterly matte illustration texture, continuous fine dry-paper grain, crisp warm sunlit ivory light shafts (#F3EAD8), deep slate petrol-teal shadow palette (#182830 / #223843), and restrained muted terracotta-rust accents (#C4553A) applied organically to existing elements inside Image 1. NEVER copy Image 2's curved ceiling arches, hanging dome lamp, auditorium steps, or right-edge red wall.
- Hard Constraints:
  1. STRICTLY ZERO TEXT & ZERO BRAND LOGOS: Wipe all street signs, screens, paper, and laptop lids completely blank.
  2. NATURAL POSTURE · PAINTERLY EDITORIAL FACE INTEGRATION: Keep any person's original facing direction and pose intact (zero forced head-turns, zero solid pitch-black mannequin heads). Render faces with restrained, cohesive painterly editorial brushwork and gentle chiaroscuro shading — warm rim light and soft cool slate-teal shadow across the features so they feel calm, artistic, and never photorealistic or uncanny.
  3. ANTI-FISHEYE SAFE FRAMING: Keep natural imposing architectural scale without miniature panoramic shrinking; leave the bottom-left corner calm dark slate-teal for platform badges.
```
