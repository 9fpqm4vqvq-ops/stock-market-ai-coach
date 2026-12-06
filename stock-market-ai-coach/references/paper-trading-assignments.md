# Video-Derived Paper-Trading Assignments

## 1. Preconditions

Do not issue a paper-trading assignment directly from a video until its exact identity has been checked, the content is accessible, strategy rules are extracted, risk claims are audited, and the strategy has at least reached `ready_for_definition_review`. A vague or incomplete setup should become a chart-observation assignment, not a simulated trade.

The default learner is a beginner. Paper trading is required; never ask the learner to switch to live trading as a course completion step.

## 2. Default simulation guardrails

Use the main skill's practice defaults unless a course exercise has a stricter limit:

- 0.25% maximum planned simulated account risk per trade.
- 1.0% simulated daily loss limit or 4R, whichever is reached first.
- Maximum 3 new simulated trades per session.
- Stop after 2 consecutive losses or an emotional/process breach.
- No leverage, margin borrowing, martingale, averaging down, or overnight holding.
- Record skipped setups as well as entered practice trades.

These are educational simulator constraints, not assurances against losses or real-money trading advice.

## 3. Standard assignment template

### Assignment identity

- Video ID and title:
- Transcript/lesson status:
- Strategy name and version:
- Market/exchange/timezone:
- Instrument type and eligible universe:
- Data source / delay / date range:
- Simulator / replay platform:
- Assignment date and learner level:

### Objective

State exactly one skill to practise, e.g. identify a VWAP rejection after a lower high, or recognize when the spread makes a chart setup unsuitable.

### Pre-session requirements

1. Confirm exchange calendar, trading session and timezone.
2. Confirm data is historical/replay or delayed and record its timestamp.
3. Identify the instrument and market.
4. Write the strategy trigger, invalidation and exit rules before revealing subsequent candles.
5. Set simulated limits and maximum number of attempts.
6. For short-side assignments, verify that the chosen simulator supports the instrument and short direction. If borrow/locate conditions are not modelled, mark the assignment `chart-only, not executable simulation`.

### During assignment

- Use no more than one approved strategy.
- No chasing; no rule changes after entry.
- Record entry/exit decisions, order types, costs and simulated fills.
- Allow `NO TRADE` as a correct outcome when conditions are not met.
- Stop if daily loss, trade count, or process limit is reached.

### Required journal record

Use all fields in the main skill's paper journal schema and add:

- Video ID / lesson title / exact timestamp relevant to the concept.
- Which rule was taught by the source and which was independently added by the learner.
- Whether the assignment tests the strategy, chart reading, order mechanics, or risk reasoning.
- Any feature the simulator does not model (borrow cost, queue priority, market impact, partial fills, halts).

## 4. Initial video-linked assignments

### A. Beginner day-trading overview — Market map exercise

**Task:** Choose 5 liquid, listed instruments in one defined market and identify ticker/exchange/currency, session timezone, bid/ask spread, average volume measure, and one source of current market data. Do not enter a simulated trade.

**Pass criteria:** correctly identifies the instrument and differentiates market order, limit order, spread, liquidity and data delay.

### B. Candlestick lesson — Pattern without prediction

**Task:** Collect 10 historical chart examples containing a candle shape named in the video. For each, label OHLC, body/wicks, surrounding market structure, volume and subsequent invalidation. Include examples where the pattern fails.

**Pass criteria:** does not treat the pattern as a standalone forecast; identifies context and uncertainty.

### C. Short mechanics demonstration — Transaction ledger

**Task:** Use a purely hypothetical 100-share short example with invented classroom prices, not a live stock signal. Calculate sale proceeds, cover cost, gross P&L, and list borrow fees, commissions and other costs that would change net P&L. Include a scenario where price rises.

**Pass criteria:** understands that the short must be bought back and that rising price increases the loss; understands borrow and broker permission are separate from chart analysis.

### D. Beginner short-selling overview — Rule-check worksheet

**Task:** Compare one named market's official short-sale rule, regulator material and one broker's current short-sale requirements. No real security or account is required.

**Pass criteria:** does not generalize one broker's margin minimum or one country's rules globally; identifies locates/borrow, fees, recall and account permission.

### E. One-trade-a-day short-strategy video — Conditional paper replay

**Precondition:** the creator's written companion article and video description have been reviewed, but the original video transcript remains unavailable. The article gives a candidate screen and VWAP-close trigger, but does not fully define timeframe, stop distance, profit-target formula, size calculation or all no-trade filters. Keep this as chart observation until those missing rules are independently specified; do not call it a reproduction of the video.

**Task:** First create a written rule sheet that records the creator-described filters (10%+ rise, 200,000+ pre-market volume, tight spread), VWAP-break-and-close condition, pre-defined stop/target/size, stop discipline and partial-exit idea. Mark every missing execution parameter unknown. Until the parameters are complete and tested, use chart observation only. Do not simulate shorts in low-float/penny names. A later historical replay must use a liquid eligible instrument, realistic costs/slippage and a simulator that models the relevant short constraints.

**Pass criteria:** follows written rules, records costs/slippage and can explain why a setup was rejected. A profitable outcome is not required.

### F. Steven Dux / Chart Fanatics advanced case study — Critical appraisal only

**Task:** Identify the three setup families (gap-up short, bounce short, first red day). Use the chapter list, creator companion playbook and indexed Arabic transcript excerpts as provisional evidence only. Separate clear source statements from uncertain translated details. List missing rules, liquidity/borrow/halts/squeeze risks, and performance claims requiring independent evidence.

**Pass criteria:** learner can explain why large reported gains and one example do not establish a reproducible edge. Do not paper trade low-float examples as a beginner assignment.

### G. IBKR platform lesson — Broker field comparison

**Task:** Locate the equivalent shortable-share, borrow-fee and availability fields in the learner's own platform documentation (no account login required). If the platform is unavailable, use official public documentation only.

**Pass criteria:** explains that these are dynamic, broker-specific values; does not assume IBKR's interface or terms apply globally.

## 5. Review and completion

At assignment end, review: (a) whether pre-defined rules were followed, (b) whether costs and simulator limitations were recorded, (c) whether the learner selected no-trade when appropriate, (d) whether any short-sale constraint was overlooked, and (e) one concept needing remediation.

Do not evaluate only by simulated profit. Never extrapolate a few practice fills into expected live returns. A completed paper assignment is a learning milestone, not a recommendation to trade real money.
