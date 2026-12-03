---
name: tdd-workflow
description: "Test-Driven Development (TDD) workflow enforcing the continuous RED-GREEN-REFACTOR cycle. Mandates writing a failing test before writing production code, and running full regression testing after every modification or new business feature."
risk: safe
source: personal-upgraded
date_added: "2026-10-18"
---

# Test-Driven Development (TDD) Continuous Workflow

> Write tests first, code second, verify regression always.

---

## The Continuous TDD Cycle

```
      🔴 RED
Write a focused failing test
(Run test → Must fail for the expected reason)
         ↓
      🟢 GREEN
Write minimal production code
(Run test → Must pass)
         ↓
      🔵 REFACTOR
Clean architecture, eliminate duplication
(Run test → Must remain green)
         ↓
      🛡️ REGRESSION CHECK
Run full test suite for all adjacent modules
(Zero regressions tolerated)
         ↓
       REPEAT
```

---

## 1. The Three Laws of TDD

1. **Law 1:** You are not allowed to write any production code unless it is to make a failing unit test pass.
2. **Law 2:** You are not allowed to write more of a unit test than is sufficient to fail; and compilation failures are failures.
3. **Law 3:** You are not allowed to write more production code than is sufficient to pass the one failing unit test.

---

## 2. Phase-by-Phase Discipline

### 🔴 Phase 1: RED (Test Must Fail First)
* Write a single test defining the expected behavior, edge case, or bug scenario.
* **Run Test:** Execute `dotnet test --filter <FullyQualifiedName>` (or equivalent test runner).
* **Confirm Expected Failure:** Verify the test fails because the feature is missing or the bug is triggered, NOT because of an invalid test setup.

### 🟢 Phase 2: GREEN (Minimal Implementation)
* Implement only the minimal code necessary to make the test pass.
* Do not write unrequested features, premature optimizations, or speculative code.
* **Run Test:** Confirm the test passes cleanly.

### 🔵 Phase 3: REFACTOR (Code Health & Clean Architecture)
* Improve design, readability, naming, and reduce duplication while maintaining 100% green tests.
* Ensure adherence to SOLID, clean architecture, and modern language idioms.
* Re-run tests after every small refactor step.

### 🛡️ Phase 4: Mandatory Regression Check
* **Ironclad Rule:** Every time a bug is fixed or a new business method is added, you MUST execute the entire test suite:
  ```sh
  dotnet test --no-build
  ```
* Ensure all adjacent components and existing business workflows continue to pass with 0 failures.

---

## 3. C# / .NET Testing Patterns (xUnit / NUnit / FluentAssertions)

```csharp
[Fact]
public void CalculateDiscount_WhenOrderExceedsThreshold_AppliesTenPercent()
{
    // 1. Arrange
    var service = new DiscountService();
    var order = new Order { TotalAmount = 150m };

    // 2. Act
    var result = service.CalculateDiscount(order);

    // 3. Assert
    result.Should().Be(15m);
}
```

* Use descriptive test names: `MethodName_StateUnderTest_ExpectedBehavior`.
* Follow the AAA pattern (Arrange, Act, Assert).
* Test edge cases: `null`, `string.Empty`, boundary values (`0`, `-1`, `int.MaxValue`), async cancellation tokens.
