---
name: mechanical-design-calc
description: "Mechanical engineering design calculation, tolerance stackup, GD&T drawing review, Python Quick-FEA, DFM (CNC/FDM 3D printing), machine element sizing (shafts, gears, bolts, springs), linkage synthesis, material selection, and image-to-G-code workflows (curated from CMU BaratiLab)."
risk: none
source: "BaratiLab/mechanical-engineering-skills (MIT)"
date_added: '2026-12-03'
---

# Mechanical Engineering Design, Calculation & Manufacturing (`mechanical-design-calc`)

Curated from Carnegie Mellon University's `BaratiLab/mechanical-engineering-skills` (MIT) — complements `cadquery-3d` and `solidworks-cad` with rigorous sizing math, tolerance analysis, FEA verification, and manufacturability checks.

## When to Use This Skill
- Sizing mechanical machine elements (shafts, gears, bearings, bolted joints, springs, keys) with safety factors and engineering calculation reports.
- Running 1D/statistical tolerance stackup analysis or auditing GD&T callouts on engineering drawings.
- Estimating stress/deflection with Python FEA (`quick-fea`), designing 4-bar linkages (`linkage-synthesis`), selecting engineering materials, or checking DFM for CNC machining and FDM 3D printing.
- Generating G-code toolpaths from silhouettes/images (`image2gcode`).

## Reference Modules (Load On Demand)

| Engineering Task | Reference Guide |
|---|---|
| **Machine Element Sizing** (shafts, gears, bolts, bearings, springs) | [`references/machine-element-sizing/GUIDE.md`](references/machine-element-sizing/GUIDE.md) |
| **Tolerance Stackup Analysis** (worst-case & RSS) | [`references/tolerance-stackup/GUIDE.md`](references/tolerance-stackup/GUIDE.md) |
| **GD&T Engineering Drawing Review** (ASME Y14.5 / ISO) | [`references/drawing-gdt-review/GUIDE.md`](references/drawing-gdt-review/GUIDE.md) |
| **Quick FEA Stress & Deflection (Python)** | [`references/quick-fea/GUIDE.md`](references/quick-fea/GUIDE.md) |
| **DFM Manufacturing Review** (CNC, sheet metal, molding) | [`references/dfm-review/GUIDE.md`](references/dfm-review/GUIDE.md) |
| **FDM 3D Printing DfAM** (overhangs, clearances, infill, orientation) | [`references/agentscad-fdm-dfam/GUIDE.md`](references/agentscad-fdm-dfam/GUIDE.md) |
| **Linkage & Mechanism Synthesis** (kinematics, Grashof, 4-bar) | [`references/linkage-synthesis/GUIDE.md`](references/linkage-synthesis/GUIDE.md) |
| **Engineering Material Selection** (Ashby indices, trade-offs) | [`references/material-selection/GUIDE.md`](references/material-selection/GUIDE.md) |
| **Structured Engineering Calculation Reports** | [`references/engineering-calc-report/GUIDE.md`](references/engineering-calc-report/GUIDE.md) |
| **Image to G-code Generation** (CNC/laser/plotter) | [`references/image2gcode/GUIDE.md`](references/image2gcode/GUIDE.md) |

## Verification Rules
- Always keep units explicit (SI mm/N/MPa/N·m unless specified), verify safety factor against yield/fatigue limits, and run Python calculation scripts rather than doing mental arithmetic.
