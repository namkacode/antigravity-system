---
name: fp-refactor
description: Comprehensive guide for refactoring imperative TypeScript code to fp-ts functional patterns
version: 1.0.0
author: fp-ts-skills
tags:
  - fp-ts
  - refactoring
  - functional-programming
  - typescript
  - migration
  - either
  - option
  - task
  - reader
---

# Refactoring Imperative Code to fp-ts

This skill provides comprehensive patterns and strategies for migrating existing imperative TypeScript code to fp-ts functional programming patterns.

## Table of Contents

1. [Converting try-catch to Either/TaskEither](#1-converting-try-catch-to-eithertaskeither)
2. [Converting null checks to Option](#2-converting-null-checks-to-option)
3. [Converting callbacks to Task](#3-converting-callbacks-to-task)
4. [Converting class-based DI to Reader](#4-converting-class-based-di-to-reader)
5. [Converting imperative loops to functional operations](#5-converting-imperative-loops-to-functional-operations)
6. [Migrating Promise chains to TaskEither](#6-migrating-promise-chains-to-taskeither)
7. [Common Pitfalls](#7-common-pitfalls)
8. [Gradual Adoption Strategies](#8-gradual-adoption-strategies)
9. [When NOT to Refactor](#9-when-not-to-refactor)

---


---

## Progressive Disclosure Reference Guide

> **Optimization Note (`agentskills.io` Progressive Disclosure):** The complete original specification (1764 lines, 100% preserved) has been moved to `references/detailed-guide.md` to prevent context dilution. Read only the specific line range needed below:

- **Refactoring Imperative Code to fp-ts** — `references/detailed-guide.md` (lines 1–4)
  - **Table of Contents** — `references/detailed-guide.md` (lines 5–18)
  - **1. Converting try-catch to Either/TaskEither** — `references/detailed-guide.md` (lines 19–264)
  - **2. Converting null checks to Option** — `references/detailed-guide.md` (lines 265–458)
  - **3. Converting callbacks to Task** — `references/detailed-guide.md` (lines 459–615)
  - **4. Converting class-based DI to Reader** — `references/detailed-guide.md` (lines 616–859)
  - **5. Converting imperative loops to functional operations** — `references/detailed-guide.md` (lines 860–1103)
  - **6. Migrating Promise chains to TaskEither** — `references/detailed-guide.md` (lines 1104–1304)
  - **7. Common Pitfalls** — `references/detailed-guide.md` (lines 1305–1440)
  - **8. Gradual Adoption Strategies** — `references/detailed-guide.md` (lines 1441–1581)
  - **9. When NOT to Refactor** — `references/detailed-guide.md` (lines 1582–1727)
  - **Quick Reference: Imperative to fp-ts Mapping** — `references/detailed-guide.md` (lines 1728–1752)
  - **Summary** — `references/detailed-guide.md` (lines 1753–1764)
