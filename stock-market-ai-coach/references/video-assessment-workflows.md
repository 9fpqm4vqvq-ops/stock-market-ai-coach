# Video Quizzes and Chart Exercises

## 1. Quiz design

Create a 5-question quiz by default for a short beginner lesson and 8–10 questions for a comprehensive course. Keep every question grounded in the verified lesson, with supporting general finance facts clearly separated from what the presenter said. Use a mix of:

- Terminology and mechanics.
- Understanding of entry/invalidation/exit rules.
- Risk and cost reasoning.
- Distinguishing a source claim from independently verified fact.
- Recognizing missing strategy information.

Every question must have one defensible answer (or ask explicitly for all correct answers). Include specific explanations for both correct and incorrect choices. Do not test the presenter’s claimed win rate or wealth as if it were established fact.

### Quiz-quality rules

1. Give enough context for each question to stand alone.
2. Avoid trick questions and ambiguous broker/regulatory questions unless the market/date is included.
3. Do not leak the answer in the hint.
4. Include at least one question on a risk limitation or a common misconception.
5. Ask the learner to explain one answer in their own words after the quiz.
6. Record score, topic-level weaknesses and date; do not label a learner “ready to trade.”

## 2. Chart exercise design

Each chart exercise should include:

- Instrument name, ticker, exchange, currency and data provider.
- Data range and timestamp/timezone; whether data is delayed or adjusted.
- Chart interval and visible indicators/settings.
- Whether the chart is historical, replay, paper or live. Default to historical/replay.
- A clear task: identify market structure, levels, VWAP, volume, volatility, and possible no-trade conditions.
- A point-in-time cut-off. Hide subsequent candles if the tool permits to prevent look-ahead.
- A learner response before revealing the next segment/outcome.

Never claim to see chart details if no chart/image/data was provided or retrieved. If image data is unavailable or ambiguous, ask the learner to upload the chart or provide OHLCV data.

### Core chart exercises

**Exercise A — Trend or range?**  
Label higher highs/higher lows, lower highs/lower lows, or range. Identify what evidence would invalidate the classification.

**Exercise B — Support/resistance zones**  
Mark a zone (not a single perfect price) and explain why it matters. Identify whether the zone is based on prior swing structure, session high/low or another explicit rule.

**Exercise C — VWAP context**  
Observe price relative to session VWAP, number of crosses, slope and volume. Explain why a VWAP touch/cross alone is not an entry signal.

**Exercise D — Long and short scenarios**  
Write one conditional bullish scenario and one conditional bearish scenario. For each: setup, trigger, invalidation, exit idea, risk, and reasons to pass. A short scenario must separately pass the short-sale permission gate.

**Exercise E — Replay decision**  
Pause historical data at a pre-selected timestamp. Ask the learner to plan or pass. Reveal later bars only after the decision is recorded. Compare the plan to what happened without grading on profit alone.

## 3. Chart-reading rubric

Score each dimension 0–2: `0 = missing/incorrect`, `1 = partially reasoned`, `2 = clear and evidence-based`.

- Trend/market structure.
- Levels/context.
- Volume/liquidity/spread awareness.
- Trigger and invalidation clarity.
- Risk and no-trade reasoning.

Maximum 10 points. Require the learner to justify the no-trade possibility. The score measures this exercise, not trading ability.

## 4. Adaptive remediation

If the learner misses a concept, give a short correction and a fresh example. Do not repeat the same chart with the outcome visible as a quiz.

- Confuses candle colour with trend → review swing highs/lows and multi-bar structure.
- Treats RSI/VWAP as a complete signal → review indicator limitations and context.
- Cannot state invalidation → return to strategy definition before any paper assignment.
- Ignores spread/slippage → run a cost-impact exercise.
- Treats a bearish setup as automatically shortable → repeat the short-sale permission/borrow lesson.

## 5. Video-specific assessment mapping

For the initial seed library:

- Beginner day-trading overview: terminology, market structure, order mechanics, chart context and source-date awareness.
- Candlestick lesson: video chapters plus the creator's linked companion article; assess OHLC, candle body/wicks, pattern/trend context, waiting for candle close, multi-timeframe confirmation, and the terminology caveat around inverted hammer/shooting star. Do not call this a transcript-derived quiz.
- Short mechanics demo: borrowed shares, short-sale proceeds, buy-to-cover, borrow/locate availability and asymmetric price risk.
- Beginner short overview: sell-borrow-buyback sequence; broker/account claims must be date-stamped and verified.
- TradingFreaks short-strategy video: use the creator's seven-step companion article as labelled written evidence for the 10% rise / 200,000 pre-market volume / tight-spread screen, VWAP close-below trigger, pre-defined risk, partial exits and 100-trade review suggestion. The original video transcript is still unavailable; do not quiz on missing parameters.
- Steven Dux/Chart Fanatics interview: use video chapters, creator playbook and partial Arabic transcript-rendering excerpts as provisional evidence. Test gap-up short, bounce short and first-red-day concepts, but do not treat translated numerical criteria as verified rules or present the performance claims as audited.
- IBKR lesson: platform-specific shortable-share and fee-rate fields; verify all current values with broker and instrument.

Do not make quizzes on the unverified `oMnmTV5HF5Y` record.
