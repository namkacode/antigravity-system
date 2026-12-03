---
name: zephyr-rtos
description: "Complete Zephyr RTOS engineering skill catalog covering West build system, Devicetree overlays, Kconfig, kernel threads/IPC, hardware I/O, CAN/USB/BLE/IP networking, industrial protocols (Modbus/CANopen), IoT protocols (MQTT/CoAP/LwM2M), board bringup, and native_sim testing."
risk: none
source: "beriberikix/zephyr-agent-skills (Apache-2.0)"
date_added: '2026-12-03'
---

# Zephyr RTOS Industrial & Embedded Development (`zephyr-rtos`)

Complete Zephyr RTOS development playbook for STM32, nRF52/53/54, ESP32, RP2040, and NXP industrial/IoT firmware.

## When to Use This Skill
- Setting up Zephyr workspaces (`west`), `CMakeLists.txt`, `prj.conf` (Kconfig), and Devicetree (`.dts` / `.overlay`) hardware bindings.
- Implementing Zephyr kernel primitives (threads, workqueues, k_fifo/k_msgq, semaphores, timers) and hardware drivers (GPIO, SPI, I2C, ADC, PWM, DMA, Sensors).
- Building industrial/IoT connectivity: **CAN bus / CANopen / Modbus**, USB, Bluetooth LE, Ethernet/Wi-Fi/Thread, MQTT, CoAP, MCUboot OTA updates, or headless **`native_sim`** unit tests.

## Sub-Module Routing (`references/`)

| Area | Reference Guide |
|---|---|
| **Foundations & Index** | [`references/zephyr-foundations/GUIDE.md`](references/zephyr-foundations/GUIDE.md), [`references/zephyr-index/GUIDE.md`](references/zephyr-index/GUIDE.md) |
| **Build System & Modules** (`west`, Kconfig, CMake) | [`references/build-system/GUIDE.md`](references/build-system/GUIDE.md), [`references/zephyr-module/GUIDE.md`](references/zephyr-module/GUIDE.md) |
| **Devicetree & Board Bringup** | [`references/devicetree/GUIDE.md`](references/devicetree/GUIDE.md), [`references/board-bringup/GUIDE.md`](references/board-bringup/GUIDE.md) |
| **Kernel & Multicore** | [`references/kernel-basics/GUIDE.md`](references/kernel-basics/GUIDE.md), [`references/kernel-services/GUIDE.md`](references/kernel-services/GUIDE.md), [`references/multicore/GUIDE.md`](references/multicore/GUIDE.md) |
| **Hardware I/O & Storage & Power** | [`references/hardware-io/GUIDE.md`](references/hardware-io/GUIDE.md), [`references/storage/GUIDE.md`](references/storage/GUIDE.md), [`references/power-performance/GUIDE.md`](references/power-performance/GUIDE.md) |
| **Industrial, CAN/USB, BLE, IP, IoT** | [`references/industrial/GUIDE.md`](references/industrial/GUIDE.md), [`references/connectivity-usb-can/GUIDE.md`](references/connectivity-usb-can/GUIDE.md), [`references/connectivity-ble/GUIDE.md`](references/connectivity-ble/GUIDE.md), [`references/connectivity-ip/GUIDE.md`](references/connectivity-ip/GUIDE.md), [`references/iot-protocols/GUIDE.md`](references/iot-protocols/GUIDE.md) |
| **Security/OTA & Testing (`native_sim`/Twister)** | [`references/security-updates/GUIDE.md`](references/security-updates/GUIDE.md), [`references/native-sim/GUIDE.md`](references/native-sim/GUIDE.md), [`references/testing-debugging/GUIDE.md`](references/testing-debugging/GUIDE.md) |
