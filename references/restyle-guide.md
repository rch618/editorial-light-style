# One-Image Style Transfer Guide（任意上传图转绘指南 · v2.0）

This guide defines how to transform **any single uploaded image** into our **Edward Hopper × *The New Yorker* minimalist architectural-light illustration style** — achieving true artistic distillation rather than a mere color filter over a photograph.

---

## 1. Core Philosophy: Distillation, Not Filtering

When turning a real photo into `editorial-light-style`, apply **four disciplined creative moves**:

1. **Radical Geometric Simplification（狠做几何减法）**:
   - Strip away photorealistic micro-noise: decorative wall tiles, wallpaper patterns, tangled steel truss struts, dense window grids, realistic clothing folds, individual hair strands, cables, crowds, and surface clutter.
   - Rebuild walls, facades, tables, and garments as **clean, matte flat-plane gouache / dry-lithograph volumes** unified by continuous fine paper grain.
2. **Monumental Negative Space × Restrained Subject（大空间 × 小主体）**:
   - Pull the camera back from tight close-ups so the hero subject occupies **20%–35%** of the frame, surrounded by **55%+** serene deep slate petrol-teal architectural breathing room.
3. **Crisp Architectural Light Shafts + Substantial Terracotta Plane（硬边暖光柱 + 陶土红成块落地）**:
   - Replace flat ambient lighting with **1–3 crisp diagonal warm sunlit ivory shafts or overhead lamp cones** (`#F3EAD8`).
   - Assign muted terracotta-rust (`#C4553A`) to **one substantial architectural plane or hero object** (~5%–15% of canvas — a wall panel, doorway, curtain, awning, or armchair), never shrinking it to a tiny unnoticeable trinket.
4. **Natural Posture · Editorial Face Abstraction（不强行扭头，也不涂黑头！）**:
   - **Preserve the subject's natural facing direction and posture** from Image 1 whenever possible (never awkwardly twist a front-facing seated/standing person to face a wall!).
   - Avoid uncanny AI faces through **three authentic *New Yorker* / Edward Hopper techniques**:
     - **Architectural pull-back**: At 20%–35% scene scale, facial features naturally simplify into calm minimalist shapes.
     - **Simplified matte light-shadow planes**: Render the face as 2–3 flat, understated matte color planes (a warm sunlit cheek/forehead edge + soft cool slate-teal shadow veiling the eyes and lower face; keep subtle silhouette cues like hair shape, glasses rim, or beard geometry, with **zero photorealistic eyes, pupils, nostrils, or wrinkles**).
     - **Light-shadow veil**: Let a crisp shaft of light or cast architectural shadow slice gracefully across the subject's shoulder/brow.
   - If the user passes `--no-person`, remove human figures completely and tell the story through the illuminated space and remaining objects alone.

---

## 2. Input-Type Translation Matrix

| Uploaded Image Type | How `editorial` Mode (v2.0 Default) Distills It |
| --- | --- |
| **Urban Street / Architecture / Crowded Venue** | Delete 100% of signs, logos, cables, tiny window panes, and steel truss clutter. Simplify buildings into monolithic deep slate-teal geometric slabs with bold sunlit ivory planes, one clean muted terracotta awning/facade, wide calm streets, and a handful of tiny minimalist silhouettes. |
| **Front-Facing Portrait / Person Working Indoors** | **Keep the person's natural facing posture** — do NOT twist them backward and do NOT paint their head solid pitch-black! Pull the camera back into a quiet, spacious minimalist architectural room (strip busy wallpaper/mosaic tiles completely); render the person in simplified flat matte planes with soft shadow veiling their eyes and warm light grazing their shoulder; make one full wall panel, curtain, or chair muted terracotta; wipe all laptop/device lids 100% blank. |
| **Close-Up Product / Desk Still-Life** | Pull back slightly into a serene matte table + dark slate-teal backdrop; simplify 1–3 hero objects into clean unbranded geometric forms illuminated by one crisp warm overhead lamp cone or diagonal beam, with one bold terracotta accent surface/object. |
| **Screenshot / Article Card / Poster** | Remove 100% of text, UI chrome, badges, and borders; reconstruct the underlying visual motif as a spacious, text-free architectural light composition. |
| **Rough Sketch / Layout Wireframe** | Keep the user's spatial block rhythm and transform lines into monumental flat-plane paper-grain architecture with sweeping ivory light shafts. |

---

## 3. Dual-Reference Prompt Blueprint (For Native Agent `image_gen` Calls)

```text
Reimagine Image 1 (user's uploaded content/posture source) as a minimalist architectural-light editorial illustration in the exact visual medium of Image 2 (style_anchor_main.png — Style, Grain & Color Palette Anchor ONLY), inspired by Edward Hopper and The New Yorker / Monocle feature artwork.

- From Image 1 (Content & Natural Posture Source): Keep the core subject, key objects, and natural posture/facing direction, but apply RADICAL GEOMETRIC SIMPLIFICATION — remove busy photo micro-details (mosaic tiles, wallpaper patterns, truss rods, realistic cloth wrinkles, individual hair strands, crowds, cables) and pull the camera back so the subject sits comfortably at ~20%–35% scale inside spacious calm architecture.
- From Image 2 (Style, Grain & Palette Anchor ONLY): Match the flat-plane matte gouache / dry lithograph texture, fine continuous paper grain, crisp sweeping warm sunlit ivory light shafts (#F3EAD8), deep slate petrol-teal shadow architecture (#182830 / #223843), and one substantial muted terracotta-rust plane (#C4553A, ~5%–15% of canvas applied organically to ONE wall, curtain, awning, door, or hero furniture piece inside Image 1). NEVER copy Image 2's curved ceiling arches, hanging dome lamp, auditorium steps, or right-edge red wall.
- Hard Constraints:
  1. STRICTLY ZERO TEXT & ZERO BRAND LOGOS: Leave all signs, screens, paper, and laptop lids completely blank.
  2. NATURAL POSTURE · EDITORIAL FACE ABSTRACTION: Do NOT force a front-facing person to twist around backward, and do NOT paint their head solid pitch-black. Keep their natural facing direction at architectural scene scale, rendering the face purely as 2–3 calm matte light-and-shadow color planes (soft slate shadow veiling the eyes, warm ivory rim light, zero photorealistic facial features).
  3. SAFE FRAMING: Maintain natural imposing architectural scale without fish-eye shrinking; keep the bottom-left corner calm dark slate-teal.
```
