# Month-End Close Checklist: Missing-Document Tracker

**SecondAsk** · Most customers didn't say no. Nobody asked twice.

A reusable template for bookkeeping firms running month-end close across many clients. The rule that makes it work: **clients only ever see what's still missing, and reminders only mention outstanding items.** No portal logins, no "please upload everything again," no chasing documents you already have.

## How to use this template

1. Copy the client table below once per month (or keep one sheet per client).
2. Set each client's document deadline (e.g. statements by the 3rd, close by the 10th).
3. Send each client a single no-login upload link listing only their missing items.
4. As documents arrive, check them off. Reminders go out on the cadence below — **only for unchecked items**.
5. When a client's row is fully checked, they move to the close queue. Done.

## Standard document list (edit per client)

| # | Document | Source | Typical due |
|---|---|---|---|
| 1 | Bank statements (all accounts) | Bank feed / PDF | 3rd |
| 2 | Credit card statements | Card portal | 3rd |
| 3 | Loan / line-of-credit statements | Lender | 5th |
| 4 | Payroll reports (registers + tax filings) | Payroll provider | 5th |
| 5 | Sales receipts / POS exports | POS / e-commerce | 5th |
| 6 | Expense receipts (photos OK) | Client phone | 7th |
| 7 | Vendor invoices not in AP system | Client inbox | 7th |
| 8 | Owner-draw / personal-card business expenses | Client note | 7th |
| 9 | New contracts, leases, or loan docs | Client | As incurred |
| 10 | Prior-month open items (unreconciled, uncategorized) | Bookkeeper | 1st |

## Per-client tracker (copy per client)

**Client:** {{client_name}} · **Close target:** {{close_date}} · **Upload link sent:** {{date}}

| Document | Status | Received | Notes |
|---|---|---|---|
| Bank statements | ☐ Missing | | |
| Credit card statements | ☐ Missing | | |
| Loan statements | ☐ Missing | | |
| Payroll reports | ☐ Missing | | |
| Sales / POS exports | ☐ Missing | | |
| Expense receipts | ☐ Missing | | |
| Vendor invoices | ☐ Missing | | |
| Owner / personal-card expenses | ☐ Missing | | |
| Open items from prior month | ☐ Missing | | |

Status values: `Missing` → `Received` → `Verified` (legible, correct period, complete). A blurry photo is not Received — send it back with a specific note ("page 2 of the March statement is cut off") rather than a generic re-request.

## Reminder cadence (missing items only)

| When | Channel | Message skeleton |
|---|---|---|
| Day 1 (month start) | Email | "Your {{month}} checklist is ready — {{n}} items. Upload link: {{link}}. Due {{deadline}} so we can close by {{close_date}}." |
| Day 3 | Email | "Thanks for the {{received_items}} — received. Still missing: {{missing_list}}. Same link: {{link}}." |
| Day 7 | Email + text | "Quick nudge: {{missing_list}} are the last pieces for your {{month}} close. Phone photos are fine." |
| Day before deadline | Text | "Tomorrow's the deadline to close {{month}} on time. Missing: {{missing_list}}. Link: {{link}}." |
| Deadline +1 | Email | "We're missing {{missing_list}}, so {{month}} will close late. Send them today and we'll prioritize your file." |

Rules:

- **Never re-list received items as missing.** Nothing kills client goodwill faster.
- **Thank before you nudge.** Acknowledge what arrived; then name what's left.
- **One link, always the same.** Clients lose new links; they bookmark one.
- **Photo uploads are first-class.** For receipts, a clear phone photo beats a scanner the client doesn't own.
- **Escalate the consequence, not the tone.** Late close = late reports, late tax estimates. Say so plainly, once.

## Close queue (firm-side view)

| Client | Missing items | Days waiting | Close status |
|---|---|---|---|
| {{client_a}} | 0 | — | Ready to close |
| {{client_b}} | 2 (card stmt, receipts) | 4 | Waiting on client |
| {{client_c}} | 5 | 9 | At risk — escalate |

Sort the queue by missing-item count ascending: close the ready clients first, chase the stragglers with the Day 7/deadline messages. Review the queue every morning during close week — 10 minutes beats a month of inbox archaeology.

## Quality checks before marking Verified

- Correct period (statement month matches close month).
- Complete (all pages; balances tie to prior month's ending balance).
- Legible (amounts and dates readable; re-request specific pages, not the whole document).
- Right entity (clients with multiple businesses upload to the wrong file constantly — check the account name).

## Metrics worth tracking

- **% clients complete by deadline** — your headline number. Under 70% = reminder cadence or client education problem.
- **Average days-to-complete** per client — spot chronic late clients; consider a late-document fee or a close-date reset.
- **Touches per close** — how many reminders a client needed. If it's >4, the checklist or link isn't working for them; call, don't email a fifth time.

*SecondAsk's Document Hub automates this: no-login client links, automatic check-offs, missing-only reminders, and a live close queue. See the repo README for the free month-end self-check.*
