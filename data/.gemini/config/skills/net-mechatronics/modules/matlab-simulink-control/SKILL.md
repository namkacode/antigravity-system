---
name: matlab-simulink-control
description: "Curated official MathWorks MATLAB/Simulink Model-Based Design and Control Systems engineering skill covering motor control (FOC/PID), model linearization, frequency response (Bode/margins), programmatic Simulink model building, simulation setup, and sldebug troubleshooting."
risk: none
source: "matlab/simulink-agentic-toolkit + simulink/skills (Curated)"
date_added: '2026-12-03'
---

# MATLAB & Simulink Control Systems (`matlab-simulink-control`)

Curated Model-Based Design (MBD) and Control Systems engineering knowledge drawn from MathWorks' official Simulink Agentic Toolkit and Guy on Simulink's debugging playbooks — stripped of heavy `.mex` binaries so it stays lean and usable even when generating `.m` / Simulink scripts offline for lab machines.

## When to Use This Skill
- Designing or tuning PID, cascade, state-space, or electric motor controllers (BLDC, PMSM, FOC, DC motor speed/current loops) in MATLAB/Simulink.
- Building or modifying Simulink `.slx` models programmatically (`new_system`, `add_block`, `add_line`, `set_param`), configuring solvers (fixed-step vs variable-step, stiff solvers), and running reproducible batch simulations (`Simulink.SimulationInput`).
- Performing plant linearization (`linearize`, operating point trimming with `findop`), Bode/Nyquist frequency-response estimation (`frestimate`), and stability margin analysis (gain/phase margins).
- Debugging algebraic loops, step-size singularities, unexpected block states, or solver stalls using `sldebug`.

## Sub-Module Routing (Read On Demand)

| Task | Load Reference Guide |
|---|---|
| **Motor Control (FOC, PMSM, BLDC, PID loops, PWM, Inverter)** | [`references/simulink-control-motors/GUIDE.md`](references/simulink-control-motors/GUIDE.md) |
| **Linearizing Nonlinear Plants & Operating Point Trimming** | [`references/simulink-linearize/GUIDE.md`](references/simulink-linearize/GUIDE.md) |
| **Frequency Response Estimation (Bode, Sinestream, Chirp)** | [`references/simulink-frequency-response/GUIDE.md`](references/simulink-frequency-response/GUIDE.md) |
| **Building Clean Simulink Models Programmatically (MBD)** | [`references/building-simulink-models/GUIDE.md`](references/building-simulink-models/GUIDE.md) |
| **Configuring Solvers, Logging & Batch Simulation Runs** | [`references/simulating-simulink-models/GUIDE.md`](references/simulating-simulink-models/GUIDE.md) |
| **Engine-Level Simulation Debugging (`sldebug`)** | [`references/simulink-debug-commandline/GUIDE.md`](references/simulink-debug-commandline/GUIDE.md) |

## Offline-Safe & Lab-Ready Workflow
1. **Check Local MATLAB Availability First:** If MATLAB is not installed on the current Windows host, NEVER pretend a simulation was executed — deliver clean, self-contained `.m` scripts (`build_model.m`, `tune_pid.m`, `run_sim.m`) with explicit toolbox prerequisites (e.g., Control System Toolbox, Simulink Control Design, Motor Control Blockset) and exact verification commands for the lab machine.
2. **Use Pure-Python Cross-Verification When Needed:** For quick offline sanity checks of transfer functions, poles/zeros, Bode stability margins, or discrete PID step responses before running in MATLAB, offer a matching Python (`scipy.signal` / `numpy`) verification script.
3. **Avoid Hallucinating Block Paths:** Verify exact Simulink library block paths (e.g., `simulink/Continuous/PID Controller`, `simulink/Sinks/Out1`) against the curated `references/*/references/` block catalogs inside this module.
