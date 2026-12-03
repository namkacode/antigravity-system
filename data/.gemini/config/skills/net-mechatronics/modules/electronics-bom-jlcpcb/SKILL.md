---
name: electronics-bom-jlcpcb
description: "Electronics BOM management, datasheet extraction/verification, LCSC component search, and JLCPCB PCBA fabrication/assembly sourcing workflows for KiCad hardware projects (pure Python)."
risk: none
source: "aklofas/kicad-happy (MIT)"
date_added: '2026-12-03'
---

# Electronics BOM, Datasheets, LCSC & JLCPCB Sourcing (`electronics-bom-jlcpcb`)

End-to-end component verification and PCBA sourcing suite companion to `kicad-review` and `kicad-emc`.

## When to Use This Skill
- Extracting, cleaning, grouping, or validating Bills of Materials (BOM) and Pick-and-Place (CPL/PnP) files from KiCad schematics.
- Verifying component pins, voltage/current ratings, package footprints, and absolute maximum specs against real PDF datasheets.
- Searching LCSC part numbers (`Cxxxxxx`), checking JLCPCB Basic vs Extended parts to minimize SMT assembly fees, and verifying JLCPCB fab/assembly constraints.

## Sub-Modules & Verified Python CLIs

| Sub-Module | Reference Guide | Key Python Scripts |
|---|---|---|
| **BOM Manager & PnP Translation** | [`bom/GUIDE.md`](bom/GUIDE.md) | `bom/scripts/bom_manager.py`, `bom/scripts/translate_bom_pnp.py`, `bom/scripts/edit_properties.py` |
| **Datasheet Extraction & Verification** | [`datasheets/GUIDE.md`](datasheets/GUIDE.md) | `datasheets/scripts/datasheet_verify.py`, `datasheets/scripts/plan_extraction.py` |
| **LCSC Part Search & Datasheet Sync** | [`lcsc/GUIDE.md`](lcsc/GUIDE.md) | `lcsc/scripts/search_lcsc.py`, `lcsc/scripts/fetch_datasheet_lcsc.py` |
| **JLCPCB Fab & SMT Assembly Rules** | [`jlcpcb/GUIDE.md`](jlcpcb/GUIDE.md) | Design rules, Basic/Extended parts optimization, stackup & CPL rotation rules |

## Workflow
1. Run `kicad-review/scripts/analyze_schematic.py` first to generate schematic JSON.
2. Validate critical IC pinouts and ratings using `datasheets/` rules before finalizing layout.
3. Map MPNs to LCSC `Cxxxxxx` codes, prefer JLCPCB **Basic Parts** where possible, and export fab-verified BOM + CPL via `bom/scripts/translate_bom_pnp.py`.
