---
name: api-and-interface-design
description: Use when designing or changing a public interface - REST/GraphQL endpoints, module boundaries, component props, type contracts.
---
# API and Interface Design

**Hyrum's Law:** every observable behavior (error text, ordering, timing) becomes a contract. Expose things deliberately and never leak implementation details. Avoid making consumers juggle several versions.

- **Contract first:** define the types and schema before implementing.
- **One error shape everywhere**, e.g. `{error:{code,message,details}}` with the matching HTTP status. Never mix throwing, returning `null` and returning `{error}`.
- **Validate at boundaries:** route and form handlers, env loading, and **third-party responses (untrusted)**. Don't re-validate between internal typed functions.
- **Add, don't modify:** add optional fields and new endpoints. Never change a field's type or remove a field in place.
- **REST:**
  - Plural nouns with no verbs (`GET/POST /api/tasks`, `PATCH /api/tasks/:id`).
  - camelCase fields and params, `is/has/can` for booleans, UPPER_SNAKE for enums.
  - Lists are paginated (`?page&pageSize`, or a cursor) and return `{data, pagination}`. Filter with query params.
  - PATCH accepts partial objects.
- **TypeScript:** discriminated unions for variants, separate input and output types, branded ID types.

**Idempotency keys:**
- Derive the key from the intent (client or event ID), never from the attempt (a fresh UUID or a timestamp).
- Claim the key atomically with a unique insert. Never SELECT then INSERT.
- Store a hash of the body. The same key with a different body gets an error.
- An in-flight duplicate gets 409, a bounded wait, or 202 plus a status URL. Never let it run twice.
- A timeout is an *unknown* outcome: record the intent before calling, then reconcile.
- Keep keys longer than the longest retry or DLQ replay path.
