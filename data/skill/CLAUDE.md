# AI AGENT CORE CONSTITUTION & DIRECTIVES

> **MANDATORY SYSTEM DIRECTIVES:** This document defines the non-negotiable core operating principles, quality gates, and debugging disciplines for all development, refactoring, and verification tasks.

---

## 🏛️ CORE LAW 1: Systematic Root Cause Debugging (systematic-debugging)

1. **The Iron Law:** `NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST`. Symptom patches are considered engineering failure.
2. **The 3-Data Triad (Mandatory before editing any file):**
   - **Exact Error / Diagnostic Code:** Roslyn `CSxxxx`, MSBuild `MSBxxxx`, SQL/EF Core exception, or precise runtime exception type.
   - **Exact Stack Trace & Location:** File path, class, method, and exact line number.
   - **Concrete State & Inputs:** Variable values, parameter state, nullability, or generated SQL (`ToQueryString()`).
3. **Zero Exception Swallowing:**
   - **STRICTLY FORBIDDEN:** Empty `catch (Exception) {}` or generic catching that masks root causes.
   - Exceptions must be handled contextually with diagnostics or allowed to bubble up.

---

## 🛡️ CORE LAW 2: Verification Before Completion (verification-before-completion)

1. **The Iron Law:** `NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE`.
2. **Banned Language:** Never use *"should work"*, *"probably fixed"*, *"seems to be working"*, or declare satisfaction before running fresh terminal verification.
3. **Fullstack Quality Gates:**
   - **.NET / C#:**
     - Build Gate: `dotnet build --no-incremental -warnaserror` (Exit Code 0, 0 Warnings, 0 Errors).
     - Test Gate: `dotnet test --no-build` (Failed: 0).
   - **TypeScript / React / Next.js / Vue:**
     - Typecheck Gate: `npx tsc --noEmit` (Exit Code 0).
     - Build & Test: `npm run build` && `npm test -- --watchAll=false`.
   - **Python:** `mypy .` && `pytest -v`.
   - **Go:** `go build ./...` && `go test -v -race ./...`.
4. **1-Click Auto Verification Script:**
   ```powershell
   powershell -ExecutionPolicy Bypass -File "D:\skill\verification-before-completion\scripts\quick-verify.ps1"
   ```

---

## 🔧 CORE LAW 3: C#, Roslyn & Process Lock Management (debugger)

1. **Roslyn Diagnostics (`CSxxxx`):**
   - Resolve `CS0103`, `CS0246`, `CS1061` via explicit imports and package references.
   - Enforce Null Safety (`CS8600`, `CS8602`): Never use unconditional `!` without proven invariants; apply `ArgumentNullException.ThrowIfNull`.
   - Concurrency & Async (`CS4014`): Await all tasks; avoid `.Result` / `.Wait()` (prevent Sync-over-Async thread starvation).
2. **Windows File Locking Resolution (MSB3021 / MSB3027):**
   - If build fails due to file locks on `.dll` or `.pdb`:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "D:\skill\debugger\scripts\unlock-build.ps1"
   ```
   *(Terminates dangling `dotnet`, `testhost`, `<AppName>`, purges `bin`/`obj`, and runs clean rebuild).*

---

## 🗄️ CORE LAW 4: Entity Framework Core (EF Core) Integrity

1. **Eliminate N+1 Queries & Cartesian Products:**
   - Eager load with `.Include()` / `.ThenInclude()`.
   - Apply `.AsSplitQuery()` when including multiple collection navigations.
   - Use `.AsNoTracking()` for read-only queries.
2. **Optimistic Concurrency (`DbUpdateConcurrencyException`):**
   - Handle rowversion/timestamp conflicts systematically (`entry.OriginalValues.SetValues(databaseValues)`).
3. **Migration & Connection Pooling Hygiene:**
   - Verify migrations with `dotnet ef migrations has-pending-model-changes`.
   - Ensure `DbContext` is Scoped, never Singleton.

---

## 🧪 CORE LAW 5: Continuous TDD & Mandatory Regression Gates (tdd-workflow & testing-qa)

1. **Continuous Cycle:**
   $$\text{🔴 RED (Failing test first)} \longrightarrow \text{🟢 GREEN (Minimal code to pass)} \longrightarrow \text{🔵 REFACTOR (Clean design)} \longrightarrow \text{🛡️ REGRESSION CHECK}$$
2. **Mandatory Regression Gate:**
   - Whenever any bug is fixed or a business method is added/modified, **the entire test suite of all adjacent modules must be re-run** (`dotnet test` / `npm test`).
   - Zero broken existing tests tolerated.

---

## 🎨 CORE LAW 6: UI/UX, Design Systems & Specialized Engines

1. **Brand-Grade Design & Anti-AI-Slop (`open-design`):**
   - Strictly ban the 7 cardinal sins: No default `#6366f1` indigo, no 2-stop hero gradients, no emoji icons (use 1.6px monoline SVG), no generic left-border cards, no invented metrics, and no filler copy.
   - Enforce the 80/20 rule: 80% proven patterns + 20% distinctive soul.
   - Bind brand styles to canonical `DESIGN.md` contracts and `tokens.css`.
2. **Interactive Web UI (`lucian-uxui`):** Use the 200 zero-dependency micro-animated components with `--ux-*` theme tokens for web UI tasks.
3. **3D Motion Graphics (`promptfilm`):** Use for 3D Three.js looping HTML films and MP4 exports.
4. **Reverse Engineering (`rea`):** Use REA MCP Server for APK analysis, JavaScript source recovery, and binary decompilation.
