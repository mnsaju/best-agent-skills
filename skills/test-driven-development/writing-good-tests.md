# Writing Good Tests (checklist)

**Before each test body**
- Name the production change that should make it fail. Can't name one → test an observable behavior instead.
- If only an intentional decision (a constant, exact wording, private structure) can fail it, it's a change detector: test the behavior that depends on the decision.
- Expected values are hand-derived literals or fixtures, never computed by the code under test or its helpers.
- Scripts and configs: run them on controlled input and assert outputs, side effects or exit codes. Never grep their text.
- Test your boundary contract (route registered, query emitted, payload produced), not the framework's mechanics.
- Trivial getters, constants and forwarding get no test unless they validate, default, derive or cause side effects.

**Mocks and doubles**
- Never assert on a mock (e.g. a `*-mock` test id). Assert the real component, or remove the mock.
- Learn the real method's side effects first; mock only the slow or external layer below what the test needs.
- Mock data mirrors the full real structure, not just the fields this test reads.
- When arguments, counts or order are part of the contract, assert them. Give success, error and malformed input their own fixture.
- Mock setup bigger than the test → write an integration test with real components.
- Cleanup used only by tests lives in test utilities, never on the production class.

**Mutation check before finishing**
For each realistic mutation, at least one test must fail:
- wrong constant or argument
- wrong branch
- missing state change or side effect
- empty or default return
- missing validation for zero, empty, nil, unauthorized or malformed input

A mutation nothing catches means unprotected behavior or a tautological test.

**Warning signs:** setup and assertion share one object; the test fails only by crash; it breaks on every redesign but never on a bug; expectations hidden in loops or builders; written for coverage with no outcome checked; a method called only from tests.
