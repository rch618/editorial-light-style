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
3. **Natural Human Posture & Soft Chiaroscuro Editorial Rendering（绝不强行扭头！）**:
   - **Always preserve the person's natural original facing direction and posture** from Image 1. NEVER awkwardly twist a front-facing or downward-looking person around to face the wall, and NEVER paint their head or hands solid pitch-black like a featureless shadow mannequin!
   - Instead, render the person naturally in the **exact same refined painterly dry-paper editorial brush style** as the surroundings:
     - Soften harsh photographic facial realism into tasteful, calm editorial brushwork (soft warm ivory rim light along hair/temple/shoulder + gentle cool slate-teal shadow subtly shading the eyes/cheek, simplified brow/glasses/beard shapes, zero hyper-sharp pores or photographic sheen).
     - If the person is already facing away or photographed from the side/back, keep that natural angle.
     - If the user wants no human presence at all, use `--no-person`.

---

## 2. Three Flexible Modes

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
