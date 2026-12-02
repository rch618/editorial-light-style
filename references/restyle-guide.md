# One-Image Style Transfer Guide（任意上传图转绘指南）

This guide explains how to translate **any single image uploaded by a user** into the locked `editorial-light-style` aesthetic without losing the soul of the original image or introducing visual defects.

---

## 1. Input-Type Translation Matrix

| Uploaded Image Type | What to Preserve | What to Transform / Remove |
| --- | --- | --- |
| **Real-world Scene / Street / Venue / Office** | Overall architectural geometry, spatial depth, main light direction, signature furniture or landmarks. | Strip signage, brand logos, messy cables, crowds, and clutter; convert walls into deep slate petrol-teal (`#182830`), sunlight/lamps into warm ivory beams (`#F3EAD8`), and pick one vertical element as the muted terracotta accent (`#C4553A`). |
| **Portrait / Person Photo / Existing Cover with Face** | The subject's *story/context* (desk, workspace, stage, outdoor path, posture/vibe) and left-right spatial balance. | **Never keep a close-up realistic face — and never paint a medium/close figure's head solid pitch-black like a featureless mannequin.** Naturally rotate the camera to a calm **back-view or three-quarter rear over-the-shoulder angle** (natural hair, clothing, and shaded hands visible, face turned cleanly away) or pull back to a tiny distant atmospheric figure in deep shadow. Wipe all laptop/device logos blank and remove all overlay text. |
| **Product / Object / Desk Still-Life** | The silhouette and placement of 1–3 hero objects. | Simplify busy labels/branding into clean blank geometric surfaces; stage the objects under a single dramatic warm ivory light cone against quiet deep slate-teal space with one terracotta surface edge. |
| **Screenshot / Article Card / Poster with Text** | The visual motif behind the card (if any) and the emotional mood. | Delete **100% of text, UI badges, borders, buttons, and watermarks**. Reimagine the underlying scene as a pure text-free editorial artwork. |
| **Rough Sketch / Wireframe / Layout Draft** | Exact block placement and left-to-right visual flow drawn by the user. | Elevate rough lines into monumental, textured architectural volumes bathed in warm ivory light shafts with fine paper grain. |

---

## 2. Two Restyle Modes

### A. `direct` Mode (Default — Faithful Restyle)
- Keeps the recognizable spatial structure and core subject(s) of the uploaded image.
- Replaces photography, harsh colors, clutter, faces, and text with our exact *New Yorker / Monocle* architectural paper-grain medium and three-color palette.

### B. `elevate` Mode (Editorial Metaphor Upgrade)
- Extracts the emotional contrast or symbolic objects from the uploaded image.
- Rebuilds the scene into a spacious, poetic architectural composition (for example: left lamp -> right sweeping light beams, progressive portals of light, or curtain-divided backstage vs. spotlight contrast).

---

## 3. Dual-Reference Prompt Blueprint (For Native Agent `image_gen` Calls)

When invoking an image-generation/editing tool directly inside any agent:

```text
Transform Image 1 (user's uploaded content/structure source) into the exact editorial illustration style of Image 2 (style_anchor_main.png — Style, Texture & Color Palette Anchor ONLY).

- From Image 1 (Content Source): Preserve the core subject, spatial depth, and main compositional layout, simplifying cluttered background details into clean monumental architectural forms.
- From Image 2 (Style Anchor ONLY): Match the exact mid-century-meets-modern New Yorker / Monocle architectural illustration aesthetic, fine tactile dry-paper grain, dramatic soft geometric light beams, and exact three-color palette: deep slate petrol-teal shadows (#182830 / #223843), warm sunlit ivory light (#F3EAD8), and one restrained muted terracotta-rust accent (#C4553A). NEVER copy Image 2's arched ceiling beams, hanging dome lamp, auditorium steps, or right-edge red wall into Image 1's scene — apply the terracotta accent organically to ONE existing object or surface inside Image 1 (e.g., an armchair, awning, vase, door frame, or coat).
- Hard Constraints:
  1. STRICTLY ZERO TEXT & ZERO BRAND LOGOS: Remove all words, letters, numbers, laptop/device logos, signage, and watermarks; leave screens, paper, and hardware lids completely blank.
  2. NATURAL FACE-FREE HUMAN FRAMING: Never render visible close-up faces AND never paint a medium-shot person's head solid pitch-black like a mannequin. Reframe any person from a natural back-view or three-quarter rear angle (hair and clothing rendered naturally, face turned away) or as a tiny distant figure in deep shadow.
  3. ANTI-FISHEYE WIDE REFRAMING: When adapting a taller/square photo into an ultra-wide 5:2 banner, do NOT shrink the subject into a miniature panoramic strip or invent repetitive stretched buildings on the margins; keep natural architectural scale and expand left/right space with calm dark shadow or quiet wall planes.
  4. SAFE FRAMING: Keep all essential visual anchors comfortably inside the target aspect ratio safe band, with calm uncluttered dark slate-teal space in the bottom-left corner.
```
