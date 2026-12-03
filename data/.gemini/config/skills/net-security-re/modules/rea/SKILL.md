---
name: rea
description: Reverse engineer anything with REA (Reverse Engineering Assistant) v6.7.0. Comprehensive reverse engineering across native binaries (Hopper, Ghidra, IDA, Kuna, Cutter), game engines (Unity IL2CPP metadata v24-v39, Godot PCK v2-v4), AI models (GGUF, Safetensors), GPU kernels (CUDA/HIP/PTX), modern binaries (Go, Rust, PyInstaller, Erlang BEAM), mobile (Android APK, signatures v1-v3.1, Flutter, ADB), web/Electron (source recovery, ASAR, IPC), dynamic instrumentation (Frida, GDB), and byte-equivalent feature reconstruction.
---

# REA — Reverse Engineer Anything (Enterprise v6.7.0)

> **REA (Reverse Engineering Assistant)** là bộ công cụ và máy chủ MCP chuẩn công nghiệp kết nối AI Agent trực tiếp với các engine dịch ngược, phân tích động và trích xuất bằng chứng kỹ thuật. Khác với việc đoán mò logic, REA cung cấp cơ chế **Reconstruction Ledger** nhằm chứng minh và tái tạo mã nguồn tương đương từng byte (byte-for-byte fidelity) dựa trên bằng chứng thực tế.

---

## 🏛️ TRIẾT LÝ VẬN HÀNH: BẰNG CHỨNG LÀ SỰ THẬT (Evidence-Grounded)

1. **Phân cấp nhận thức nghiêm ngặt:** Luôn phân biệt rạch ròi 4 cấp độ:
   - **Quan sát (Observation):** Dữ liệu thô từ thanh ghi, chuỗi string, opcode thực tế.
   - **Dẫn xuất (Derivation):** Kết quả phân tích trực tiếp từ AST, CFG, cross-references.
   - **Suy luận (Inference):** Logic phỏng đoán thuật toán từ ngữ cảnh và pseudocode.
   - **Điểm chưa biết (Unknown):** Những vùng mã bị obfuscated hoặc thiếu symbol phải đánh dấu rõ ràng.
2. **Reconstruction Obligation Ledger:** Khi tái tạo tính năng từ mã dịch ngược, mọi hằng số ma thuật, phép toán bitwise, và struct memory alignment phải được kiểm chứng tương đương với binary gốc.

---

## 🚀 TỔNG HỢP 9 PHÂN HỆ KỸ THUẬT TOÀN DIỆN (Capabilities Catalog)

### 1. 🎮 Dịch Ngược Game & Engine (Game Reverse Engineering)
* **Unity IL2CPP (`il2cpp`):**
  - Giải mã trực tiếp tệp `global-metadata.dat` (hỗ trợ version 24, 27, 29, 31, 39) không cần cài đặt Unity.
  - Trích xuất: Type definitions, Method signatures, Class layouts, String literals, VTable offsets.
  - Lệnh CLI: `rea inspect-il2cpp-metadata <global-metadata.dat>`
* **Godot Engine (`filesystem`):**
  - Trích xuất kho tài nguyên `*.pck` (hỗ trợ format v2, v3, v4).
  - Khôi phục cấu trúc file, script GDScript biên dịch, shaders và scene resources.
  - Lệnh CLI: `rea inspect-godot-pck <file.pck>`
* **Ghidra 16-bit DOS / PC-98:**
  - Dịch ngược phần mềm/game cổ điển Real Mode x86 16-bit.
  - Tái tạo thuật toán tính toán góc đạn, logic animation, âm thanh (như Touhou TH04, DOS executables).

---

### 2. 🤖 Phân Tích Mô Hình AI & GPU Kernel (AI/GPU Artifacts)
* **Tệp Mô hình AI (GGUF & Safetensors):**
  - Đọc metadata, tensor declarations, shape, quantization type (`Q4_K_M`, `Q8_0`, `F16`) và header trực tiếp mà **không cần nạp cả file hàng chục GB vào RAM**.
  - Lệnh CLI: `rea inspect-model-artifact <model.gguf | model.safetensors>`
* **GPU Code Objects (CUDA / HIP / PTX):**
  - Mổ xẻ fatbin, CUBIN, ELF GPU container.
  - Trích xuất tham số kernel, register allocation, shared memory usage và mã hợp ngữ **PTX Text**.
  - Lệnh CLI: `rea inspect-gpu-code-object <binary.fatbin>`

---

### 3. ⚙️ Khôi Phục Ngôn Ngữ Hiện Đại (Modern Compiled Binaries)
* **Go Binaries (`go`):**
  - Trích xuất phiên bản compiler Go, danh sách modules phụ thuộc, package paths, build settings nhúng trong ELF/PE/Mach-O mà không cần cài Go.
  - Lệnh CLI: `rea inspect-go-binary <binary>`
* **Rust Binaries (`rust`):**
  - Khai thác phần dữ liệu `.cargo_vcs_info` và `cargo-auditable` để dựng lại cây quan hệ crate, version và dependency edges.
  - Lệnh CLI: `rea inspect-rust-binary <binary>`
* **PyInstaller Executables (`python`):**
  - Tự động bóc tách cấu trúc CArchive của file Windows `.exe` đóng gói bằng PyInstaller.
  - Trích xuất: Phiên bản Python runtime, script entrypoint, và các file `.pyc` bytecode để chuyển hóa về code Python gốc.
  - Lệnh CLI: `rea inspect-python-package <app.exe>`
* **Erlang BEAM (`erlang`):**
  - Giải mã IFF chunks, atom table, export/import list, lambdas và bytecode header.

---

### 4. 🔬 Dịch Ngược Binary & Native Decompiler Integration
* **Đa nền tảng:** PE (Windows), ELF (Linux), Mach-O (macOS/iOS), WebAssembly (WASM).
* **Hỗ trợ 5 Decompiler Engine:**
  - **Hopper:** Tích hợp sâu trên macOS/Linux.
  - **Ghidra:** Tự động hóa headless database tạm thời (ephemeral), an toàn 100%.
  - **IDA Pro:** Kết nối IDA bridge ở chế độ Read-Only, không chạm vào database gốc.
  - **Kuna:** Engine decompiler hiệu năng cao thế hệ mới.
  - **Cutter & Rizin:** Phân tích mã nguồn mở độc lập (`cutter_command`, `execute_rizin_command`).
* **Tính năng native:**
  - Disassembly, Decompiled Pseudocode, Control Flow Graph (CFG), Callers/Callees tree.
  - Truy vết tham chiếu chéo (Xrefs), bảng ký hiệu (Symbols), bảng xâu ký tự (Strings).
  - Phân tích lớp Objective-C / Swift type metadata (`get_objc_classes`, `analyze_swift_types`).

---

### 5. 🌐 Web, Electron & Khôi Phục Mã Nguồn JavaScript
* **Source Recovery (Source Maps & Bundles):**
  - Tái tạo cấu trúc cây thư mục gốc (`src/`) từ Webpack, Vite, Rollup bundles hoặc `.map` files.
  - Lệnh: `rea recover-javascript-sources <bundle.js> <outputDir>`
* **Electron App Reverse Engineering:**
  - Mổ xẻ kho lưu trữ `app.asar`, kiểm tra Electron Fuses (`inspect_electron_fuses`).
  - Phân tích ranh giới IPC (`ipcRenderer.send`, `ipcMain.handle`), preload scripts và context isolation.
* **Passive Web & Network Inspection:**
  - Phân tích gói tin lưu trữ: HAR, mitmproxy dump, Fiddler SAZ (`inspect_web_network_capture`).
  - Giám sát runtime DOM và Event Listeners trên trình duyệt headless (`observe_web_execution`).

---

### 6. 📱 Android & Thiết Bị Di Động (Mobile Forensics)
* **Phân tích APK & DEX:**
  - Rà soát Manifest, quét class, decompilation qua headless JADX / JEB.
  - Giải mã tài nguyên `resources.arsc`, layouts, strings qua Apktool.
* **Kiểm tra chữ ký số APK (`apkSignature`):**
  - Phân tích toàn diện Signature Scheme v1, v2, v3, v3.1.
  - Trích xuất dấu vân tay chứng chỉ X.509, phát hiện key rotation và kiểm tra tính toàn vẹn digest.
  - Lệnh: `rea inspect-apk-signature <app.apk>`
* **Flutter Apps (`flutter`):**
  - Nhận diện engine hash, snapshot checksum và thư viện `libapp.so` theo từng kiến trúc CPU.
* **Tự động hóa ADB:**
  - Quản lý thiết bị thật / giả lập: liệt kê package, pull APK, đọc logcat, chụp màn hình, kiểm tra tiến trình nền.

---

### 7. 🧪 Can Thiệp Tiến Trình Động (Dynamic Instrumentation & Debugging)
* **Frida Instrumentation:**
  - Hook hàm native và Java/Obj-C thời gian thực (`instrument_with_frida`).
  - Bẻ khóa runtime, theo dõi tham số gọi hàm và trích xuất dữ liệu trong bộ nhớ (memory dumping).
  - Quản lý phiên: `start_frida_session`, `load_frida_script`, `close_frida_session`.
* **GDB / LLDB & Rizin Debugger:**
  - Đính kèm tiến trình, đặt breakpoint, đọc thanh ghi, kiểm tra bộ nhớ stack/heap (`start_gdb_session`).

---

### 8. 🛡️ An Ninh Hệ Thống, Crash Forensics & Firmware
* **PE Authenticode & DLL Imports:**
  - Kiểm tra chứng chỉ số `WIN_CERTIFICATE`, PKCS#7 signer.
  - Đọc bảng Delay-load DLLs, Import Address Table (IAT) RVAs và băm `pefile_import_hash`.
* **Phân tích Crash Dumps:**
  - **Apple IPS:** Phân tích crash dump `.ips` của iOS/macOS (threads, registers, crash classes).
  - **Linux Crashes:** Phân tích core dump qua pwntools / GDB pwndbg.
* **Firmware Analysis:**
  - Tích hợp Binwalk / Unblob: Quét header, nhận diện vùng flash, giải nén filesystem (SquashFS, CramFS).
* **Tín hiệu số & Logic Analyzer:**
  - Giải mã tín hiệu xung logic từ tệp ghi âm sigrok (`decode_signal_recording`).
* **Cơ sở dữ liệu SQLite nhúng:**
  - Trích xuất cấu trúc bảng, indexes, triggers và dữ liệu thô từ file SQLite/WAL snapshot.

---

### 9. 🏆 Quy Trình Tái Thiết Kế Tính Năng (Reconstruction Obligation Ledger)
1. **Lập sổ nghĩa vụ tái tạo (`build_reconstruction_obligation_ledger`):**
   - Liệt kê toàn bộ các ràng buộc: kiểu dữ liệu, độ rộng bit (32/64-bit), thứ tự byte (endianness), giá trị trả về của hàm mục tiêu.
2. **Triển khai mã nguồn tái tạo (C/C++/Rust/Python):**
   - Viết mã nguồn tái hiện chính xác logic nghiệp vụ.
3. **Đánh giá độ phủ bằng chứng (`evaluate_reconstruction_coverage`):**
   - Chạy test suite đối chiếu kết quả giữa mã gốc và mã mới trên hàng ngàn ca kiểm thử (như case study DX-Ball pass 3,205 test case, khớp 100% từng byte assembly).

---

## 🛠️ DANH MỤC CÔNG CỤ MCP REA SẴN CÓ TRÊN HỆ THỐNG

| Danh Mục | Tên Tool MCP |
| :--- | :--- |
| **Game & Engine** | `inspect_il2cpp_metadata`, `inspect_godot_pck`, `decompile_jeb_item`, `cutter_command` |
| **AI & GPU** | `inspect_model_artifact`, `inspect_gpu_code_object` |
| **Go & Rust & Python** | `inspect_go_binary`, `inspect_rust_binary`, `inspect_python_package` |
| **Native Disassembly** | `open_binary`, `procedure_assembly`, `procedure_pseudo_code`, `read_function_instructions`, `xrefs`, `search_strings`, `get_call_graph` |
| **Web & Electron** | `recover_javascript_sources`, `analyze_javascript_application`, `inspect_electron_fuses`, `observe_web_execution`, `inspect_web_network_capture` |
| **Android & Mobile** | `inspect_android_package`, `search_android_classes`, `inspect_apk_signature`, `identify_flutter_build`, `decode_android_resources`, `pull_adb_package` |
| **Dynamic Frida / GDB** | `instrument_with_frida`, `start_frida_session`, `load_frida_script`, `start_gdb_session`, `start_rizin_debug_session` |
| **Forensics & Firmware** | `inspect_sqlite_database`, `extract_firmware`, `inspect_pe_resources`, `inspect_pcap_capture`, `decode_signal_recording` |
| **Reconstruction** | `build_reconstruction_obligation_ledger`, `evaluate_reconstruction_coverage`, `verify_reconstruction` |

---

## 💻 CÚ PHÁP THỰC THI (CLI & MCP)

Bạn có thể chạy lệnh qua CLI:
```bash
npx rea-agents@latest <command> [arguments] --json
```
Hoặc gọi trực tiếp thông qua **REA MCP Server** đã được tích hợp sẵn trong phiên làm việc.
