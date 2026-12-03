---
name: hydraulics-fluids-calc
description: "Industrial hydraulics, pump sizing & cavitation analysis, fluid dynamics, thermodynamics, structural mechanics calculations, and material/hydraulic component databases for mechanical and mechatronic systems."
risk: none
source: "Soljourner/claude-engineering-skills (MIT)"
date_added: '2026-12-03'
---

# Hydraulics, Pumps, Fluids & Thermal-Structural Engineering (`hydraulics-fluids-calc`)

Engineering analysis workflows, calculation helpers, and reference databases for hydraulic/pneumatic actuation, pump systems, thermo-fluid calculations, and structural checks.

## When to Use This Skill
- Designing or sizing **hydraulic systems, centrifugal / positive-displacement pumps**, piping pressure drops, NPSH / cavitation safety margins, and hydraulic valves/actuators.
- Performing **fluid dynamics** (Reynolds number, Darcy-Weisbach head loss, orifice flow), **thermodynamics / heat transfer**, or **structural load/stress** calculations.
- Looking up standard material properties, hydraulic component data, or enforcing strict unit consistency (`unit-converter`).

## Sub-Module Routing (`references/`)

| Category | Reference Guides |
|---|---|
| **Pump Design & Cavitation** | `references/thinking/pump-design/centrifugal-pumps/GUIDE.md`, `positive-displacement-pumps/GUIDE.md`, `cavitation-analysis/GUIDE.md`, `performance-curves/GUIDE.md`, `efficiency-optimization/GUIDE.md`, `system-integration/GUIDE.md` |
| **Fluid Dynamics & Thermodynamics** | [`references/thinking/fluid-dynamics/GUIDE.md`](references/thinking/fluid-dynamics/GUIDE.md), [`references/thinking/thermodynamics/GUIDE.md`](references/thinking/thermodynamics/GUIDE.md) |
| **Structural Analysis** | [`references/thinking/structural-analysis/GUIDE.md`](references/thinking/structural-analysis/GUIDE.md) |
| **Engineering Databases** | `references/databases/hydraulic-components-db/GUIDE.md`, `pump-performance-db/GUIDE.md`, `material-properties-db/GUIDE.md`, `cavitation-risk-db/GUIDE.md` |
| **Calculation Helpers** | `references/helpers/fluid-property-calculator/GUIDE.md`, `pump-selection-helper/GUIDE.md`, `unit-converter/GUIDE.md` |

## Engineering Rigor
- Always state operating temperature, fluid medium/viscosity, and unit system explicitly; cross-check NPSHa > NPSHr margin before approving any pump selection.
