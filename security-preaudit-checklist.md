# AI Code Pre-Launch Security Pre-Audit Checklist

**SecondAsk** · Most customers didn't say no. Nobody asked twice.

A focused pre-launch checklist for AI-generated and vibe-coded apps, covering the three failure classes that hurt indie launches most: **authentication, payment webhooks, and file uploads**. Run it against every pull request diff before you ship.

> **Scope and honesty:** This is a *pre-audit* — a structured review of your diff for common, high-impact mistakes. It is **not** a professional security audit, not a penetration test, and not a substitute for either. Only review code you own or are authorized to review.

## How to use

1. Open your PR diff. For each item below, mark Pass / Fail / N/A with a file:line reference.
2. Any **Critical** fail = do not ship until fixed.
3. Re-run the checklist on the fix diff. Security fixes love to introduce new holes.

---

## 1. Authentication & authorization

### Critical

- [ ] Every API route that reads or writes user data checks the session **server-side** — not just hidden UI buttons.
- [ ] Object-level authorization: user A cannot fetch user B's record by changing an ID in the URL (IDOR). Test it manually with two accounts.
- [ ] Passwords are hashed with bcrypt/argon2 (never MD5/SHA-1, never plaintext, never reversible encryption).
- [ ] Session tokens are httpOnly, Secure, SameSite cookies — not localStorage (XSS-readable).
- [ ] Admin routes check an admin role server-side on **every** request.

### High

- [ ] Password reset tokens are single-use, expire ≤ 1 hour, and are invalidated after use.
- [ ] Login and reset endpoints are rate-limited (per IP and per account).
- [ ] Email verification required before sensitive actions (payouts, email change).
- [ ] OAuth flows validate `state` and use exact redirect-URI allowlists (no open redirects).
- [ ] JWTs (if used) verify signature + expiry server-side; `alg: none` rejected; secrets are long and random.

### Medium

- [ ] Session expiry and "log out everywhere" exist.
- [ ] Failed-login messages don't reveal whether the email exists.
- [ ] 2FA available for admin accounts.

**AI-code red flags:** auth middleware present but not applied to new routes; `if (user)` checks that trust a client-sent user ID; commented-out permission checks "for debugging."

---

## 2. Payment webhooks (Stripe / Lemon Squeezy / Paddle)

### Critical

- [ ] Webhook signature verified with the provider's secret on **every** event (Stripe: `constructEvent` with the raw body — body-parsing middleware must not consume it first).
- [ ] Order/subscription state changes happen **only** from verified webhooks or server-side API calls — never from client-side "payment succeeded" callbacks or success-page visits.
- [ ] Prices and amounts come from server-side config, never from client-submitted values.
- [ ] Idempotency: processing the same event twice does not double-grant, double-charge, or double-email. Store processed event IDs.

### High

- [ ] Webhook handler returns 2xx fast and does heavy work async (providers retry on timeout — retries must be safe).
- [ ] Test-mode and live-mode keys/secrets are separate; the app refuses to boot with test keys in production config.
- [ ] Refund/cancellation events downgrade access; `payment_failed` starts dunning instead of silently keeping access forever.
- [ ] Webhook endpoint is not guessable-only — signature check is the gate, but rate-limit it anyway.

### Medium

- [ ] Failed webhook deliveries are logged and alerted (you will miss revenue events silently otherwise).
- [ ] A reconciliation job compares provider state vs. your DB weekly.

**AI-code red flags:** `stripe.webhooks.constructEvent` called with `JSON.stringify(req.body)`; granting premium in the `/success` page handler; `amount` read from the request body.

---

## 3. File uploads

### Critical

- [ ] Uploaded files are stored **outside** the web root / served from a separate domain or signed URLs — an uploaded file must never be executable or same-origin scriptable.
- [ ] File type validated by **content** (magic bytes / library sniffing), not just extension or client-sent MIME type.
- [ ] Size limits enforced server-side; oversized uploads rejected before storage.
- [ ] Filenames are regenerated server-side (UUID + safe extension). User-supplied names never touch the filesystem path (path traversal: `../../`).

### High

- [ ] Upload endpoints require auth and check the uploader owns the target record.
- [ ] Images are re-encoded/resized server-side (strips embedded payloads and EXIF).
- [ ] SVG uploads are sanitized or banned (SVG = script carrier).
- [ ] Downloads check authorization per file; private files use expiring signed URLs.

### Medium

- [ ] Malware scanning for user-shared files (or at minimum, content-type allowlists).
- [ ] Orphaned uploads cleaned up; per-user storage quotas enforced.
- [ ] Upload errors don't leak filesystem paths or stack traces.

**AI-code red flags:** `multer` with no `fileFilter` or limits; serving `uploads/` as static from the app origin; trusting `file.mimetype`.

---

## Cross-cutting (check every PR)

- [ ] No secrets in the diff: API keys, tokens, `.env` files, connection strings. Rotate immediately if one slips.
- [ ] All SQL via parameterized queries / ORM bindings — no string concatenation with user input.
- [ ] User input rendered as HTML is escaped (framework auto-escaping on; `dangerouslySetInnerHTML` justified and sanitized).
- [ ] CORS allowlist is explicit — no `*` with credentials.
- [ ] Dependencies: lockfile committed; `npm audit` / `pip-audit` clean of known criticals.
- [ ] Error responses don't leak stack traces, SQL, or internal paths in production.
- [ ] Rate limiting on expensive endpoints (AI calls, email sends, exports) — cost-exhaustion is a security bug when you pay per call.

## Severity guide

| Severity | Meaning | Ship? |
|---|---|---|
| Critical | Account takeover, payment bypass, RCE, mass data exposure | No |
| High | Single-user data exposure, auth weakening, abuse vector | Fix first |
| Medium | Hardening gaps, info leaks, missing limits | Fix or ticket with owner + date |

## Report format (per finding)

```
[SEVERITY] Short title
Location: path/to/file.ts:123
Issue: what an attacker can do, in one sentence.
Fix: concrete change (code-level if possible).
False-positive note: why this might be safe in context, if applicable.
```

*SecondAsk AI Security Pre-Audit: PR-diff review of exactly these three classes, $99 per deep pre-audit, $29/month per repo. Sample report and request form: see the repo README. A pre-audit complements — never replaces — professional security review.*
