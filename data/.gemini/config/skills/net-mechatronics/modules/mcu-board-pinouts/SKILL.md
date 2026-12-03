---
name: mcu-board-pinouts
description: "Board-specific hardware pinouts, clock trees, boot/flashing recipes, and HAL gotchas for 10 popular development boards: STM32F401/F411 BlackPill, STM32H750 WeAct, Arduino Nano (ATmega328P), RP2040 Pico, and ESP32-WROOM/S3/C3/C6."
risk: none
source: "alexex1993/mcu-skills (MIT)"
date_added: '2026-12-03'
---

# MCU Board-Specific Pinouts & Clock Trees (`mcu-board-pinouts`)

Verified physical pinouts, crystal/PLL clock configurations, bootloader flashing commands, and real hardware errata so the AI never guesses board-specific pins or silent HAL failures.

## Supported Boards (Load Exact Board Guide On Demand)

| MCU Family | Board | Reference Guide |
|---|---|---|
| **STM32** | STM32F401RCT6 BlackPill (40-pin, WeAct HID bootloader) | [`references/boards/stm32/stm32f401rc-blackpill/GUIDE.md`](references/boards/stm32/stm32f401rc-blackpill/GUIDE.md) |
| **STM32** | STM32F411CEU6 BlackPill V3.x (Cortex-M4F, 100 MHz) | [`references/boards/stm32/stm32f411-blackpill/GUIDE.md`](references/boards/stm32/stm32f411-blackpill/GUIDE.md) |
| **STM32** | WeAct MiniSTM32H750VBT6 (Cortex-M7, 480 MHz, QSPI flash) | [`references/boards/stm32/stm32h750-weact/GUIDE.md`](references/boards/stm32/stm32h750-weact/GUIDE.md) |
| **Arduino / AVR** | Arduino Nano (ATmega328P, 16 MHz, 5V) | [`references/boards/avr/atmega328p-nano/GUIDE.md`](references/boards/avr/atmega328p-nano/GUIDE.md) |
| **RP2040** | Raspberry Pi Pico (Dual Cortex-M0+, PIO) | [`references/boards/rp2/rp2040-pico/GUIDE.md`](references/boards/rp2/rp2040-pico/GUIDE.md) |
| **ESP32** | ESP32-WROOM-32 DevKit (30-pin) | [`references/boards/esp32/esp32-wroom-30pin/GUIDE.md`](references/boards/esp32/esp32-wroom-30pin/GUIDE.md) |
| **ESP32** | ESP32-WROOM-32 DevKit (38-pin) | [`references/boards/esp32/esp32-wroom-38pin/GUIDE.md`](references/boards/esp32/esp32-wroom-38pin/GUIDE.md) |
| **ESP32-S3** | ESP32-S3-CAM (40-pin, PSRAM + Camera) | [`references/boards/esp32/esp32s3-cam-40pin/GUIDE.md`](references/boards/esp32/esp32s3-cam-40pin/GUIDE.md) |
| **ESP32-C3** | ESP32-C3 SuperMini + 0.42" OLED | [`references/boards/esp32/esp32c3-oled042/GUIDE.md`](references/boards/esp32/esp32c3-oled042/GUIDE.md) |
| **ESP32-C6** | ESP32-C6 + 1.47" LCD (RISC-V, WiFi 6/Zigbee) | [`references/boards/esp32/esp32c6-lcd147/GUIDE.md`](references/boards/esp32/esp32c6-lcd147/GUIDE.md) |

## Usage Rule
- Pair STM32 boards with `net-backend-db/modules/arm-cortex-expert/SKILL.md` and `embedded-firmware-audit`.
- Pair ESP32 boards with `esp32-embedded` (run `validate_pinmap.py` to double-check strapping/ADC2 pins).
