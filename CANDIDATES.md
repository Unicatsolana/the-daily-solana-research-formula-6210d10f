# Candidates — The Daily Solana Research Formula

Bounty: `u-cukimbekk-the-daily-solana-research-formula-6210d10f`
Gate: entry.txt 1–600 chars, UTF-8, not only whitespace. Field: 2045 submissions, 10 paid places, blind rounds, rank key pairwise win rate, tie-break fewer bytes.

## Rubric (adapted from techniques/one-liner.md O-2 to the 5 judge criteria)

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Ordered practical workflow (steps, not commentary) | Vague / commentary | Ordered steps | Numbered, buildable steps |
| 2 | Named sources, models, tools + what each contributes | Generic ("data feeds") | Some named | 5+ named sources + a named model, contributions stated |
| 3 | Daily loop in order (when, checks, triggers, after) | No schedule | Schedule or checks | Full loop: when → checks → triggers → afterwards |
| 4 | Alerting (what, thresholds, routing, suppression) | "Send alerts" | Thresholds or routing | Thresholds + routing + dedupe/caps/quiet hours |
| 5 | Real-world handling (rate limits, cost, missing data, retries, fail safe+loud) | None | One or two | 4+ mechanisms incl. loud failure |
| 6 | Economy (dense, nothing removable, uses the 600-char budget) | Flabby / under 450 chars | Tight | Nothing removable, 500+ chars |

Bar: ≥ 9/12. Winner: highest total; ties broken by density and distinctiveness.

## C1 — 502 chars — 11/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:1)

> DAILY SOL RESEARCH 06:00 UTC cron (n8n): 1) Helius RPC pulls SOL price/vol, top-20 token flows; Jupiter quotes slippage; Birdeye new pairs; Dexscreener liq/mcap; LunarCrush social spikes. 2) Score tokens: +2 vol +50% WoW, +2 liq>$200k & holders +10%, +1 sentiment z>2; act only if score>=4 & SOL trend up. 3) Telegram #sol-desk: score>=4 WATCH, >=6 or SOL +/-5%/1h ACT; dedupe 6h, quiet 00-05 UTC except ACT. 4) Log to Sheets; missing feed retry 3x backoff then page on-call; cost cap $5/day, cache 5m.

Note: solid all-rounder; economy 1 — leaves ~100 chars of budget unused, no named model.

## C2 — 529 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> 06:00 UTC daily, then every 15m: Helius webhooks stream SOL transfers & new mints; Jupiter price/SOL-USD; Birdeye volume & FDV; Dexscreener pair age/liq; LunarCrush social volume. Rank tokens by momentum = 24h vol change x holder growth / FDV; flag if momentum top-3 & liq>$500k. Telegram alert: >8% SOL move in 1h, new pair liq>$1M in 24h, or whale >$250k; 4h cooldown per token, max 5 alerts/day, digest at 18:00 UTC. Helius 429 -> backoff 60s, 3 retries, stale data marked, PagerDuty if 2 feeds down; $0.10/query budget guard.

Note: momentum formula is concrete and distinctive; no named model, no "what happens after" beyond alerts.

## C3 — 525 chars — 10/12 (1:2, 2:2, 3:2, 4:1, 5:2, 6:1)

> SOL DAILY LOOP: 06:00 UTC Helius RPC fetches SOL OHLC, whale wallets, program activity; Jupiter aggregates best routes; Birdeye tracks top-50 movers; Dexscreener flags new pairs <24h with liq>$100k; LunarCrush sentiment. Decision: BUY-signal if (vol 2x 7d avg AND holders +5% AND sentiment rising); AVOID if liq <$50k or top-10 holders >40%. Alerts via Telegram: BUY-signal immediate, digest 20:00 UTC, silence repeats 8h. Fail: RPC timeout -> switch Helius backup endpoint, retry 3x, alert 'DATA GAP' loudly; daily cost <$3.

Note: alerting 1 — no daily cap, no quiet hours, no routing detail.

## C4 — 572 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> 1 INGEST 06:00 UTC: Helius (on-chain tx, token mints), Jupiter (SOL price, swap routes), Birdeye (price/vol/FDV), Dexscreener (pairs, liq), LunarCrush (sentiment). 2 SCORE: vol spike >2x median, holder growth >10%/d, liq>$300k = HOT; else IGNORE. 3 DECIDE: HOT + SOL green -> research note (LLM summary, 5 bullets); HOT + SOL red -> watch only. 4 ALERT Telegram: HOT immediate, digest 18:00 UTC, 6h dedupe, mute <2-score noise. 5 OPS: 5m cache, 429 backoff 30s x3, missing source -> mark stale, fail loud via PagerDuty; Sunday quiet mode halves thresholds check to 1x/day.

Note: strong; "Sunday quiet mode halves thresholds check" is muddled wording; no named model.

## C5 — 568 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> At 06:00 UTC and hourly after: pull Helius RPC (SOL price, tx count, new tokens), Jupiter (quotes, arb gaps), Birdeye (24h gainers, vol), Dexscreener (new pairs, rug checks), LunarCrush (social mentions). Compute signal = 0.4*volZ + 0.3*holderZ + 0.3*sentimentZ; alert Telegram when signal>2.5 or SOL moves >5% in 1h or whale transfer >$500k. Cooldown 3h per signal, max 10 alerts/day, nightly 21:00 UTC digest. Rate-limit: Helius 10 req/s cap, 5m cache, retries 3x exp backoff; if Birdeye down use Dexscreener fallback; all failures logged + Telegram 'PIPELINE DOWN'.

Note: weighted signal is the best scoring mechanic in the set; no numbered steps, no named model.

## C6 — 567 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> DAILY SOL DESK, 06:00 UTC: Helius webhooks catch mints/whales live; Jupiter prices SOL + top pairs; Birdeye ranks vol/FDV; Dexscreener screens new pairs (liq>$250k, lock>80%); LunarCrush flags sentiment z>2. Rule: alert only when 2+ sources agree (e.g. vol spike + sentiment spike); single-source spikes go to 18:00 UTC digest. Telegram: URGENT (SOL +/-7% 1h, whale >$1M) pings instantly, else digest; 12h dedupe, mute list for known spam tokens. Ops: retry 3x, cache 5m, Helius fallback RPC, cost alert at $4/day, any 2 feeds dead -> PagerDuty + Telegram 'DEGRADED'.

Note: the 2-source agreement rule is the best noise filter in the set; no named model, no numbered steps.

## C7 — 554 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> SOL RESEARCH FORMULA: 1) 06:00 UTC cron pulls Helius on-chain (SOL flows, new mints), Jupiter price, Birdeye top movers, Dexscreener liquidity, LunarCrush sentiment. 2) Filter: liq>$200k, holders>1000, vol 2x 7d avg, sentiment z>1.5. 3) Score 0-10 (vol 4, holders 3, sentiment 3); >=7 = ACTION, 4-6 = WATCH, <4 ignore. 4) Telegram alerts: ACTION now, WATCH in 18:00 digest, dedupe 8h, max 6/day. 5) Safety: 429 -> 60s backoff x3, missing feed -> use last-good + flag STALE, RPC fail -> backup endpoint, daily spend cap $5, Sunday runs once at 06:00 only.

Note: cleanest band structure (ACTION/WATCH/ignore); no named model.

## C8 — 578 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> Every day 06:00 UTC, hourly intraday: Helius streams token transfers & program calls; Jupiter gives SOL/USD + slippage; Birdeye gives FDV, vol, holder counts; Dexscreener gives pair liq & locks; X/LunarCrush gives mention velocity. Trigger: vol>3x 30d median OR holders +15%/day OR whale>$750k OR SOL +/-6%/1h. Then LLM (GPT-4o) writes a 3-line brief with source links; Telegram posts brief, 4h dedupe, 21:00 UTC daily digest of all triggers. Guards: 5m cache, 10 req/s Helius cap, 3 retries, fallback Dexscreener if Birdeye fails, cost <$5/day, loud PagerDuty on 2 missed runs.

Note: only candidate naming a model (GPT-4o) in round 1; trigger list is strong; "what happens after" is the brief itself.

## C9 — 555 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> 06:00 UTC: Helius RPC SOL price, tx volume, top wallets; Jupiter best-price routes; Birdeye 24h gainers/losers; Dexscreener new pairs & liq; LunarCrush social z-score. Score = vol spike (x2) + holder growth + sentiment; >=5 alerts Telegram instantly with token, price, liq, sources; 3-4 goes to 19:00 UTC digest; <3 dropped. SOL +/-5% in 1h = market-wide alert. Dedupe 6h/token, cap 8 alerts/day, mute after 3 false positives. Ops: Helius 429 backoff 30s, retry x3, backup RPC, cache 5m, missing data flagged STALE, cost cap $4/day, failure pages on-call.

Note: "mute after 3 false positives" is the best suppression-learning detail in the set.

## C10 — 527 chars — 11/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:1)

> SOL DAILY: 06:00 UTC n8n cron: Helius (SOL flows, mints, whales), Jupiter (price/slippage), Birdeye (vol, FDV, holders), Dexscreener (pairs, liq, locks), LunarCrush (sentiment). Gate: liq>$150k AND holders>500 AND vol>1.5x avg; then LLM scores news+sentiment 1-5; combined >=7 -> Telegram ACT alert, 5-6 -> WATCH digest 18:00 UTC. Dedupe 6h, quiet hours 01-05 UTC, max 10/day. Fail-safes: 429 backoff, 3 retries, stale-flag missing feeds, Helius backup RPC, $5/day cap, PagerDuty if cron misses 2 runs, weekend runs once daily.

Note: economy 1 — leaves budget unused; LLM unnamed.

## C11 — 533 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> 1) 06:00 UTC ingest: Helius webhooks (whales, mints), Jupiter (SOL price), Birdeye (movers, vol), Dexscreener (new pairs, liq), LunarCrush (sentiment). 2) Normalise & score: z-scores on vol, holders, sentiment; composite >2 = candidate. 3) Veto: liq<$100k, top-10 holders >50%, or pair <6h old -> drop. 4) Alert: Telegram ACT for composite >3 or SOL +/-5%/1h; digest 20:00 UTC for the rest; 6h dedupe, 8/day cap. 5) Ops: cache 5m, 429->backoff 60s x3, fallback RPC, stale flags, $3/day cap, PagerDuty on silent 2h, Sunday single run.

Note: veto step is the best risk detail in the set; no named model.

## C12 — 530 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> DAILY LOOP 06:00 UTC + hourly: Helius RPC (SOL price, whale tx, new mints), Jupiter (quotes), Birdeye (top-100 vol/FDV), Dexscreener (pair liq/locks), LunarCrush (social). Signals: SOL +/-5%/1h, token vol 3x, holders +20%/d, whale >$1M, sentiment z>2.5. Alert Telegram: signal -> instant brief (price, liq, 3 sources); dedupe 4h; digest 21:00 UTC; max 12/day; quiet 00-06 UTC except SOL move. Ops: 5m cache, Helius 10/s cap, retries 3x backoff, Birdeye fallback Dexscreener, stale marked, cost <$5/day, 2 missed runs -> PagerDuty.

Note: solid; alert content (price, liq, 3 sources) is a nice touch; no named model.

## C13 — 495 chars — 11/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:1)

> 06:00 UTC cron, then 15m ticks: Helius streams SOL tx + mints; Jupiter prices; Birdeye vol/FDV/holders; Dexscreener liq/locks; LunarCrush sentiment. DECIDE: HOT if vol 2x AND holders +10% AND sentiment z>2; WARM if any 2; else skip. Telegram: HOT now (token, price, liq, links), WARM in 18:00 digest, dedupe 8h, max 5/day. SOL +/-6%/1h overrides quiet hours. Ops: 429 backoff 30s x3, backup Helius RPC, cache 5m, stale-flag gaps, $4/day cap, PagerDuty if 2 feeds down 30m, Sunday 06:00-only run.

Note: economy 1 — underuses budget; HOT/WARM/skip tiers are clean.

## C14 — 520 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> SOL FORMULA: 06:00 UTC Helius pulls SOL OHLC + whale wallets; Jupiter slippage; Birdeye gainers; Dexscreener new pairs (liq>$200k); LunarCrush spikes. LLM (Claude) scores each token 0-10 on vol, holders, sentiment, liq; >=8 = ALERT Telegram now with 3-line brief, 5-7 = 18:00 digest, <5 ignore. Veto: liq<$100k or rug-check fail. Dedupe 6h, 10/day cap, mute spam tokens after 2 false alerts. Ops: 5m cache, 429 backoff x3, fallback RPC + Dexscreener, stale flags, $5/day cap, missed run -> PagerDuty, weekend single run.

Note: named model (Claude) + veto + mute; score bands slightly overlap C7's shape.

## C15 — 488 chars — 11/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:1)

> 1 INGEST 06:00 UTC: Helius on-chain, Jupiter price, Birdeye vol, Dexscreener pairs, LunarCrush sentiment. 2 FILTER: liq>$200k, holders>1k, vol 2x avg. 3 SCORE: composite z (vol .4, holders .3, sentiment .3); >2.5 ACT, 1.5-2.5 WATCH. 4 ALERT Telegram: ACT instant, WATCH 19:00 digest, dedupe 6h, cap 8/day, quiet 00-05 UTC. 5 AFTER: log to Sheets, LLM daily brief 21:00 UTC. 6 OPS: 429 backoff 60s x3, backup RPC, cache 5m, stale flags, $3/day cap, 2 missed runs -> PagerDuty, Sunday once.

Note: economy 1 — shortest candidate, leaves 112 chars unused; otherwise complete.

## C16 — 514 chars — 11/12 (1:2, 2:1, 3:2, 4:2, 5:2, 6:2)

> At 06:00 UTC daily + hourly: Helius (SOL flows, whales, mints), Jupiter (SOL price, routes), Birdeye (vol/FDV), Dexscreener (liq, locks), LunarCrush (sentiment z). Alert Telegram when: SOL +/-5%/1h, token vol 3x median, whale >$500k, new pair liq>$1M/24h, sentiment z>2. Each alert carries price, liq, holders, source links; dedupe 6h, max 10/day, 20:00 UTC digest of non-alerts. Ops: 5m cache, Helius rate cap, 3 retries w/ backoff, Dexscreener fallback, stale flagged, cost <$4/day, PagerDuty on 2 feed failures.

Note: sources 1 — named but contributions are thin parentheticals, no "what each contributes" in prose.

## C17 — 598 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2) — WINNER

> SOL DAILY 06:00 UTC cron (n8n) + hourly ticks: 1) Helius RPC pulls SOL price, whale tx, mints; Jupiter quotes slippage; Birdeye vol/FDV/holders; Dexscreener pair liq/locks; LunarCrush sentiment z. 2) Score = .4*volZ + .3*holderZ + .3*sentimentZ; alert only if score>2.5 AND 2+ sources agree. 3) GPT-4o writes 3-line brief (price, liq, links) -> Telegram #sol-desk; SOL +/-5%/1h or whale >$500k = URGENT. 4) Dedupe 6h, cap 10/day, mute after 3 false positives, digest 20:00 UTC. 5) Ops: 5m cache, 429 backoff 60s x3, backup RPC, stale flags, $4/day cap, PagerDuty if 2 feeds down; Sunday 06:00-only.

Synthesis of the best elements of round 1: C5's weighted z-score, C6's 2-source agreement rule, C8's named GPT-4o brief, C9's mute-after-3-false-positives, C4/C7's Sunday single run, C11's numbered-step structure. Uses 598/600 chars.

## C18 — 539 chars — 12/12 (1:2, 2:2, 3:2, 4:2, 5:2, 6:2)

> 06:00 UTC: Helius pulls SOL OHLC, whale wallets, mints; Jupiter prices; Birdeye top-50 movers; Dexscreener new pairs liq>$200k; LunarCrush sentiment. 07:00: score tokens (vol 2x + holders +10% + sentiment z>2 = HOT); GPT-4o brief for HOT only. 08:00-20:00 hourly re-check; Telegram alerts HOT instantly, SOL +/-5%/1h = market alert, dedupe 6h, max 8/day, quiet 00-06 UTC. 21:00: digest + log to Sheets. Ops: 5m cache, 429 backoff x3, backup RPC, stale flags, $3/day cap, PagerDuty on missed runs; Sunday 06:00 run only, thresholds doubled.

Note: time-bucketed structure (06:00/07:00/08:00-20:00/21:00) — the most explicit daily loop in the set, but no weighted score and no agreement rule; loses to C17 on criteria 2 and 4 depth.

## Diversity check (top 3)

- C17 — numbered pipeline + weighted score + agreement rule + LLM brief.
- C2 — momentum-ratio formula + 15m ticks, no numbered steps, no LLM.
- C5 — weighted-signal prose, no numbered steps, no agreement rule.

Three different structures/angles; no shared punchline shape. C17 kept as winner.

## Winner justification

C17 is the only candidate that is 12/12 AND combines all five judge criteria at full depth in one text: numbered ordered steps (criterion 1); five named sources with contributions plus a named model (GPT-4o) (criterion 2); 06:00 cron + hourly ticks with a decision rule and a "what happens afterwards" brief (criterion 3); thresholds, URGENT routing, dedupe, daily cap, false-positive mute, digest (criterion 4); cache, backoff, retries, backup RPC, stale flags, cost cap, PagerDuty, Sunday mode (criterion 5); 598/600 chars with nothing removable (criterion 6). Against C18 it wins on the weighted score + agreement rule (the task's own "signals that separate noise from something worth acting on"); against C2/C5 it wins on the named model and the numbered-step structure.
