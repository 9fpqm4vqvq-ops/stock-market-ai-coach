# Stock Market AI Coach

A beginner-first Agent Skill for learning global stock and ETF day trading through structured lessons, source-checked market research, strategy analysis, risk management, backtesting discipline, and paper-trade review. Includes a curated YouTube Learning Library with video summaries, strategy extraction, quizzes, chart exercises, and simulated assignments.

> **Educational use only.** This project is not investment advice, does not promise or imply profitability, and does not place or manage brokerage orders. The default workflow is learning and paper trading.

## What it does

Stock Market AI Coach is designed to help a learner build sound process before considering real-money trading. It starts at beginner level, focuses on intraday trading, and can discuss listed stocks and ETFs across markets. It does not assume that every exchange, security, broker, short-sale facility, or market-data feed is available in the learner's country.

### Core capabilities

- **Learn:** A progressive curriculum covering market structure, orders, candlesticks, trends, indicators, liquidity, fundamental context, and trading psychology.
- **Analyze stocks:** A repeatable research framework that separates verified facts, calculations, assumptions, and interpretations.
- **Prepare a session:** A pre-market and end-of-day workflow that checks market hours, relevant events, data timestamps, and no-trade conditions.
- **Build strategies:** Turn trading ideas into explicit, falsifiable rules for entries, exits, invalidation, sizing, and filters.
- **Compare long and short setups:** Study both bullish and bearish scenarios while checking short-sale permissions, borrow availability, costs, and squeeze/recall risks.
- **Backtest:** Audit data quality and test assumptions while accounting for transaction costs, slippage, look-ahead bias, survivorship bias, and overfitting.
- **Paper-trade:** Use structured assignments, pre-defined limits, and a journal to evaluate the learner's process.
- **Study YouTube lessons:** Convert accessible transcripts or user-provided notes into grounded lessons, strategy hypotheses, knowledge checks, chart exercises, and paper assignments.

## Quick start

1. Download or clone this repository.
2. Install the skill using the folder-based skill mechanism supported by your agent. Keep `SKILL.md`, `references/`, and `scripts/` together in the same skill directory.
3. Enable or reload the skill in your agent.
4. Start with `LEARN` or `VIDEO LIBRARY`.

Example commands (or use equivalent natural language):

```text
LEARN
VIDEO LIBRARY beginner short day trading
STUDY VIDEO https://www.youtube.com/watch?v=VIDEO_ID
EXTRACT STRATEGY [video or transcript]
VIDEO QUIZ [video or lesson]
CHART EXERCISE [concept]
BUILD STRATEGY [idea]
BACKTEST [strategy and dataset]
PAPER ASSIGNMENT [strategy]
PAPER TRADE REVIEW [trade log]
END-OF-DAY REVIEW [date / session]
```

The exact command syntax depends on the host agent. Some hosts accept a folder-based skill; others accept only a single Markdown prompt or use a different manifest/import convention. Follow the target agent's installation requirements. The skill does not install itself or grant new tool permissions.

## Learning path

The curriculum is designed for a beginner and should be completed progressively:

1. Stock-market foundations and how shares/ETFs trade.
2. Orders, bid/ask spread, liquidity, volume, slippage, and trading sessions.
3. Candlesticks, OHLC, price action, trends, support, and resistance.
4. Volume, VWAP, moving averages, RSI, MACD, and indicator limitations.
5. Company and event context, earnings, filings, and scheduled catalysts.
6. Long-side intraday setups and confirmation.
7. Short-sale mechanics, market-specific restrictions, and bearish setups.
8. Risk controls, position sizing, stop logic, and daily loss limits.
9. Strategy specification and historical backtesting.
10. Paper-trading execution, journaling, review, and readiness assessment.

The agent should check understanding before progressing. Completing a lesson or quiz is not evidence that a strategy is profitable.

## YouTube Learning Library

The initial catalogue is in [`references/video-library.json`](references/video-library.json). It records video identity, creator, date, level, topics, intended curriculum position, verification state, access limitations, and risk-review notes.

The initial curriculum includes:

| Learning purpose | Video / source | Status |
|---|---|---|
| Beginner day-trading overview | [Humbled Trader — Free Course: Day Trading for Beginners 2026](https://www.youtube.com/watch?v=YGpiVS8BNLw) | Description + partial transcript excerpt; full transcript not reviewed |
| Candlestick foundations | [TradingFreaks — The Ultimate Trading Candle Course (Part 1/3)](https://www.youtube.com/watch?v=QAze3WIqid4) | Creator companion article reviewed; video transcript not accessed |
| Short-sale mechanics | [ClayTrader — How to Short a Stock: Watch Me Do It](https://www.youtube.com/watch?v=9vEGbZQUrnQ) | Metadata verified; transcript not reviewed |
| Short-selling basics | [Ricky Gutierrez — How To Short A Stock As A Beginner](https://www.youtube.com/watch?v=3-4cbg1k1p4) | Third-party summary/Q&A reviewed; raw transcript not reviewed |
| Short strategy example | [TradingFreaks — One Trade a Day: My Short Strategy for US Stocks](https://www.youtube.com/watch?v=FLK8Iv9l1Ug) | Detailed creator companion article reviewed; video transcript not accessed |
| Advanced short case study | [Chart Fanatics — If You Only Watch One Trading Strategy Video, Make It This](https://www.youtube.com/watch?v=52ZsDmFHqyY) | Creator companion playbook reviewed; full video transcript not reviewed |
| Broker-specific shorting lesson | [IBKR Campus — Shorting Stocks on Trader Workstation](https://www.interactivebrokers.com/campus/trading-lessons/shorting-stocks-on-ibkrs-trader-workstation-tws/) | Full official lesson-page text reviewed; video not played |

**Important:** evidence levels differ by item. The catalogue records whether only metadata/description, a partial transcript excerpt, a third-party summary, a creator companion playbook, or official lesson-page text was reviewed. None of these labels should be upgraded to a full transcript review unless the full transcript/captions are actually inspected. Creator claims, strategy performance, broker terms, and account rules require independent checks. One previously misattributed YouTube link is quarantined in the JSON catalogue and excluded from the curriculum.

See [`references/youtube-learning-library.md`](references/youtube-learning-library.md) for research rules, [`references/video-study-workflow.md`](references/video-study-workflow.md) for the lesson workflow, and [`references/video-derived-skills.md`](references/video-derived-skills.md) for the reusable modules extracted from reviewed material.



## Video-derived skill modules

The reusable learning pack is in [`references/video-derived-skills.md`](references/video-derived-skills.md). It turns accessible lesson material into teachable modules on beginner day-trading orientation, short-selling mechanics, short-strategy evaluation, advanced short-case-study critique, and broker short-availability research.

**Evidence is not uniform.** The IBKR official lesson-page text was reviewed; the Humbled Trader source exposes only a partial transcript excerpt; the Ricky Gutierrez material is a third-party summary/Q&A; and the Chart Fanatics episode has a detailed companion playbook. The TradingFreaks candle and one-trade-a-day videos now have creator-published companion articles reviewed, but their original video transcripts remain unavailable. The Chart Fanatics interview has only partial indexed excerpts from an Arabic transcript rendering, not a verified English transcript. The ClayTrader target-video transcript remains unavailable; separate ClayTrader publications are clearly labelled as supplementary material. The skill pack does not pretend all seven items have full transcript-derived lessons.

Use `VIDEO SKILLS` to list the modules and `LEARN FROM VIDEO [topic]` to teach from them with the evidence label included.

## Research and data integrity

When analyzing a current security or market, the agent should:

- Confirm the exact company/fund, ticker, exchange, security type, and trading currency.
- Identify the market timezone, session status, data timestamp, and whether quotes are real-time, delayed, indicative, or end-of-day.
- Prefer exchange, regulator, issuer, broker, and official filing sources for material claims.
- Check the publication date separately from the event date in news coverage.
- Verify market hours, holidays, settlement, margin, short-sale rules, borrow conditions, fees, and taxes for the relevant country and broker before making jurisdiction-specific statements.
- Mark missing or conflicting evidence clearly; never invent a price, quote, indicator, filing result, borrow availability, or rule.

A rule from one country must never be presented as a global rule. Market regulations and broker conditions change; the agent must re-check current official sources when they matter.

## Risk and usage boundaries

- Paper trading is the default. The package does not authorize live trading.
- The skill does not submit, modify, or cancel orders and must not request passwords, API secrets, or brokerage credentials.
- Short selling can create losses greater than the initial proceeds and may involve borrow fees, forced buy-ins, recalls, halts, and limited availability. Rules differ by market and broker.
- Backtests can be misleading because of poor data, survivorship/look-ahead bias, overfitting, spreads, fees, slippage, and unrealistic fills.
- Simulated fills and paper results are not equivalent to live execution and do not prove future profitability.
- “No trade” is a valid outcome. The skill must not manufacture a setup or promise a win rate or return.

The main skill includes default practice risk limits. These are conservative training constraints, not guarantees of safety and not recommendations for a live account.

## Repository structure

```text
stock-market-ai-coach/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── GITHUB_DESCRIPTION.txt
├── references/
│   ├── paper-trading-assignments.md
│   ├── strategy-extraction-schema.json
│   ├── video-assessment-workflows.md
│   ├── video-derived-skills.md
│   ├── video-library.json
│   ├── video-study-workflow.md
│   └── youtube-learning-library.md
└── scripts/
    └── validate_video_library.py
```

## Validation

The video catalogue validator uses only the Python standard library:

```bash
python scripts/validate_video_library.py references/video-library.json
```

It checks JSON structure, required fields, duplicate platform/video IDs, YouTube ID/URL consistency, allowed verification states, and quarantine rules. It does **not** confirm that a video remains online, that the transcript matches its metadata, or that any trading strategy is profitable.

## Integrations and limitations

This repository provides the agent's instructions, workflows, catalogue, schemas, and validator. It does **not** bundle or automatically connect:

- Live or historical market-data feeds.
- YouTube Data API, transcript extraction, or video downloading.
- TradingView or another charting platform.
- A backtesting engine or verified market dataset.
- A broker, paper-trading account, or order-routing system.
- Persistent progress storage or a trade-journal database.

The host agent must supply suitable tools and permissions. When a required integration is unavailable, the agent should explain the limitation and use user-provided data or a clearly labelled hypothetical example instead.

## Contributing

Contributions should preserve the source-verification and paper-first principles. When adding a video, record the canonical URL, video ID, exact title, channel/creator, publication date, language, curriculum level, verification evidence, content-access status, risk notes, affiliate/promotional disclosures, and last-checked date. Quarantine uncertain or misattributed entries. Do not add claims of strategy profitability without reproducible, independently reviewed evidence.

Before submitting changes, run the catalogue validator and check that all referenced files exist.

## License

No license file is included yet. Public visibility on GitHub does not by itself grant permission to reuse, modify, or redistribute this project. Add an explicit license before accepting external contributions or granting reuse rights.

## Disclaimer

This project is an educational software resource, not financial, investment, legal, tax, or brokerage advice. The author and contributors do not guarantee accuracy, availability, returns, or suitability. Markets involve risk, and day trading and short selling can lead to substantial losses. Verify current official rules and broker terms independently and make your own decisions.
