#!/usr/bin/env python3
"""Transform any single uploaded image (or text concept) into the Editorial Light Style (v2.0).

Supports:
  - Backend 1 (default): Local OpenAI Codex CLI built-in `image_gen` (no OPENAI_API_KEY required; works on macOS, Linux, and Windows)
  - Backend 2 (`--backend openai`): OpenAI Images API (`OPENAI_API_KEY` required)
"""

from __future__ import annotations

import argparse
import base64
import glob
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys


SKILL_ROOT = Path(__file__).resolve().parents[1]
ASSETS_DIR = SKILL_ROOT / "assets"

ANCHORS = {
    "main": ASSETS_DIR / "style_anchor_main.png",
    "curtain": ASSETS_DIR / "style_anchor_curtain.png",
}

RATIO_SPECS = {
    "5:2": {"label": "5:2 X Article banner", "width": 1535, "height": 614, "master": "1536x1024", "suffix": "5x2"},
    "x": {"label": "5:2 X Article banner", "width": 1535, "height": 614, "master": "1536x1024", "suffix": "5x2"},
    "wechat": {"label": "2.35:1 WeChat header", "width": 1536, "height": 654, "master": "1536x1024", "suffix": "wechat"},
    "2.35:1": {"label": "2.35:1 WeChat header", "width": 1536, "height": 654, "master": "1536x1024", "suffix": "wechat"},
    "16:9": {"label": "16:9 widescreen", "width": 1536, "height": 864, "master": "1536x1024", "suffix": "16x9"},
    "3:2": {"label": "3:2 landscape", "width": 1536, "height": 1024, "master": "1536x1024", "suffix": "3x2"},
    "full": {"label": "3:2 uncropped master", "width": 1536, "height": 1024, "master": "1536x1024", "suffix": "full"},
    "1:1": {"label": "1:1 square", "width": 1024, "height": 1024, "master": "1024x1024", "suffix": "1x1"},
    "2:3": {"label": "2:3 portrait", "width": 1024, "height": 1536, "master": "1024x1536", "suffix": "2x3"},
    "portrait": {"label": "2:3 portrait", "width": 1024, "height": 1536, "master": "1024x1536", "suffix": "2x3"},
}


def find_codex_exe() -> Path | None:
    """Locate codex executable dynamically across macOS, Linux, and Windows."""
    for name in ("codex", "codex.exe"):
        found = shutil.which(name)
        if found:
            return Path(found)

    if platform.system() == "Windows":
        winapps = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "WindowsApps"
        candidates = sorted(
            glob.glob(str(winapps / "OpenAI.Codex_*" / "app" / "resources" / "codex.exe")),
            reverse=True,
        )
        if candidates:
            return Path(candidates[0])
        try:
            ps = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-AppxPackage OpenAI.Codex | Sort-Object Version -Descending | Select-Object -First 1).InstallLocation",
                ],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
            loc = ps.stdout.strip()
            if loc:
                exe = Path(loc) / "app" / "resources" / "codex.exe"
                if exe.exists():
                    return exe
        except Exception:
            pass
    else:
        mac_app = Path("/Applications/Codex.app/Contents/Resources/codex")
        if mac_app.exists():
            return mac_app
    return None


def get_image_aspect(image_path: Path) -> float | None:
    """Return width/height aspect ratio of an input image if Pillow is available."""
    try:
        from PIL import Image
    except ImportError:
        return None
    with Image.open(image_path) as img:
        w, h = img.size
    return (w / h) if h > 0 else None


def infer_ratio_from_image(image_path: Path) -> str:
    """Choose the closest preset aspect ratio matching an input image."""
    aspect = get_image_aspect(image_path)
    if aspect is None:
        return "3:2"
    if aspect >= 2.15:
        return "5:2"
    if aspect >= 1.65:
        return "16:9"
    if aspect >= 1.2:
        return "3:2"
    if aspect >= 0.85:
        return "1:1"
    return "2:3"


def build_prompt(
    *,
    input_image: Path | None,
    anchor_path: Path,
    mode: str,
    no_person: bool,
    note: str | None,
    concept: str | None,
    out_dir: Path,
    base_name: str,
    ratio_key: str,
    variants: int,
    for_codex: bool,
) -> str:
    spec = RATIO_SPECS[ratio_key]
    w, h, suffix, master = spec["width"], spec["height"], spec["suffix"], spec["master"]
    need_crop = f"{w}x{h}" != master
    target_aspect = w / h
    input_aspect = get_image_aspect(input_image) if input_image else None
    wide_expansion = bool(input_aspect and (target_aspect / input_aspect >= 1.4))

    if input_image is not None:
        if mode == "editorial":
            mode_instruction = (
                "Reimagine Image 1 using RADICAL GEOMETRIC SIMPLIFICATION and MONUMENTAL NEGATIVE SPACE "
                "(inspired by Edward Hopper and The New Yorker / Monocle minimalist editorial art — NOT a photorealistic color filter!). "
                "Keep Image 1's recognizable story, key objects, and natural posture/facing direction, but pull the camera back so the core subject sits gracefully at ~20%–35% scale surrounded by 55%+ serene architectural negative space. "
                "Strip away ALL noisy photorealistic micro-details (mosaic tiles, wallpaper patterns, steel truss rods, dense small window grids, realistic shirt wrinkles, individual hair strands, cluttered props) and rebuild walls, facades, furniture, and garments into clean, flat-plane matte gouache / dry-lithograph geometric masses."
            )
        elif mode == "faithful":
            mode_instruction = (
                "Preserve Image 1's spatial structure, framing, and natural subject posture while simplifying messy micro-details "
                "and transforming its medium, lighting, surface grain, and palette into Image 2's flat matte editorial illustration style."
            )
        else:  # elevate
            mode_instruction = (
                "Extract the core symbolic objects and emotional contrast from Image 1, and freely re-compose them into a serene, spacious architectural light metaphor in the exact minimalist flat-plane style of Image 2."
            )

        source_block = f"""### Dual-Image Roles:
- **Image 1 (`{input_image.name}` — Content & Posture Source)**: {mode_instruction}
- **Image 2 (`{anchor_path.name}` — Style, Grain & Color Palette Anchor ONLY)**: Match its exact flat-plane matte gouache / dry lithograph illustration aesthetic, continuous fine paper grain, crisp sweeping warm sunlit ivory light shafts, and exact three-color palette (**deep slate petrol-teal `#182830`/`#223843` shadow architecture, warm sunlit ivory `#F3EAD8` crisp light beams, and ONE substantial muted terracotta-rust plane `#C4553A` occupying ~5%–15% of the frame**). **STRICT ANTI-LEAKAGE**: NEVER copy Image 2's curved ceiling arches, hanging dome lamp, auditorium steps, or right-edge wall into Image 1's scene — instead apply the substantial muted terracotta plane organically to ONE major existing wall panel, curtain, doorway, awning, or hero furniture piece inside Image 1 (never shrink terracotta down to a tiny invisible trinket)."""
    else:
        source_block = f"""### Style Reference Role:
- **Image 1 (`{anchor_path.name}` — Style, Grain & Color Palette Anchor ONLY)**: Match its exact Edward Hopper × *The New Yorker* / *Monocle* minimalist architectural illustration aesthetic, flat matte gouache planes, continuous fine paper grain, crisp diagonal warm sunlit ivory light shafts (`#F3EAD8`), deep slate petrol-teal architectural shadows (`#182830`/`#223843`), and one substantial muted terracotta-rust plane (`#C4553A`, ~5%–15% of frame). Create an original unified composition for the concept below without copying unrelated objects from the anchor."""

    extra_block = ""
    if concept:
        extra_block += f"\n\n### Visual Concept:\n{concept.strip()}"
    if note:
        extra_block += f"\n\n### User Direction Note:\n{note.strip()}"

    if no_person:
        human_rule = (
            "**PURE EMPTY ARCHITECTURE (`--no-person`)**: Remove all human figures completely and render a quiet, poetic architectural still-life "
            "using only the space, furniture, hero objects, and sweeping warm light beams."
        )
    else:
        human_rule = (
            "**NATURAL POSTURE · HOPPER / NEW YORKER FACE ABSTRACTION (DO NOT TWIST HEADS, DO NOT PAINT BLACK BLOB HEADS)**: "
            "Preserve the person's **natural original posture and facing direction** from Image 1 — NEVER awkwardly force a front-facing person to turn backward or face a wall, and NEVER paint their head or hands solid pitch-black like a featureless shadow mannequin! "
            "Instead, combine (a) architectural camera pull-back (~20%–35% figure scale inside generous space) with (b) restrained flat-plane editorial abstraction: render the face strictly as 2–3 calm, matte geometric light-and-shadow color planes (soft cool slate-teal shadow gently veiling the eyes/brow, warm sunlit ivory rim along hair/cheek/shoulder, clean simplified silhouette cues for hair/glasses/beard, ZERO photorealistic eyes, pupils, nostrils, or skin pores)."
        )

    if wide_expansion:
        safe_band = (
            f"Image 1 is significantly taller than the target wide `{w}x{h}` ({spec['label']}). "
            f"**ANTI-FISHEYE WIDE REFRAMING**: Do NOT squeeze the entire tall scene into a miniature panoramic strip and do NOT invent repetitive cloned buildings along the left/right edges. Keep calm, monumental architectural scale in the central horizontal band of `{master}`, letting tall architectural slabs crop cleanly at the top edge if natural, and expand left/right breathing room with quiet deep-teal negative-space walls or clean shadow planes."
        )
    elif need_crop:
        safe_band = f"Keep all key visual anchors (lamp mounts, furniture bases, figures, key light origins) comfortably inside the central horizontal safe band of `{master}` so cropping to `{w}x{h}` ({spec['label']}) clips nothing important."
    else:
        safe_band = f"Compose cleanly for `{w}x{h}` ({spec['label']}) with generous architectural breathing room."

    core_prompt = f"""{source_block}{extra_block}

### Universal Hard Constraints:
1. **STRICTLY ZERO TEXT & ZERO BRAND LOGOS**: Remove ALL text, Chinese characters, English letters, numbers, UI overlays, signage, watermarks, and hardware logos (keep storefronts, signs, paper, screens, and laptop lids 100% blank).
2. **RADICAL GEOMETRIC SIMPLIFICATION & HERO LIGHT SHAFTS**: Never produce a "photo with a vintage filter". Eliminate busy wall tiles, steel truss rods, realistic cloth wrinkles, and micro-clutter. Shape the entire composition with **1–3 crisp, dramatic diagonal warm sunlit ivory light beams or lamp cones** cutting cleanly across matte deep slate-teal planes, balanced by **one substantial muted terracotta plane (5%–15% of canvas)** and uniform fine dry-paper grain.
3. {human_rule}
4. **FRAMING & BADGE SAFE ZONE**: {safe_band} Keep the bottom-left corner calm dark slate-teal without clutter so platform overlays sit cleanly."""

    if not for_codex:
        return core_prompt

    if variants == 1:
        deliverables = f"- `{base_name}_full.png` ({master} master)"
        if need_crop:
            deliverables += f"\n- `{base_name}_{suffix}.png` ({w}x{h} {spec['label']})"
    else:
        lines = []
        for idx in range(1, variants + 1):
            lines.append(f"- `{base_name}_v{idx}_full.png` ({master} master)")
            if need_crop:
                lines.append(f"- `{base_name}_v{idx}_{suffix}.png` ({w}x{h} {spec['label']})")
        deliverables = "\n".join(lines)

    crop_step = (
        f"\n3. Use Python (`Pillow`) to crop each master to exact `{w}x{h}` (`{spec['label']}`), choosing the optimal vertical crop `(0, top, {w}, top + {h})` after visual inspection so nothing important is cut off.\n4. Visually verify every cropped `*_{suffix}.png` with `view_image`."
        if need_crop
        else ""
    )

    return f"""Use your built-in `image_gen` tool (default built-in mode — do NOT use `scripts/image_gen.py` or require `OPENAI_API_KEY`) to produce {variants} artwork(s) using the attached image(s).
Fast-path rule: All style specs and output paths are self-contained below; do NOT waste turns re-reading `SKILL.md` files — inspect the attached image(s) and call built-in `image_gen` directly.

{core_prompt}

### Validation & Output Deliverables (save in `{out_dir}`):
1. Inspect every generated master with `view_image` to verify: strictly zero text/logos, genuine flat-plane geometric minimalism (not a detailed photo filter!), natural un-twisted human posture with subtle light-shadow facial abstraction (no pitch-black mannequin head), substantial terracotta plane (5%–15%), crisp light shafts, zero anchor geometry leakage, and unclipped framing. Refine once only if a real defect appears.
2. Copy/save deliverables into `{out_dir}`:
{deliverables}{crop_step}
5. Report all saved file paths clearly.
"""


def center_crop_to_ratio(src_path: Path, dst_path: Path, target_w: int, target_h: int) -> None:
    from PIL import Image

    with Image.open(src_path) as img:
        w, h = img.size
        target_ratio = target_w / target_h
        current_ratio = w / h
        if current_ratio > target_ratio:
            new_w = int(round(h * target_ratio))
            left = max(0, (w - new_w) // 2)
            cropped = img.crop((left, 0, left + new_w, h))
        else:
            new_h = int(round(w / target_ratio))
            top = max(0, (h - new_h) // 2)
            cropped = img.crop((0, top, w, top + new_h))
        if cropped.size != (target_w, target_h):
            cropped = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
        cropped.save(dst_path, format="PNG")


def run_openai_backend(
    *,
    prompt: str,
    input_image: Path | None,
    anchor_path: Path,
    out_dir: Path,
    base_name: str,
    ratio_key: str,
    variants: int,
    model: str,
) -> int:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: OPENAI_API_KEY environment variable is not set.", file=sys.stderr)
        return 4
    try:
        from openai import OpenAI
    except ImportError:
        print("ERROR: Python package 'openai' is required for --backend openai (`pip install openai`).", file=sys.stderr)
        return 5

    spec = RATIO_SPECS[ratio_key]
    w, h, suffix, master = spec["width"], spec["height"], spec["suffix"], spec["master"]
    need_crop = f"{w}x{h}" != master

    client = OpenAI(api_key=api_key)
    ref_paths = [input_image, anchor_path] if input_image else [anchor_path]

    handles = [open(p, "rb") for p in ref_paths]
    try:
        resp = client.images.edit(
            model=model,
            image=handles if len(handles) > 1 else handles[0],
            prompt=prompt,
            size=master,
            n=variants,
        )
    finally:
        for fh in handles:
            fh.close()

    for idx, item in enumerate(resp.data, start=1):
        b64 = getattr(item, "b64_json", None)
        if not b64:
            print(f"ERROR: Missing b64_json in API response for item {idx}.", file=sys.stderr)
            return 6
        stem = base_name if variants == 1 else f"{base_name}_v{idx}"
        full_path = out_dir / f"{stem}_full.png"
        full_path.write_bytes(base64.b64decode(b64))
        print(f"Saved master: {full_path}")
        if need_crop:
            cropped_path = out_dir / f"{stem}_{suffix}.png"
            center_crop_to_ratio(full_path, cropped_path, w, h)
            print(f"Saved {spec['label']}: {cropped_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check", action="store_true", help="Verify environment, Codex CLI, anchors, and Pillow")
    parser.add_argument("--backend", choices=["codex", "openai"], default="codex", help="Generation backend")
    parser.add_argument("--model", default="gpt-image-1", help="OpenAI model name when using --backend openai")
    parser.add_argument("--input", type=Path, help="Path to user's uploaded image to transform into this style")
    parser.add_argument("--concept", help="Text concept when generating without an input image")
    parser.add_argument("--note", help="Optional extra direction note when restyling an input image")
    parser.add_argument(
        "--mode",
        choices=["editorial", "faithful", "elevate", "direct"],
        default="editorial",
        help="Style transfer mode: editorial (default Hopper/New-Yorker geometric distillation), faithful (closer photo framing), elevate (free metaphor)",
    )
    parser.add_argument("--no-person", action="store_true", help="Omit human figures completely for a pure empty architectural scene")
    parser.add_argument("--anchor", choices=sorted(ANCHORS.keys()), default="main", help="Bundled style anchor")
    parser.add_argument(
        "--ratio",
        choices=["auto", *sorted(RATIO_SPECS.keys())],
        default="auto",
        help="Target aspect ratio preset (default: auto matches input image)",
    )
    parser.add_argument("--variants", type=int, default=1, choices=[1, 2, 3], help="Number of outputs")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (defaults to <input_dir>/editorial_styled_output or ./output)")
    parser.add_argument("--name", default="editorial_styled", help="Output filename prefix")
    parser.add_argument("--effort", choices=["low", "medium", "high"], default="medium", help="Codex reasoning effort (default: medium)")
    parser.add_argument("--timeout", type=int, default=240, help="Timeout in seconds per Codex CLI attempt (default: 240)")
    parser.add_argument("--retries", type=int, default=1, help="Automatic retries if a Codex CLI run stalls/times out (default: 1)")
    parser.add_argument("--dry-run", action="store_true", help="Preview command and assembled prompt without running")
    args = parser.parse_args()

    # Backwards-compatibility alias: map legacy `direct` to `faithful`
    mode = "faithful" if args.mode == "direct" else args.mode

    codex_exe = find_codex_exe()
    pillow_ok = True
    try:
        import PIL  # noqa: F401
    except ImportError:
        pillow_ok = False

    if args.self_check:
        report = {
            "skill_root": str(SKILL_ROOT),
            "version": "2.0.0",
            "platform": platform.system(),
            "codex_exe": str(codex_exe) if codex_exe else None,
            "openai_api_key_set": bool(os.environ.get("OPENAI_API_KEY")),
            "pillow_available": pillow_ok,
            "anchors": {k: {"path": str(v), "exists": v.exists()} for k, v in ANCHORS.items()},
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        ok = pillow_ok and all(v.exists() for v in ANCHORS.values()) and (bool(codex_exe) or bool(os.environ.get("OPENAI_API_KEY")))
        return 0 if ok else 1

    if not args.input and not args.concept:
        parser.error("Provide --input <image_path> (1-image style transfer) or --concept <text>")

    input_image: Path | None = None
    if args.input:
        input_image = args.input.expanduser().resolve()
        if not input_image.exists():
            print(f"ERROR: Input image not found: {input_image}", file=sys.stderr)
            return 2

    anchor_path = ANCHORS[args.anchor]
    if not anchor_path.exists():
        print(f"ERROR: Bundled style anchor missing: {anchor_path}", file=sys.stderr)
        return 2

    ratio_key = infer_ratio_from_image(input_image) if (args.ratio == "auto" and input_image) else ("5:2" if args.ratio == "auto" else args.ratio)
    default_out = (input_image.parent / "editorial_styled_output") if input_image else Path("./output")
    out_dir = (args.out_dir if args.out_dir is not None else default_out).expanduser().resolve()

    prompt_text = build_prompt(
        input_image=input_image,
        anchor_path=anchor_path,
        mode=mode,
        no_person=args.no_person,
        note=args.note,
        concept=args.concept,
        out_dir=out_dir,
        base_name=args.name,
        ratio_key=ratio_key,
        variants=args.variants,
        for_codex=(args.backend == "codex"),
    )

    if args.backend == "openai":
        if args.dry_run:
            print(f"=== DRY RUN (OpenAI API · model={args.model} · mode={mode} · ratio={ratio_key} · out={out_dir}) ===")
            print(prompt_text)
            return 0
        out_dir.mkdir(parents=True, exist_ok=True)
        return run_openai_backend(
            prompt=prompt_text,
            input_image=input_image,
            anchor_path=anchor_path,
            out_dir=out_dir,
            base_name=args.name,
            ratio_key=ratio_key,
            variants=args.variants,
            model=args.model,
        )

    if not codex_exe:
        print(
            "ERROR: Could not find `codex` CLI. Install OpenAI Codex or retry with `--backend openai` + OPENAI_API_KEY.",
            file=sys.stderr,
        )
        return 3

    last_msg_file = out_dir / f"{args.name}_codex_last_msg.txt"
    cmd = [
        str(codex_exe),
        "exec",
        "-c",
        f'model_reasoning_effort="{args.effort}"',
        "--cd",
        str(out_dir),
        "--skip-git-repo-check",
        "-s",
        "danger-full-access",
    ]
    if input_image:
        cmd.extend(["-i", str(input_image)])
    cmd.extend(["-i", str(anchor_path), "-o", str(last_msg_file), "-"])

    if args.dry_run:
        print(f"=== DRY RUN (Codex CLI · mode={mode} · ratio={ratio_key} · out={out_dir}) ===")
        print(" ".join(f'"{c}"' if " " in c else c for c in cmd))
        print("\n=== ASSEMBLED PROMPT ===")
        print(prompt_text)
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{args.name}_codex_prompt.txt").write_text(prompt_text, encoding="utf-8")
    max_attempts = max(1, 1 + args.retries)
    for attempt in range(1, max_attempts + 1):
        try:
            proc = subprocess.run(
                cmd,
                input=prompt_text,
                text=True,
                encoding="utf-8",
                timeout=args.timeout if args.timeout > 0 else None,
                check=False,
            )
            return proc.returncode
        except subprocess.TimeoutExpired:
            if attempt < max_attempts:
                print(
                    f"WARNING: Codex CLI timed out after {args.timeout}s (attempt {attempt}/{max_attempts}); retrying...",
                    file=sys.stderr,
                )
                continue
            print(f"ERROR: Codex CLI timed out after {args.timeout}s on final attempt.", file=sys.stderr)
            return 124
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
