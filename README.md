# SecondAsk

**Most customers didn't say no. Nobody asked twice.**

SecondAsk builds follow-up tools for small service businesses that are already good at the work — and losing money in the silence after the quote, the missing document, the unanswered question.

Brand: deep navy `#16224A` · orange `#FF8A3D` · building in public.

## What we're building

### 1. Estimate Reviver — revive unsold estimates
Home-service firms sit on stacks of quotes that never got a yes or a no. Estimate Reviver imports the backlog, scores it Hot/Warm/Cold, and drafts a five-touch follow-up sequence the owner approves before anything sends. One revived job pays for a year.

- Live demo & free calculator: https://muse.ai/s/estimate-reviver-mvp-xjs74p6vxwaxuxd/MFeIKfthxwk-eftti2Q41q6Xxog5hGU9noq9EFTiElA
- In this repo: `estimate_scorer.py` · `followup-sequence-21day.md` · `revival-playbook.md`
- Pilot: $149 one-time revival pack (200 backlog quotes) · $79/month

### 2. Bookkeeper Document Hub — close the month without chasing
Clients get a no-login link showing only what's still missing; photo uploads check themselves off; reminders mention only outstanding items; the firm sees a close queue instead of a messy inbox.

- Live demo & free self-check: https://muse.ai/s/bookkeeper-document-hub-xes74p78vxpxw6/SY3nVEbrWceem99pF-KaSEDTT0KuRAaLSoUQH2ArFSY
- In this repo: `bookkeeper-close-checklist.md`
- Pricing: $39/month (20 clients) · $79/month (60 clients)

### 3. GEO Visibility Scan — be the answer AI gives
When customers ask ChatGPT or Perplexity "best plumber near me," is your brand in the answer? We scan 20 buyer-intent prompts across four AI engines, compare you with competitors, and give five concrete fixes.

- Live demo: https://muse.ai/s/geo-visibility-scan-zd74p7ysgrb/YRWDjTzrAKRFsDUSNEK4P22kmdUaaVOp-h2nGylmenM
- In this repo: `geo-sample-report.md`
- Pricing: free sample scan · $149 deep audit · $29/month monitoring

### 4. AI Security Pre-Audit — ship AI-built code without the obvious holes
A PR-diff review of the three failure classes that hurt indie launches: authentication, payment webhooks, and file uploads. A pre-audit, honestly labeled — it complements, never replaces, professional security review.

- Live demo & sample report: https://muse.ai/s/ai-security-pre-audit-xda74padxafxpxx/X1Xh_QEgjfX009CeL8ZJW26boIzUGPSZih_xXEWf5eE
- In this repo: `security-preaudit-checklist.md`
- Pricing: $99 per deep pre-audit · $29/month per repo

## Try the scorer (2 minutes)

```bash
python3 estimate_scorer.py sample_estimates.csv
python3 estimate_scorer.py sample_estimates.csv --csv revival_queue.csv
```

Input format: `customer,job_type,amount,quote_date,contact`. The scorer ranks your backlog into a Hot/Warm/Cold revival queue and totals the pipeline value. No dependencies, Python 3.8+.

## Asset index

| File | What it is |
|---|---|
| `estimate_scorer.py` | Runnable scorer: CSV in, prioritized revival queue out |
| `sample_estimates.csv` | 10 fictional sample estimates for testing |
| `followup-sequence-21day.md` | Five-touch sequence (Day 0/2/5/14/30), email + SMS, Good/Better/Best, opt-out language |
| `revival-playbook.md` | Batch revival process: gather, score, wave, approve, measure; TCPA notes |
| `bookkeeper-close-checklist.md` | Multi-client month-end missing-document tracker + reminder cadence |
| `geo-sample-report.md` | GEO scan sample report (labeled example data) + 20-prompt list |
| `security-preaudit-checklist.md` | Pre-launch checklist: auth, webhooks, file uploads |

## Building in public

SecondAsk is an OPC (one-person company) experiment run in the open: every product starts as a narrow, chargeable pilot, gets validated with real owners, and only then becomes software. Templates in this repo are the actual working documents behind the pilots — use them, adapt them, tell us what broke.

Questions or pilot requests: secondask@proton.me

## License

MIT — use, copy, and adapt freely. Attribution appreciated, not required. Templates are operational guidance, not legal advice; the security checklist is a pre-audit aid, not a professional audit.
