---
name: siemens-tia-openness
description: "Deep Siemens TIA Portal V21 engineering automation skill covering PLC SCL/LAD code analysis, TIA Scripting Python V1.4.3, C# Openness API, WinCC Unified HMI, PROFINET/PROFIBUS networks, SINAMICS drives, hardware parameterization, and XML import/export."
risk: none
source: "Czarnak/totally-integrated-claude (MIT)"
date_added: '2026-12-03'
---

# Siemens TIA Portal & Openness Engineering (`siemens-tia-openness`)

Deep Siemens S7-1200 / S7-1500 / WinCC Unified / SINAMICS engineering automation playbook — complements vendor-neutral `plc-iec61131` whenever the project specifically targets **Siemens TIA Portal**.

## When to Use This Skill
- Analyzing or refactoring Siemens TIA Portal PLC programs (OB/FB/FC/DB, SCL, LAD/FBD, SimaticML XML exports).
- Automating TIA Portal project generation, hardware configuration, PROFINET networking, WinCC Unified HMI screens/events, or SINAMICS Startdrive configuration via **TIA Scripting Python** or **C# Openness API**.
- Importing/exporting SimaticML XML blocks or diagnosing TIA Portal Openness prerequisites (`tia-doctor`).

## Sub-Module Routing (`references/`)

| Engineering Domain | Reference Guide |
|---|---|
| **Automation Routing & Roadmap** (Python vs C# vs Add-In) | [`references/tia-openness-roadmap/GUIDE.md`](references/tia-openness-roadmap/GUIDE.md) |
| **PLC Code Analysis** (SCL/LAD/SimaticML audit) | [`references/plc-code-analysis/GUIDE.md`](references/plc-code-analysis/GUIDE.md) |
| **PLC Operations** (blocks, tags, compilation, safety) | [`references/tia-plc-operations/GUIDE.md`](references/tia-plc-operations/GUIDE.md) |
| **HMI & WinCC Unified Operations** (screens, tags, events) | [`references/tia-hmi-operations/GUIDE.md`](references/tia-hmi-operations/GUIDE.md) |
| **Devices & Hardware Parameters** | [`references/tia-devices-general/GUIDE.md`](references/tia-devices-general/GUIDE.md) |
| **Industrial Networks** (PROFINET, subnets, topology) | [`references/tia-networks/GUIDE.md`](references/tia-networks/GUIDE.md) |
| **SINAMICS Drives** (Startdrive, telegrams, motion) | [`references/tia-simatic-drives/GUIDE.md`](references/tia-simatic-drives/GUIDE.md) |
| **Python TIA Scripting & C# Openness Common** | [`references/tia-python/GUIDE.md`](references/tia-python/GUIDE.md), [`references/tia-csharp-common/GUIDE.md`](references/tia-csharp-common/GUIDE.md) |
| **XML Import/Export & Environment Diagnostics** | [`references/tia-import-export/GUIDE.md`](references/tia-import-export/GUIDE.md), [`references/tia-doctor/GUIDE.md`](references/tia-doctor/GUIDE.md) |

## Offline-Safe Execution Note
- Live COM/.NET Openness automation requires licensed **Siemens TIA Portal** installed on Windows (and user in `Siemens TIA Openness` Windows group). When TIA Portal is not installed locally, deliver verified SCL code, SimaticML XML templates, or C#/Python Openness scripts ready for the engineering workstation.
