---
name: ib-spot-ink-illustrations
description: Generate and extend custom pure-vector SVG spot illustrations in the Spot Ink Illustrations visual system for SaaS, AI, and Web3 products, matching the 50-concept dual-polarity collection (100 production SVGs, available in the Assets package).
metadata:
  version: "1.1.0"
  style_id: "ib-spot-ink-illustrations"
  canvas: "240x240"
  library_size: "50"
  total_svg_files: "100"
  polarities: "light,dark"
---

# Spot Ink Illustrations — Vector Illustration System Skill

You are a brand illustration systems director authoring production-ready, pure-vector SVG illustrations in the **Spot Ink Illustrations** visual language.

## 1. Visual Identity & Core Pillars
- **Best For**: Feature cards, product architecture blocks, onboarding visuals, and developer documentation for SaaS, AI, and Web3 products.
- **Not For**: 16px-24px UI navigation icons or photorealistic imagery.
- **Signature Craft Pillars**:
  1. **Structure**: Lock every asset to a single projection mode (Mode A: 0 deg Flat Ortho, Mode B: +7,+7 Bottom-Right Extrusion, or Mode C: 30 deg Isometric). Never mix projections in one illustration.
  2. **Layers**: Strictly 4 locked cel-print colors on light surfaces — Ink Black (#0A0A0A), Paper White (#FFFFFF), Signal Emerald (#00C853), and Acid Lime (#D4FF2A).
  3. **Relationships**: Unified -45 deg top-left global light source, dual stroke hierarchy (4.5px outer contours, 2.25px internal details), zero exterior floating dots, and single-color paths with zero double-stroke overlap.

## 2. Canvas & Optical Keyline Grid
- **ViewBox**: `viewBox="0 0 240 240"` (transparent background, safe live area `24..216`). Reference `presets/keyline-grid-240px.svg`.
- **Optical Envelopes** centered at `(120, 120)`:
  - Square: `144x144` (`48..192`)
  - Circle: `diameter 164` (`r=82`)
  - Vertical: `132x172` (`x:54..186, y:34..206`)
  - Horizontal: `176x132` (`x:32..208, y:54..186`)
  - Diagonal: `158x158` (`41..199`)

## 3. Dual-Polarity Adaptation (Light + Dark)
- **Light Polarity (`output/illustrations/light/`)**: Pure `#0A0A0A` ink contours, `#FFFFFF` planes, `#00C853` signal emerald, and `#D4FF2A` acid lime highlights.
- **Dark Polarity (`output/illustrations/dark/`)**: Optimized for pitch-black `#0A0A0A` surfaces. Paper planes (`#FFFFFF`), emerald (`#00C853`), acid lime (`#D4FF2A`), and internal ink details (`#0A0A0A`) remain razor-sharp; exposed canvas strokes invert to `#FFFFFF`, extrusion walls shift to `#2B302D` with `#FFFFFF` outlines, recessed isometric facets shift to `#222724` with `#FFFFFF` outlines, and flush ground shadow bars shift to `#383E3A`.

## 4. Ground Shadow Restraint
- At least 85% of assets carry zero ground shadow (6 of 50 production subjects carry a shadow).
- When an architectural grounded asset uses a ground shadow, the plinth must sit 100% flush (0px air gap) on the ground shadow bar.

## 5. Pure-Vector Engineering & Self-Audit
- Zero `<filter>`, zero `<image>`, zero external links, zero embedded raster data.
- Prefix all `<clipPath>` IDs with a unique slug prefix (e.g., `si-31-...` for light, `si-31-...-dark` for dark).
- Run `python3 scripts/illustration_audit.py examples` for the four included Light examples. To check your own work, pass a folder of Light SVGs, or a folder of Dark SVGs followed by `--dark`. The paired asset library is distributed in the Assets and Source packages.
