---
name: kicad-review
description: "Pure-Python KiCad schematic, PCB layout, Gerber, thermal, DFM, and BOM design review analyzer (KiCad 5-10) that runs offline without KiCad installed and catches real electrical, power-tree, netlist, and fabrication bugs."
risk: none
source: "aklofas/kicad-happy (MIT)"
date_added: '2026-12-03'
---

# KiCad Design Review & Verification (`kicad-review`)

Pure-Python electronics design review engine for KiCad projects (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`, Gerbers, and PDF schematics). Runs offline with Python 3.10+ even when KiCad desktop is not installed.

## When to Use This Skill
- Analyzing or reviewing KiCad schematics, PCB layouts, footprints, netlists, power trees, regulators, or Gerber outputs before fabrication.
- Auditing DRC/ERC/DFM readiness, thermal hotspots, BOM completeness, or cross-checking schematic vs PCB consistency.
- Generating evidence-backed findings prior to running `kicad-emc` pre-compliance checks.

## Core CLI Scripts (Inside `scripts/`)
Run from this module directory (`python scripts/<script>.py --help` to confirm exact flags):

| Script | Purpose |
|---|---|
| `scripts/analyze_schematic.py` | Parse `.kicad_sch` (KiCad 5–10), detect power trees, regulators, bus/signal domains, pin/net errors, and extract BOM JSON. |
| `scripts/analyze_pcb.py` | Parse `.kicad_pcb` (`--schematic <sch.json> --full`), verify routing, clearances, copper pours, return paths, and DFM rules. |
| `scripts/analyze_gerbers.py` | Inspect exported Gerber/drill layers for missing layers, board outline, silkscreen-on-pad, and fab hazards. |
| `scripts/analyze_thermal.py` | Flag thermal dissipation hotspots, MLCC derating risks, and regulator/inductor stress. |
| `scripts/cross_analysis.py` | Cross-verify schematic JSON against PCB layout JSON for discrepancies. |
| `scripts/fab_release_gate.py` | Run final pre-manufacturing gate before ordering PCBs (JLCPCB / PCBWay). |

## Standard Review Workflow
1. **Schematic Analysis First:** Run `python scripts/analyze_schematic.py <project.kicad_sch> -o schematic.json` and review high-severity findings with evidence labels.
2. **PCB Layout Audit:** Run `python scripts/analyze_pcb.py <project.kicad_pcb> --schematic schematic.json --full -o pcb.json`.
3. **Thermal & Gerber Verification:** Run `analyze_thermal.py`, `analyze_gerbers.py`, and `fab_release_gate.py` when fabrication artifacts exist.
4. **EMC Handoff:** Pass `schematic.json` and `pcb.json` into `../kicad-emc/scripts/analyze_emc.py` for EMC/EMI pre-compliance review.
5. **Evidence-Only Reporting:** Never claim a board is fab-ready without citing actual analyzer outputs and trust summary rollups.

## Full Operating Manual & Detailed Detectors
- For complete CLI options, finding schemas, detector rules, PDF schematic review, and multi-pass report formatting, read [`references/kicad-full-guide.md`](references/kicad-full-guide.md).
- Additional domain references are located in `references/`.
