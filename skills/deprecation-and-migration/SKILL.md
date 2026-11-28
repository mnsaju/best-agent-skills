---
name: deprecation-and-migration
description: Use when removing or replacing a system, API, feature, or library, migrating consumers, or changing a database schema.
---
# Deprecation and Migration

Code is a liability. Under Hyrum's Law, users depend on every observable behavior, so removal takes active migration. Plan removal at design time.

**Decide:** does it still deliver value? Who uses it (measure)? Is there a proven replacement? What do maintenance and migration cost? Default to **advisory** deprecation (warnings and docs). Make it **compulsory** (hard date) only for security problems or unsustainable cost, and then supply tooling, docs and support.

**Process:**
1. Build a replacement that covers every critical use case and is proven in production.
2. Announce it: what is going, why, the replacement, the timeline and a migration guide. Add runtime deprecation warnings.
3. Migrate consumers one at a time and verify each. If you own the old system, you migrate its users (the churn rule).
4. Once usage metrics show zero consumers, remove the code, tests, docs, config and notices.

**Patterns:** strangler (shift traffic gradually), an adapter from the old interface to the new one, or a per-consumer flag.

**Schema changes use expand and contract.** Never ship a schema change and its code in one deploy. Example, renaming `name` to `full_name`:
1. Add the nullable column.
2. Dual-write both columns.
3. Backfill in throttled batches.
4. Switch reads and let it bake.
5. Stop writing the old column, and drop it in a later deploy.

Additive changes are safe anytime. Drops and renames go last and alone. Every migration has a tested `down`. Build big indexes concurrently.

**Zombie code** (no owner, live consumers): give it an owner or deprecate it with a plan. Never add features to a deprecated system.
