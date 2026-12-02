# Visual DNA Specification

This document defines the exact aesthetic grammar anchored by [assets/style_anchor_main.png](../assets/style_anchor_main.png) and [assets/style_anchor_curtain.png](../assets/style_anchor_curtain.png).

---

## 1. Locked Color Palette

| Role | Hex Reference | Visual Weight & Usage |
| --- | --- | --- |
| **Primary Shadow Base · Deep Slate Petrol-Teal** | `#182830` / `#223843` | ~55%–65% of canvas. Architectural walls, quiet shadows, negative space, dark bottom-left badge area. |
| **Primary Illumination · Warm Sunlit Ivory** | `#F3EAD8` / `#E9D7B7` | ~25%–35% of canvas. Sweeping shafts of light, lamp cones, illuminated floors, paper surfaces, visual pathways. |
| **Restrained Accent · Muted Terracotta Rust** | `#C4553A` / `#B84A32` | ~5%–15% of canvas. One single architectural wall, doorway frame, or tall vertical curtain accent — never overused. |
| **Mid-Tone Ink · Cool Slate Gray** | `#101B21` / `#2E434D` | Cast shadows, subtle architectural arches, steps, minimalist furniture, distant silhouettes. |

### Forbidden Visual Drift
- No electric neon blues, harsh orange-blue gaming gradients, cyberpunk purples, or stark clinical pure white.
- No glossy 3D plastic reflections, anime cel-shading, or raw smartphone photograph realism.
- No text, captions, numbers, brand marks, or readable screen content anywhere in the frame.

---

## 2. Medium, Texture & Lighting Grammar

- **Editorial Medium**: Mid-century-meets-modern architectural narrative illustration in the lineage of *The New Yorker*, *Monocle*, and *Bloomberg Businessweek* feature artwork.
- **Surface Grain**: Continuous, fine dry-media paper tooth / gentle lithograph stipple grain across both shadows and light beams.
- **Light Geometry**: Shape the entire mood through **large architectural light planes** — diagonal overhead spotlights, warm pendant lamp cones, doorway light spills, and calm floor reflections. Simplify small clutter into serene geometric volumes.
- **Human Presence**: Keep humans minimal, distant, and faceless (calm back-view or tiny silhouette seated/standing within monumental architecture). Never render recognizable facial features.

---

## 3. Aspect Ratio & Framing Specs

When generating on a landscape `1536×1024` master canvas for wide banner crops, keep all essential focal anchors (lamp mounts, table/chair legs, silhouettes, key light origins) inside the **central vertical safe band (`20%–80%`)**:

| Preset | Aspect Ratio | Output Size | Framing Guidance |
| --- | --- | --- | --- |
| `5:2` / `x` | `2.5 : 1` | `1535 × 614` | Calm dark slate-teal in bottom-left `22% × 25%` corner for platform badges (`𝕏 文章`). |
| `wechat` / `2.35:1` | `2.35 : 1` | `1536 × 654` | Keep the core focal balance readable even if center-cropped to `1:1` in feed previews. |
| `16:9` | `16 : 9` | `1536 × 864` | Balanced editorial widescreen with generous vertical headroom. |
| `3:2` / `full` | `3 : 2` | `1536 × 1024` | Full uncropped editorial master. |
| `1:1` | `1 : 1` | `1024 × 1024` | Centered architectural composition for square cards/avatars. |
| `2:3` / `portrait` | `2 : 3` | `1024 × 1536` | Vertical magazine poster framing with tall light beams descending from top. |
