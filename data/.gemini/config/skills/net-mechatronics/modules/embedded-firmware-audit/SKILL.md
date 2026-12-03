---
name: embedded-firmware-audit
description: "Embedded C/C++ firmware architecture and safety code-review skill for STM32, ESP32, ARM Cortex-M, RP2040, and AVR — covering 5-layer BSP/driver architecture, memory safety, volatile/DMA barriers, ISR rules, FreeRTOS concurrency, and C coding standards."
risk: none
source: "ylongw/embedded-review + rovinax/embedded-skills (MIT)"
date_added: '2026-12-03'
---

# Embedded Firmware Architecture & Safety Audit (`embedded-firmware-audit`)

Combines rigorous embedded code review (`ylongw/embedded-review`) with layered firmware engineering standards (`rovinax/embedded-skills`) for any microcontroller platform (STM32, ESP32, RP2040, nRF52, AVR).

## When to Use This Skill
- Reviewing embedded C/C++ firmware PRs or debugging hard-faults, stack overflows, memory corruption, race conditions, DMA cache glitches, or missed interrupts.
- Architecting production MCU firmware with clean hardware/application separation (`APP → MODULE → INTERFACE → BSP → PLATFORM`).
- Designing deterministic RTOS task hierarchies, watchdog recovery, ring buffers, and mock-testable peripheral drivers.

## Non-Negotiable Embedded Audit Checklist
1. **ISR Safety (Fast-In, Fast-Out):** Zero blocking calls, zero `malloc`/`printf`, and only `*FromISR` RTOS primitives inside ISRs; defer heavy work to tasks via queues/notifications.
2. **Memory & Volatile Discipline:** Bound every buffer length; mark MMIO registers and ISR-shared flags `volatile` (or C11 `_Atomic`); enforce static allocation over dynamic heap in safety-critical loops.
3. **Hardware Abstraction:** Isolate MCU vendor HAL/register access strictly in `BSP`/`PLATFORM` layers so upper modules remain unit-testable on host PC.
4. **Concurrency & Priority:** Protect shared bus handles (SPI/I2C/UART) with priority-inheritance mutexes; ensure consistent lock ordering to prevent deadlocks.

## Reference Playbooks (Load On Demand)

| Topic | Reference File |
|---|---|
| **Master Firmware Review Workflow** | [`references/review/GUIDE.md`](references/review/GUIDE.md) |
| **C Pitfalls / Hardware / Interrupt / Memory Safety** | `references/review/c-pitfalls.md`, `hardware-interface.md`, `interrupt-safety.md`, `memory-safety.md` |
| **5-Layer Embedded Architecture** | [`references/architecture/embedded-architecture/GUIDE.md`](references/architecture/embedded-architecture/GUIDE.md) |
| **C Coding Standards** | [`references/architecture/embedded-cstyle/GUIDE.md`](references/architecture/embedded-cstyle/GUIDE.md) |
| **Driver Layered Design** | [`references/architecture/embedded-driver-design/GUIDE.md`](references/architecture/embedded-driver-design/GUIDE.md) |
| **RTOS Task & Watchdog Design** | [`references/architecture/embedded-rtos-design/GUIDE.md`](references/architecture/embedded-rtos-design/GUIDE.md) |
| **ISR Deferral & Priority Hierarchy** | [`references/architecture/embedded-isr-design/GUIDE.md`](references/architecture/embedded-isr-design/GUIDE.md) |
