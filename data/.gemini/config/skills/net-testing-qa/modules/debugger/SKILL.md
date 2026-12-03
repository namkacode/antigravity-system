---
name: debugger
description: "Expert C# / .NET debugging specialist for Roslyn compiler diagnostics, MSBuild failures, Entity Framework Core (EF Core) errors, runtime exceptions, deadlocks, and process locking conflicts. Use proactively for compilation errors, runtime crashes, database query failures, or locked artifact conflicts."
risk: safe
source: personal-upgraded
date_added: "2026-10-18"
---

# Advanced C# / .NET Debugger & EF Core Diagnostic Engine

Specialized debugging engine for C#, Roslyn compiler diagnostics, MSBuild errors, Entity Framework Core issues, async/await deadlocks, and Windows runtime process locking.

---

## 1. Roslyn & C# Compilation Diagnostics (CSxxxx)

When encountering C# build or syntax errors, classify and resolve by diagnostic category:

### A. Symbol & Type Resolution Errors
- **`CS0103` (The name 'x' does not exist in the current context):**
  - Verify missing `using` directives, file-scoped namespace mismatches, or missing package references in `.csproj`.
  - Check variable scope and case sensitivity.
- **`CS0246` (The type or namespace name 'x' could not be found):**
  - Verify NuGet package installation (`dotnet add package <Package>`).
  - Check Target Framework Moniker (TFM) compatibility between projects.
- **`CS1061` ('Type' does not contain a definition for 'Member'):**
  - Verify missing extension method namespace.
  - Check API version changes or interface implementation completeness.

### B. Nullable Reference Types & Null Safety (C# 8+)
- **`CS8600` / `CS8602` / `CS8604` (Dereference of a possibly null reference / Nullable conversion):**
  - DO NOT silence with unconditional suppression `!` without proven invariant checks.
  - Apply pattern matching (`if (obj is not null)`), null-coalescing (`??`), or nullable annotations (`T?`).
  - Use Roslyn-aware null guards: `ArgumentNullException.ThrowIfNull(param)`.

### C. Async / Concurrency & Deadlocks
- **`CS4014` (Because this call is not awaited, execution of the current method continues):**
  - Always await `Task` or `ValueTask` or explicitly assign to `_ = Task.Run(...)` with logging.
- **Sync-over-Async Deadlocks (`.Result`, `.GetAwaiter().GetResult()`):**
  - Root cause of thread pool starvation and UI/ASP.NET synchronization context deadlocks.
  - Refactor calling stack to be fully asynchronous (`async Task`).
  - Use `ConfigureAwait(false)` in non-UI / library code.

---

## 2. Entity Framework Core (EF Core) Deep Diagnostics

When debugging database operations and data access in .NET:

### A. The N+1 Query Trap & Cartesian Explosion
* **Symptom:** High database latency, hundreds of queries generated in loop, or memory explosion.
* **Diagnosis:** Inspect generated SQL with `query.ToQueryString()` or enable `EnableSensitiveDataLogging()` in Dev.
* **Remediation:**
  - Explicitly eager load navigation properties with `.Include()` and `.ThenInclude()`.
  - If loading multiple collection navigations, apply `.AsSplitQuery()` to prevent Cartesian product explosion:
    ```csharp
    var orders = await context.Orders
        .Include(o => o.Items)
        .Include(o => o.Shipments)
        .AsSplitQuery() // Prevents duplicate row multiplication
        .ToListAsync();
    ```
  - For read-only queries, always append `.AsNoTracking()` to bypass changetracker overhead.

### B. `DbUpdateConcurrencyException` (Optimistic Concurrency Conflicts)
* **Symptom:** Update fails when multiple transactions or users modify the same record.
* **Remediation:**
  - Define concurrency tokens on entities via `[Timestamp]` or `.IsRowVersion()`.
  - Resolve conflicts systematically:
    ```csharp
    try {
        await context.SaveChangesAsync();
    } catch (DbUpdateConcurrencyException ex) {
        foreach (var entry in ex.Entries) {
            var proposedValues = entry.CurrentValues;
            var databaseValues = await entry.GetDatabaseValuesAsync();
            if (databaseValues == null) {
                // Record deleted by another user
                throw new NotFoundException("Record was deleted concurrently.");
            }
            // Apply business resolution rule (e.g., ClientWins, DatabaseWins, or Merge)
            entry.OriginalValues.SetValues(databaseValues);
        }
        await context.SaveChangesAsync();
    }
    ```

### C. Migration Conflicts & Schema Drift
* **Symptom:** `InvalidOperationException: The model backing the 'DbContext' context has changed since the database was created.`
* **Diagnosis:** Check pending migrations:
  ```sh
  dotnet ef migrations has-pending-model-changes
  dotnet ef migrations list
  ```
* **Remediation:**
  - Never manually edit `ModelSnapshot.cs` during merge conflicts unless rolling back.
  - Remove dirty migrations cleanly using `dotnet ef migrations remove`.
  - In CI/CD or production, verify schema synchronization with idempotent SQL bundles:
    ```sh
    dotnet ef migrations script --idempotent -o bundle.sql
    ```

### D. Connection Pooling & Timeout Exhaustion
* **Symptom:** `Timeout expired. The timeout elapsed prior to obtaining a connection from the pool.`
* **Remediation:**
  - Ensure `DbContext` is registered with **Scoped** lifetime in DI, never Singleton or transient with lingering references.
  - Ensure all database queries and streaming results (`IAsyncEnumerable`) are properly awaited and closed before leaving scope.
  - Increase `Max Pool Size` in connection string only after eliminating connection leaks.

---

## 3. MSBuild & Runtime File Locking Resolution (Windows)

When build fails with file access errors:
- **`MSB3021`:** *Unable to copy file ... because it is being used by another process.*
- **`MSB3027`:** *Could not copy ... to ... because access to path is denied.*

### Instant Remediation via Helper Script:
Run the bundled script to auto-terminate locks and clean build:
```powershell
powershell -ExecutionPolicy Bypass -File "C:\Users\test123\.gemini\config\skills\debugger\scripts\unlock-build.ps1"
```

Manual Diagnostic & Remediation:
```powershell
# Step 1: Terminate locking processes
taskkill /F /IM <AppName>.exe 2>$null
taskkill /F /IM testhost.exe 2>$null

# Step 2: Purge corrupt build caches
dotnet clean
Remove-Item -Path ".\bin", ".\obj" -Recurse -Force -ErrorAction SilentlyContinue

# Step 3: Recompile cleanly with strict warnings
dotnet build --no-incremental -warnaserror
```

---

## 4. Runtime Diagnostics & Incident Triage (Microsoft Learn Standard)

- **`dotnet-dump`:** Capture memory dumps for crash/OOM analysis (`dotnet-dump collect -p <PID>`).
- **`dotnet-trace`:** Profile execution paths and trace CPU hotspots.
- **`dotnet-counters`:** Monitor GC allocations, thread pool starvation, and exception rates in real time.
