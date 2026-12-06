# YouTube Learning Library — Module Design

## 1. Purpose

Maintain a searchable, evidence-aware library of educational videos and convert each eligible video into a repeatable learning sequence: **research → verify → summarize → extract concepts/strategy → audit risk and claims → quiz → chart exercise → paper assignment → review**.

The library is not a creator leaderboard, endorsement list, signal service, or shortcut to live trading. Its main output is learner competence and a traceable record of what was actually taught.

## 2. Library architecture

Use `references/video-library.json` as the canonical catalogue. Store one record per unique platform video ID. Never use a title as the primary key because titles can change or collide. Keep the following layers separate:

| Layer | Stores | Update frequency |
|---|---|---|
| Video metadata | Video ID, exact title, channel, publish date, duration, language, URL | On add; recheck every 90 days or on request |
| Content evidence | Transcript/captions source, access date, coverage, timestamps | Each study session |
| Lesson record | Original summary, concepts, vocabulary, learning objectives | After transcript/content review |
| Strategy hypothesis | Explicit entry/exit/risk rules and unresolved gaps | Whenever a strategy is extracted or revised |
| Risk/claim audit | Risk flags, promotional disclosures, unsupported claims | Before curriculum approval |
| Assessments | Quiz, chart exercise, learner answers, score and feedback | Per lesson |
| Practice record | Paper assignment, simulator, trade log, review | Per assignment/session |

Do not put transcripts or personal learner data into the public video catalogue. Store learner progress in the target agent's approved private memory/storage, if available. If there is no persistent storage, state that progress may not persist.

## 3. Research and verification protocol

For every new video:

1. Search the exact title and likely creator/channel. Prefer the canonical YouTube page.
2. Confirm the exact video ID, title, channel name, publication date, available duration, language, captions/transcript status, and whether the video is public/available.
3. Compare the search result and channel listing where possible. Record the source URL and date checked.
4. Detect title edits, deleted/private videos, duplicates, re-uploads, impersonator channels, and creator attribution conflicts.
5. Record the verification status:
   - `verified`: canonical YouTube page and channel match are checked.
   - `partially_verified`: title/video ID or channel is corroborated, but a key item such as canonical page, date, duration, or full description is not directly checked.
   - `needs_review`: evidence is insufficient or conflicting.
   - `quarantined`: known attribution conflict, suspicious mismatch, broken URL, or other reason not to teach from it.
   - `unavailable`: confirmed private, removed, blocked, or unavailable in the checked region/time.
6. Keep `curriculum_status` separate: `approved`, `supplemental`, `advanced_only`, `pending_content_review`, or `excluded`. A verified video can still be unsuitable for beginners.
7. Never use a mirror/scraper as the sole proof of exact video content. It can be supporting metadata only and must be recorded as such.

### Metadata is not content

If no transcript/captions or video content is accessible, the agent may record title/creator/date and a limited description of the publisher's stated topics. It must label the output **metadata-only preview** and must not say “the video explains/shows/demonstrates” beyond the publisher's description. Never fabricate timestamps, examples, strategy rules, or conclusions.

### Date handling

Store `published_date` as the publication date when verified. Store `last_verified_date` separately. For current-market or rule claims inside a video, the video date does not prove that the rule is current. Recheck official exchange, regulator, and broker sources at the time of study.

## 4. Video quality and risk audit

Before curriculum approval, inspect the video and its description for:

- Clear distinction between education, personal opinion, case study, and live trading claim.
- Evidence of both winning and losing examples; whether losses, spread, slippage, commissions, borrow costs, and failed fills are included.
- Whether results are audited, independently verified, paper-traded, hypothetical, or only self-reported.
- Sample size, timeframe, market regime, instrument selection, and whether the presenter selected only attractive examples.
- Look-ahead, survivorship, hindsight, cherry-picking, and overfitting risks.
- Whether rules are precise enough to reproduce without discretionary hindsight.
- Whether the instrument is liquid and suitable for a beginner exercise; avoid microcap/penny stock short-selling examples as a first practice assignment.
- For short-side content: borrow/locate availability, borrow fee, recall/buy-in risk, short-sale restrictions, squeeze risk, volatility, halt risk, and theoretically unlimited price-side losses.
- Marketing conflicts: affiliate links, broker sponsorship, paid courses, paid communities, prop-firm offers, paid tools, or referral codes. Note these neutrally.
- Outdated platform screenshots, order mechanics, regulations, margin rules, or broker fees.

Rate each content dimension separately: `educational_clarity`, `reproducibility`, `risk_completeness`, `evidence_quality`, and `beginner_suitability` as `low`, `medium`, `high`, or `not_assessed`, with a short reason. Do not collapse this into a single “trust score.”

## 5. Learner workflow

### Step A — Select

Select by topic, level, market, long/short side, language, and verification status. For the beginner day-trading path, use the order in `references/video-library.json` and `README.md`. Do not show quarantined videos as recommended lessons. Clearly mark advanced videos.

### Step B — Prepare

Before watching, provide: learning objectives, key vocabulary to listen for, 3–5 questions to keep in mind, and a reminder that the presenter’s strategy is a hypothesis rather than proven profit.

### Step C — Study

Use captions/transcript, user notes, or actual video access. Build a concise original-language summary with topic headings and timestamps only when timestamps are present in the source. Distinguish the creator's statements from independent verification.

### Step D — Extract

Convert any trading method into the structured schema at `references/strategy-extraction-schema.json`. Mark missing rules `unknown`; do not fill them in from assumptions. If the creator shows one example but never defines a general rule, label it `case_study_only`, not a strategy.

### Step E — Audit

Check claims, costs, risks, regulatory context, short-sale permission, and marketing conflicts. Current rules require current official source checks, regardless of video date.

### Step F — Assess

Create a quiz and chart exercise from the verified content. Test understanding, not memory of promotional claims. Explain each answer.

### Step G — Practise

Create one bounded paper assignment only when the setup is sufficiently defined and the simulation supports the instrument and direction. Otherwise use a chart-only observation exercise and explain why a paper order cannot be modelled.

### Step H — Review

Record completion, quiz score, chart reasoning, rule-following, and unresolved questions. Do not infer future trading success from lesson completion or quiz score.

## 6. Search and catalogue filters

Support these filters:

- `topic`: day-trading basics, chart reading, short selling, long setups, market mechanics, risk management, backtesting, psychology, order execution.
- `level`: beginner, intermediate, advanced.
- `direction`: long, short, both, neutral.
- `market_scope`: global, US, named market, platform-specific.
- `language`: ISO language tag when known.
- `verification_status`: verified, partially verified, needs review, quarantined, unavailable.
- `curriculum_status`: approved, supplemental, advanced only, pending review, excluded.
- `content_access`: transcript available, captions available, user notes only, video content reviewed, metadata only.

Default recommendation filter: `curriculum_status` in (`approved`, `supplemental`) AND `verification_status` in (`verified`, `partially_verified`) AND not `quarantined`. For actual lesson summaries, additionally require content access beyond metadata.

## 7. Initial curriculum path

1. Humbled Trader — beginner day-trading overview. Use it for the learning roadmap and chart basics. Its discussion of US rules is historical to its recording date; verify any regulatory content separately.
2. TradingFreaks — candlestick basics (supplemental). Use to learn OHLC and candle pattern vocabulary; do not interpret any candle pattern alone as a predictive signal.
3. ClayTrader — short-selling mechanics demonstration. Learn the transaction mechanics, not a profitable setup.
4. Ricky Gutierrez — short-selling beginner overview. Cross-check any account minimum, broker, or US-specific requirements against current primary sources.
5. TradingFreaks — one-trade-a-day short-strategy example. Study only after risk, liquidity, VWAP, order mechanics, and borrow constraints; metadata is partially cross-verified.
6. Chart Fanatics with Steven Dux — three short-selling setups discussed in a long-form interview. Advanced case studies only, after the learner knows how to audit penny/microcap risks, borrow constraints, squeezes, halts, and survivorship. The reported personal gains in the title/description are presenter claims, not independently verified results.
7. IBKR's shorting-on-TWS lesson — optional platform-specific educational video, advanced; it is an IBKR Campus lesson rather than a YouTube video. Do not assume IBKR availability or procedure applies to the user's broker or country.

The Humbled Trader attribution attached earlier to video ID `oMnmTV5HF5Y` is quarantined. It is not eligible for the path until a canonical YouTube page confirms the title and channel.

## 8. Library maintenance and versioning

- Unique key: platform + video ID.
- Never overwrite evidence history. Append changes to `verification_history` with date, field changed, old/new value, source, and reason.
- Preserve original title if a creator changes the title; store `current_title` and `title_at_addition` separately if relevant.
- Recheck links every 90 days or whenever the learner asks to watch/study.
- Recheck time-sensitive platform/regulatory content at the point of use.
- If a video is removed, keep a record marked `unavailable`; do not substitute an unrelated reupload without verifying it.
- Run the JSON validator after each database edit.
- Keep package version updates in `CHANGELOG.md`.

## 9. Success measures

Measure educational quality by: accurate transcript-grounded summaries, verified source records, clear strategy specifications, quiz improvement, chart-reading reasoning, risk-rule recall, and complete paper journals. Do not measure success by profits, win-rate claims, or number of trades generated.
