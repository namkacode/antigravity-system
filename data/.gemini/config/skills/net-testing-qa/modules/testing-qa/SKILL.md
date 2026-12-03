---
name: testing-qa
description: "Comprehensive software testing and continuous quality assurance (QA) workflow across .NET, TypeScript, Python, and Go. Enforces regression testing on adjacent modules after every bug fix or feature addition, automated test suite execution, and strict quality gate compliance."
risk: safe
source: personal-upgraded
date_added: "2026-10-18"
---

# Continuous Fullstack Testing & Quality Assurance (Testing-QA)

Comprehensive QA workflow ensuring software reliability, automated test coverage, regression prevention, and production-ready quality gates across modification cycles.

---

## 1. Continuous QA Cycle (Bug Fix & Feature Addition)

Whenever a developer or agent fixes a bug or implements a business function:

```
+-------------------------------------------------------+
|  1. Scope Analysis & Test Planning                    |
|     - Identify modified code and all adjacent modules |
+-------------------------------------------------------+
                           |
+-------------------------------------------------------+
|  2. Targeted Test Execution                           |
|     - Run unit / integration tests for changed method |
+-------------------------------------------------------+
                           |
+-------------------------------------------------------+
|  3. Mandatory Regression Gate (All Adjacent Features) |
|     - Run complete suite (dotnet test, npm test, etc) |
|     - Guarantee 0 broken existing tests               |
+-------------------------------------------------------+
                           |
+-------------------------------------------------------+
|  4. Quality Gate Signoff                              |
|     - 0 Compiler / Linter Warnings                    |
|     - 0 Failed Tests, clean teardown of DB state      |
+-------------------------------------------------------+
```

---

## 2. Mandatory Regression Testing Protocol

* **Rule:** Never consider a task done simply because the isolated unit test for the new code passes.
* **Regression Commands by Stack:**
  - **.NET:** `dotnet test --no-build --verbosity normal`
  - **Node.js / TS:** `npm test -- --watchAll=false`
  - **Python:** `pytest -v`
  - **Go:** `go test -v ./...`
* **Verification Check:**
  1. Did any existing feature fail?
  2. Did test execution duration spike unexpectedly?
  3. Were any mocks or database transactions left uncommitted/leaked?

---

## 3. Testing Pyramid & Test Types

### A. Unit Tests (Fast, Isolated, High Volume)
- Test isolated business logic in memory.
- Mock external I/O (Database, HTTP clients, File system) using interfaces and mocking libraries (e.g., `Moq`, `NSubstitute`, `jest.mock`).
- Cover boundary values, null arguments, and invalid formats.

### B. Integration Tests (Component Interoperability & Database)
- Test API endpoints and database operations (e.g., using `WebApplicationFactory<Program>` with Testcontainers or SQLite In-Memory in .NET).
- Verify database migrations, transactions, and repository queries without mocking the DB engine.

### C. End-to-End (E2E) & Smoke Tests
- Verify critical user journeys using automated tools (e.g., Playwright).
- Confirm API contracts, authentication headers, and response formats.

---

## 4. Quality Gate Checklist Before Release

Every deliverable must satisfy the following checklist before merge or delivery:

- [ ] **Clean Build:** Strict compilation succeeds with 0 warnings (`dotnet build --no-incremental -warnaserror` or `npx tsc --noEmit && npm run build`).
- [ ] **Targeted Tests:** New functionality is backed by explicit unit/integration tests.
- [ ] **Regression Suite:** All existing tests pass without regressions (`Failed: 0`).
- [ ] **Exception Hygiene:** No empty catch blocks, all errors provide actionable context.
- [ ] **Data Integrity:** Database queries avoid N+1 and handle concurrency tokens properly.
