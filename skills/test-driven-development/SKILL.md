---
name: test-driven-development
description: Use when implementing any feature, bugfix, refactor or behavior change - failing test first, then minimal code.
---
# Test-Driven Development

**No production code without a failing test first.** If code was written before its test, delete it and restart from the test. No test needed for changes that alter no behavior: typos, comments, formatting, pure renames. Other exceptions (prototypes, generated code, config) need the user's OK.

1. **RED:** one behavior, a clear name, real code (mock only when unavoidable).
2. **Watch it fail:** it must fail (not error) for the expected reason. If it passes, it's testing existing behavior, so fix the test.
3. **GREEN:** the simplest code that passes. No extra options or features.
4. **Watch it pass:** run the **whole project suite**, with clean output. Report every failure by name, including ones you didn't cause.
5. **REFACTOR** while green: remove duplication, improve names. No new behavior.

Bug fix means a failing test that reproduces the bug, then the fix. A hard-to-test design is a design problem: simplify the interface or inject dependencies.

Before writing or changing tests, read [writing-good-tests.md](writing-good-tests.md): name the change that would make the test fail, assert on behavior rather than mocks, keep test-only code out of production.
