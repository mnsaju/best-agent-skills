---
name: security-and-hardening
description: Use when writing code that handles user input, auth, sessions, uploads, webhooks, external fetches, secrets, PII, payments, dependencies, or LLM calls.
---
# Security and Hardening

**Threat model first:** map the trust boundaries, name the assets, and run STRIDE over each boundary:

| Threat | Mitigation |
|---|---|
| Spoofing | auth, signatures |
| Tampering | integrity checks, parameterized queries |
| Repudiation | audit logs |
| Information disclosure | encryption, field allowlists, generic errors |
| Denial of service | limits, timeouts |
| Elevation of privilege | authz checks, least privilege |

Write abuse cases as your first tests.

**Always:**
- Validate input at the boundary with a schema (reject with 422).
- Parameterize queries and shell calls.
- Use framework auto-escaping. Raw HTML goes through an allowlist sanitizer.
- Check authorization on every request, against the resource owner.
- Hash passwords with bcrypt (≥12 rounds), scrypt or argon2.
- Cookies: `httpOnly`, `secure`, `sameSite` lax or strict.
- Security headers (CSP from `default-src 'self'`, HSTS), CORS from an explicit origin list.
- HTTPS everywhere.
- Strip sensitive fields from responses.
- Rate limits: strict on auth (~10 per 15 min), backed by a shared store when there are multiple instances.

**Ask first:** auth changes, new sensitive-data types, new integrations, CORS changes, upload handlers, rate-limit changes, privilege grants.

**Never:** commit secrets, log secrets or PII, trust client-side validation, use `eval` or `innerHTML` on user data, keep auth tokens in localStorage, expose stack traces.

**Specifics:**
- **Uploads:** MIME allowlist, size cap, magic-byte check.
- **SSRF:** allowlist scheme and host, block private and metadata IPs after DNS resolution, no redirects.
- **Destructive operations on derived paths:** trust follows whoever wrote the value. Canonicalize and confine it to an allowed root.
- **Secrets:** from env only. Commit `.env.example`, gitignore real `.env*`.
- **Dependencies:**
  - Use one lockfile per install boundary.
  - Disable install scripts on first install.
  - Run the native audit (e.g. `npm audit`) before release and triage by reachability.
  - Review new packages for typosquats.
- **Privacy:** classify fields, collect only for a stated purpose, set a TTL and a real delete path (backups included), support export, correct and delete, gate vendor sharing on consent.
- **LLMs:** model output is untrusted input. Treat context text as possible prompt injection. Keep secrets, other tenants' data and the system prompt out of context. Scope tool permissions.

Code patterns: `references/hardening-patterns.md`. Sign-off: walk `references/shared/security-checklist.md`.
