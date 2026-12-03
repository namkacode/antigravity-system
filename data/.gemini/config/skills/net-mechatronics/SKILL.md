---
name: net-mechatronics
description: "Mạng kỹ năng Cơ điện tử, Nhúng, Tự động hóa Công nghiệp & Cơ khí chế tạo (18 kỹ năng): ESP32/STM32/Arduino/Zephyr RTOS & Firmware Audit, PLC Siemens TIA Portal/Openness & Mitsubishi GX Works (IEC 61131-3/Modbus/OPC-UA), Mạch in PCB KiCad Review/EMC/SPICE/BOM/JLCPCB & tscircuit, ROS2 Robotics & SLAM/Bringup, CAD 3D (CadQuery STEP & SolidWorks), Tính toán cơ khí/GD&T/FEA/DFM, Thủy lực/Nhiệt-Lưu chất và MATLAB/Simulink điều khiển tự động."
risk: none
source: "Multi-Network Domain Hub"
date_added: "2026-12-03"
---

# Mạng Cơ điện tử, Nhúng, Tự động hóa & Cơ khí (Mechatronics Engineering Hub — 18 Modules)

> **Cơ chế hoạt động (Multi-Network Router):** Khi tác vụ liên quan đến phần cứng, vi điều khiển, RTOS, mạch điện tử PCB/SPICE, tự động hóa PLC/SCADA, robot ROS2, cơ khí CAD/GD&T/FEA, thủy lực–lưu chất hoặc mô phỏng điều khiển MATLAB/Simulink, tra cứu kỹ năng tương ứng trong danh mục dưới đây và đọc trực tiếp tệp `modules/<tên-kỹ-năng>/SKILL.md` để áp dụng.
>
> **Phối hợp liên mạng (Cross-Network):**
> - **STM32 / ARM Cortex-M / FreeRTOS / Teensy / nRF52:** Kích hoạt song song `net-backend-db/modules/arm-cortex-expert/SKILL.md` và `net-backend-db/modules/c-pro/SKILL.md`.
> - **Dịch ngược Firmware nhúng:** Kích hoạt song song `net-security-re/modules/firmware-analyst/SKILL.md` và `net-security-re/modules/reverse-engineer-anything/SKILL.md`.
> - **Mô phỏng tháo rời cơ khí 3D trên trình duyệt:** Kích hoạt song song `net-web-frontend/modules/teardown/SKILL.md`.

## Danh mục 18 kỹ năng trong mạng này

- **cadquery-3d** (`modules/cadquery-3d/SKILL.md`): Thiết kế cơ khí CAD 3D tham số bằng Python (`build123d`/CadQuery) ưu tiên chuẩn công nghiệp `.STEP`/`.STP` (mở thẳng trong SolidWorks/FreeCAD) và xuất `.STL`/`.DXF`/`.3MF` kèm kiểm tra hình học.
- **circuit-spice-sim** (`modules/circuit-spice-sim/SKILL.md`): Mô phỏng mạch điện tử SPICE kiểm chứng bộ lọc, op-amp, mạch nguồn, chuyển mạch MOSFET, ký sinh mạch in và phân tích sai số Monte Carlo cho thiết kế KiCad.
- **electronics-bom-jlcpcb** (`modules/electronics-bom-jlcpcb/SKILL.md`): Quản lý BOM & Pick-and-Place, đối chiếu PDF datasheet linh kiện, tìm mã LCSC (`Cxxxxxx`) và tối ưu đặt gia công/lắp ráp PCBA trên JLCPCB bằng Python thuần.
- **embedded-firmware-audit** (`modules/embedded-firmware-audit/SKILL.md`): Soát lỗi chí mạng firmware C/C++ nhúng (an toàn bộ nhớ, `volatile`/DMA, ngắt ISR, FreeRTOS concurrency) và kiến trúc driver 5 lớp cho mọi MCU.
- **esp32-embedded** (`modules/esp32-embedded/SKILL.md`): Lập trình nhúng họ vi điều khiển ESP32 (ESP32, S2, S3, C3, C6, H2, P4) với Arduino, ESP-IDF, PlatformIO, tích hợp script Python kiểm tra chân GPIO chống brick/xung đột ADC2-WiFi và tài liệu LVGL 8–9.
- **hydraulics-fluids-calc** (`modules/hydraulics-fluids-calc/SKILL.md`): Tính toán hệ thống thủy lực, chọn bơm & chống xâm thực (NPSH/cavitation), cơ học chất lưu, nhiệt động lực học, kết cấu và cơ sở dữ liệu linh kiện thủy lực/vật liệu.
- **kicad-emc** (`modules/kicad-emc/SKILL.md`): Phân tích rủi ro tương thích điện từ EMC/EMI tiền chứng nhận cho mạch PCB KiCad (18 nhóm, 44 luật kiểm tra mặt phẳng mass, decoupling, nhiễu chuyển mạch, cặp vi sai, chuẩn FCC/CISPR/MIL-STD-461G).
- **kicad-review** (`modules/kicad-review/SKILL.md`): Bộ phân tích mạch KiCad bằng Python thuần (chạy offline không cần cài KiCad) cho `.kicad_sch`, `.kicad_pcb`, Gerber, cây nguồn, nhiệt, DFM và BOM (KiCad 5–10).
- **matlab-simulink-control** (`modules/matlab-simulink-control/SKILL.md`): Tuyển chọn tri thức chính chủ MathWorks MATLAB/Simulink về điều khiển động cơ (FOC/PID), tuyến tính hóa hệ thống, đáp ứng tần số (Bode), dựng & mô phỏng mô hình MBD và gỡ lỗi `sldebug`.
- **mcu-board-pinouts** (`modules/mcu-board-pinouts/SKILL.md`): Bản đồ chân, cây xung clock, lệnh nạp và lỗi HAL thực tế của 10 board phổ biến nhất: STM32F401/F411 BlackPill, STM32H750, Arduino Nano (ATmega328P), RP2040 Pico, ESP32-WROOM/S3/C3/C6.
- **mechanical-design-calc** (`modules/mechanical-design-calc/SKILL.md`): Tính toán thiết kế cơ khí & chế tạo (ĐH CMU): tính bền trục/bánh răng/bu-lông, chuỗi dung sai lắp ghép, kiểm tra GD&T, Quick-FEA bằng Python, DFM CNC/in 3D FDM, động học cơ cấu 4 khâu, chọn vật liệu và Image-to-G-code.
- **plc-iec61131** (`modules/plc-iec61131/SKILL.md`): Kỹ năng lập trình PLC & SCADA chuẩn công nghiệp IEC 61131-3 (ST, Ladder, FBD, SFC, máy trạng thái, khóa liên động, cảnh báo HMI) tách lớp theo từng hãng: Siemens TIA Portal, Mitsubishi GX Works, Omron, Beckhoff, Rockwell, CODESYS, Modbus, OPC-UA.
- **ros2-bringup-perception** (`modules/ros2-bringup-perception/SKILL.md`): Khởi chạy phần cứng robot ROS2 (URDF/Xacro, `ros2_control`, TF2), đường ống cảm biến Perception (LiDAR, camera RGB-D, SLAM, EKF/UKF sensor fusion) và kiểm thử tự động/mô phỏng.
- **ros2-engineering** (`modules/ros2-engineering/SKILL.md`): Phát triển phần mềm robot ROS2 chuẩn sản xuất (Humble/Iron/Jazzy/Rolling): `rclpy`/`rclcpp`, `colcon`, DDS QoS, Lifecycle node, TF2, Nav2, MoveIt2, micro-ROS, Behavior Tree, watchdog an toàn và sim-to-real.
- **siemens-tia-openness** (`modules/siemens-tia-openness/SKILL.md`): Chuyên sâu tự động hóa Siemens TIA Portal V21: phân tích code SCL/LAD/SimaticML, TIA Scripting Python, C# Openness API, WinCC Unified HMI, mạng PROFINET và biến tần SINAMICS.
- **solidworks-cad** (`modules/solidworks-cad/SKILL.md`): Tri thức & tự động hóa cơ khí SolidWorks/AutoCAD (chi tiết 3D, lỗ ren, bo góc/vát mép CNC, lắp ráp, bản vẽ kỹ thuật, API COM/Python/C# và kiểm soát chất lượng bàn giao).
- **tscircuit** (`modules/tscircuit/SKILL.md`): Thiết kế mạch điện tử dạng mã nguồn (Hardware-as-Code) bằng React/TypeScript và `tsci` CLI — vẽ schematic, layout PCB, tự động đi dây (autoroute) và xuất Gerber/KiCad ngay trên Node.js.
- **zephyr-rtos** (`modules/zephyr-rtos/SKILL.md`): Hệ sinh thái phát triển Zephyr RTOS công nghiệp & IoT: West build, Devicetree, Kconfig, kernel đa luồng, CAN/CANopen/Modbus, USB, BLE, MQTT/CoAP, OTA MCUboot và kiểm thử `native_sim`.
