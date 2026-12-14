# 21-Day Five-Touch Follow-Up Sequence

**SecondAsk** · Most customers didn't say no. Nobody asked twice.

A complete follow-up sequence for unsold home-service estimates: five touches over 21 days (Day 0 / 2 / 5 / 14 / 30), each with an email and an SMS version. Every message is written to be **approved by the owner before it sends**. The moment the customer replies — yes, no, or "not yet" — the sequence stops.

## Rules of the sequence

1. **Approve before sending.** No message goes out without a human OK. The drafts are ready; the decision is yours.
2. **Reply = stop.** Any reply ends the sequence immediately. A "not yet" gets one polite close-out (Day 14 script) and a calendar note, not more touches.
3. **Give an easy out.** Every touch includes a one-word exit ("reply no"). People answer faster when "no" is free.
4. **One idea per touch.** Don't re-pitch the whole job. Each touch does exactly one job: confirm, clarify, re-offer, deadline, close out.
5. **Honor opt-outs instantly.** "STOP", "no", or "unsubscribe" = remove from all future sequences, permanently.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{first_name}}` | Customer first name |
| `{{company}}` | Your company name |
| `{{job}}` | Job description (e.g. "furnace replacement") |
| `{{amount}}` | Quoted amount |
| `{{date}}` | Date the quote was sent |
| `{{sender}}` | Name of the person sending |

---

## Day 0 — Confirm it landed

**Goal:** make sure the quote reached the right person and matches what they expected.

**Email**

> Subject: Your {{job}} quote from {{company}} — did it land?
>
> Hi {{first_name}},
>
> Thanks for having us out. I sent your {{job}} quote ({{amount}}) on {{date}} — just checking it landed and matches what you expected.
>
> If anything on it looks off, tell me and I'll fix it. If the timing isn't right, that's fine too — just reply "later" and I'll check back when you say.
>
> — {{sender}}, {{company}}

**SMS**

> Hi {{first_name}}, {{sender}} from {{company}}. Your {{job}} quote ({{amount}}) went out {{date}} — did it come through OK? Reply here with any questions, or "later" if timing's off.

## Day 2 — Three easy answers

**Goal:** replace an open-ended "thinking about it" with a five-second reply.

**Email**

> Subject: Three quick options on your {{job}} quote
>
> Hi {{first_name}},
>
> No pressure either way — it just helps me plan the schedule. Which of these fits?
>
> 1. **Book it** — I'll hold the next open slot for you.
> 2. **Smaller scope** — I can re-quote a reduced version.
> 3. **Not now** — I'll close this out and check back next season.
>
> A one-word reply works. Thanks!
>
> — {{sender}}, {{company}}

**SMS**

> Hi {{first_name}}, quick one on the {{job}} quote: reply 1 to book, 2 for a smaller-scope re-quote, or 3 for not now. — {{sender}}, {{company}}

## Day 5 — Good / Better / Best re-offer

**Goal:** if price was the blocker, give a ladder instead of a discount. Never cut the same scope's price; change the scope.

**Email**

> Subject: A few ways to do the {{job}} — pick what fits
>
> Hi {{first_name}},
>
> Most people who pause on a quote are really choosing between scope and budget, so here are three honest ways to do it:
>
> - **Good — essential fix:** {{good_scope}} · {{good_price}}
> - **Better — the original quote:** {{job}} as quoted · {{amount}}
> - **Best — do it once:** {{best_scope}} · {{best_price}} (includes {{best_extra}})
>
> All three are real prices, no games. Want me to hold a date for one of them?
>
> — {{sender}}, {{company}}

**SMS**

> Hi {{first_name}}, I put together 3 options for the {{job}} (essential / original / full) so you can pick by budget. Want me to text the breakdown? — {{sender}}

## Day 14 — The close-out (highest reply rate)

**Goal:** a respectful deadline. "Should I close this out?" outperforms every "just checking in."

**Email**

> Subject: Should I close out your {{job}} quote?
>
> Hi {{first_name}},
>
> I don't want to keep nudging you. If the {{job}} isn't a priority right now, I'll close the quote out on Friday and we can revisit whenever you're ready — the price holds until {{expiry}} either way.
>
> Just reply "close" and I'll take it off my list, or "hold" and I'll keep a slot warm.
>
> Thanks for considering us,
> {{sender}}, {{company}}

**SMS**

> Hi {{first_name}}, last note from me on the {{job}} quote — should I close it out Friday, or hold a slot? Reply CLOSE or HOLD. — {{sender}}

## Day 30 — Reactivation (for quotes 30+ days old)

**Goal:** reopen old quotes without pretending they're new. Acknowledge the gap; offer a fresh look, not a guilt trip.

**Email**

> Subject: Still thinking about the {{job}}? A fresh look, on us
>
> Hi {{first_name}},
>
> A month ago we quoted your {{job}} at {{amount}}. Jobs like this often get pushed for good reasons, so no apology needed.
>
> If it's back on your list, I'll re-check the quote for free — prices and availability may have moved in your favor. If not, reply "no" and I won't follow up again.
>
> — {{sender}}, {{company}}

**SMS**

> Hi {{first_name}}, {{sender}} from {{company}} — we quoted your {{job}} last month. Want a free re-check of price and availability? Reply YES, or NO and I'll close it out.

---

## Opt-out and compliance language

**Email footer (every touch):**

> You're receiving this because you requested a quote from {{company}}. Reply "no" and we won't follow up. {{company}} · {{address}} · {{phone}}

**SMS footer (first touch and Day 30):**

> Reply STOP to opt out.

**TCPA notes for SMS:** only text customers who gave their number for this quote (prior express consent for the transaction), send between 8am–9pm local time, identify your business in the first message, and process STOP immediately. When in doubt, email first. This template is operational guidance, not legal advice.

## What good looks like

- **Reply rate** is the metric, not send volume. The Day 14 close-out typically draws the most replies — many are "not yet," which is still a win: a clean pipeline.
- Track three numbers per batch: touches sent, replies, booked jobs. One booked mid-size job pays for the whole sequence many times over.
- If a customer replies "later," set one reminder for the date they named. No date named = 90 days, then a single Day 30-style reactivation. Never restart the full sequence uninvited.

*Part of the SecondAsk revival toolkit. See `revival-playbook.md` for the batch process and `estimate_scorer.py` for building the queue.*
