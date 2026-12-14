# Dead Quote Revival Playbook

**SecondAsk** · Most customers didn't say no. Nobody asked twice.

How to run a batch revival of unsold estimates: take the quotes already sitting in your CRM, spreadsheet, or inbox, work them in priority order with an approval-first follow-up sequence, and turn silence into booked jobs. Written for home-service firms (HVAC, plumbing, roofing, electrical, remodeling), but the process fits any quote-based business.

## The core idea

Most unsold estimates didn't get a "no." They got silence — the homeowner got busy, compared two more bids, or meant to reply and forgot. A polite, structured second ask recovers a meaningful share of that pipeline. One revived mid-size job typically covers a year of follow-up effort.

## Step 1 — Gather the backlog (30 minutes)

Pull every open quote from the last 6 months:

- CRM / field-service software (ServiceTitan, Housecall Pro, Jobber, etc.): export open estimates.
- Spreadsheets and email: search sent mail for "quote," "estimate," "proposal."
- Paper quotes: type them in. If it's worth $500+, it's worth 2 minutes.

Build one CSV with these columns:

```
customer,job_type,amount,quote_date,contact
```

Exclude: jobs already won or lost-with-a-no, anyone who asked not to be contacted, and quotes under your minimum job size.

## Step 2 — Score and sort (5 minutes)

Run the scorer (included in this repo):

```bash
python3 estimate_scorer.py your_estimates.csv --csv revival_queue.csv
```

It ranks by amount and age into **Hot / Warm / Cold**:

- **Hot** — high value, still in the decision window. Work these first, personally.
- **Warm** — solid value or slightly older. Standard sequence.
- **Cold** — small or very old. One reactivation touch; don't over-invest.

Look at the total pipeline number before you start. That number is why this works: even a 5–10% revival rate on a six-figure backlog is real revenue.

## Step 3 — Batch in waves (don't blast)

- Work **20–30 estimates per wave**, Hot first.
- Personalize one line per message (the job, the date, something from the visit). Templates carry the structure; the personal line carries the trust.
- Send **Tuesday–Thursday mornings** local time for email; avoid Monday inbox floods and weekend sends.
- Keep a simple tracker: customer, tier, touch #, date sent, reply, outcome.

## Step 4 — Approve every send

The owner (or office manager) reviews each draft before it goes out. This is non-negotiable:

- Catches wrong amounts, wrong names, already-booked jobs.
- Keeps tone human — these are neighbors, not leads.
- Approval takes seconds per message once the templates are set.

Use the sequence in `followup-sequence-21day.md`: Day 0 confirm, Day 2 three options, Day 5 Good/Better/Best, Day 14 close-out, Day 30 reactivation. **Any reply stops the sequence.**

## Step 5 — Handle replies the same day

| Reply | Action |
|---|---|
| "Let's book" | Book it, confirm in writing, mark Won. |
| "Too expensive" | Send the Good/Better/Best ladder. Never discount the same scope. |
| "Not yet / later" | Ask for a month. One reminder on that date. Mark Parked. |
| "Went with someone else" | Thank them, ask one question: "Anything we could've done better?" Mark Lost, record the reason verbatim. |
| "No / stop" | Thank them once, mark Do-not-contact, never touch again. |

Record loss reasons word-for-word. After 20+ replies, the pattern (price? timing? responsiveness?) tells you what to fix upstream.

## Step 6 — Measure three numbers

Per wave, track:

1. **Touches sent** — effort.
2. **Replies** — the sequence is working if replies (including "not yet") beat ~15%.
3. **Booked revenue** — the only number that pays bills. Log the job value when booked, not when quoted.

Review weekly. If Hot quotes aren't replying, the issue is usually the Day 0 personalization or send timing — fix those before touching price.

## TCPA and messaging compliance (US)

- **Email first.** Email has fewer restrictions and carries the quote details better.
- **SMS consent:** text only customers who provided their number in connection with the quote. Identify your business in the first text, send 8am–9pm local, include "Reply STOP to opt out," and honor STOP immediately.
- **CAN-SPAM basics:** accurate subject lines, your physical address in the footer, working opt-out, honor opt-outs within 10 business days (do it same-day).
- **Never** buy lists, scrape numbers, or text people who never asked for a quote. This playbook is for *your own* unsold estimates.
- This is operational guidance, not legal advice. For high-volume texting, talk to a TCPA attorney or use a compliant platform.

## Common failure modes

- **Blasting the whole backlog at once.** Replies overwhelm the office and quality drops. Waves of 20–30.
- **Discounting on the first "too expensive."** You train customers to wait. Change scope, not price.
- **"Just checking in" touches.** Every touch must offer an easy answer (book / smaller / later / close).
- **No stop rule.** Continuing after a reply — especially a no — burns reputation in a referral-driven trade.
- **Skipping the tracker.** Without reply and loss-reason data, you're guessing next quarter.

## A realistic first month

- Week 1: export backlog, score, Wave 1 (Hot, ~25 quotes).
- Week 2: Wave 2 (Warm), handle replies, book the wins.
- Week 3: Day 14 close-outs land; expect the reply spike here.
- Week 4: Day 30 reactivation for the oldest quotes; review the three numbers; decide whether to make revival a monthly habit (it should be — new quotes go quiet every week).

*SecondAsk helps home-service firms run this process with approval-first follow-ups. Free calculator and pilot: see the repo README.*
