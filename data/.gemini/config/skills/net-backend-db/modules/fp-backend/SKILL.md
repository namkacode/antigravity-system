---
name: fp-backend
description: Functional programming patterns for Node.js/Deno backend development using fp-ts, ReaderTaskEither, and functional dependency injection
version: 1.0.0
author: kadu
tags:
  - fp-ts
  - typescript
  - backend
  - functional-programming
  - node
  - deno
  - dependency-injection
  - reader-task-either
---

# fp-ts Backend Patterns

Functional programming patterns for building type-safe, testable backend services using fp-ts.

## Core Concepts

### ReaderTaskEither (RTE)

The `ReaderTaskEither<R, E, A>` type is the backbone of functional backend development:
- **R** (Reader): Dependencies/environment (database, config, logger)
- **E** (Either left): Error type
- **A** (Either right): Success value

```typescript
import * as RTE from 'fp-ts/ReaderTaskEither'
import * as TE from 'fp-ts/TaskEither'
import { pipe } from 'fp-ts/function'

// Define your dependencies
type Deps = {
  db: DatabaseClient
  logger: Logger
  config: Config
}

// Define domain errors
type AppError =
  | { _tag: 'NotFound'; resource: string; id: string }
  | { _tag: 'ValidationError'; message: string }
  | { _tag: 'DatabaseError'; cause: unknown }
  | { _tag: 'Unauthorized'; reason: string }

// A service function
const getUser = (id: string): RTE.ReaderTaskEither<Deps, AppError, User> =>
  pipe(
    RTE.ask<Deps>(),
    RTE.flatMap(({ db, logger }) =>
      pipe(
        RTE.fromTaskEither(db.users.findById(id)),
        RTE.mapLeft((e): AppError => ({ _tag: 'DatabaseError', cause: e })),
        RTE.flatMap(user =>
          user
            ? RTE.right(user)
            : RTE.left({ _tag: 'NotFound', resource: 'User', id })
        ),

---

## Progressive Disclosure Reference Guide

> **Optimization Note (`agentskills.io` Progressive Disclosure):** The complete original specification (1316 lines, 100% preserved) has been moved to `references/detailed-guide.md` to prevent context dilution. Read only the specific line range needed below:

- **fp-ts Backend Patterns** — `references/detailed-guide.md` (lines 1–4)
  - **Core Concepts** — `references/detailed-guide.md` (lines 5–51)
  - **Service Layer Patterns** — `references/detailed-guide.md` (lines 52–216)
  - **Functional Dependency Injection** — `references/detailed-guide.md` (lines 217–369)
  - **Database Operations** — `references/detailed-guide.md` (lines 370–555)
  - **Middleware Patterns** — `references/detailed-guide.md` (lines 556–782)
  - **Error Handling Patterns** — `references/detailed-guide.md` (lines 783–1037)
  - **Testing Strategies** — `references/detailed-guide.md` (lines 1038–1257)
  - **Quick Reference** — `references/detailed-guide.md` (lines 1258–1316)
