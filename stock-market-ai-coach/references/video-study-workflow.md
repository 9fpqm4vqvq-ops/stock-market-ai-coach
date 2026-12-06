# Video Study and Strategy-Extraction Workflow

## 1. Input check

Accept a canonical video URL/ID, transcript/captions, screenshots (when relevant), or learner notes. Confirm the video is not quarantined and is appropriate for the learner's level. If the transcript is absent, ask for it or provide only a metadata preview.

## 2. Evidence record

At the top of every lesson record:

- Exact title, creator/channel, URL/video ID, publication date, last-verified date.
- Transcript/caption availability and which sections were actually read.
- Content language, video market scope, stated audience/level.
- Any gaps: unavailable captions, inaccessible timestamps, unclear voiceover, missing visuals.
- Clear statement: `Transcript-grounded summary`, `Video-content-reviewed summary`, `User-notes summary`, or `Metadata-only preview`.

Do not say “I watched the video” if only a search result or description was checked.

## 3. Standard video summary

Create a concise original-language summary with these headings:

1. **Purpose and intended learner** — what the creator says the lesson is for.
2. **Main ideas** — 3–7 points actually supported by the transcript/video.
3. **Vocabulary** — plain-language definitions.
4. **Examples shown** — identify ticker/instrument only if visible in the source; state whether example is historical, live, simulated or hypothetical.
5. **Rules taught** — distinguish explicit rules from informal guidance.
6. **What the lesson does not establish** — profitability, generalizability, current regulation, borrow availability, or independently verified performance.
7. **Open questions** — missing parameters and claims requiring verification.
8. **Timestamps** — only exact timestamps supported by accessible transcript/chapter text.

Do not copy the transcript. Summarize in original words, quote only short phrases where necessary, and cite/link the source.

## 4. Strategy extraction rules

If a trading method is described, create a `strategy hypothesis` using `strategy-extraction-schema.json`. Capture only rules that are explicit. For each unspecified element, write `unknown`, `not defined`, or `discretionary`; never infer it.

A video example is not a strategy unless entry conditions, invalidation, exits, size/risk rules, and no-trade conditions can be described before the outcome is known. If the presenter explains only one winning trade, label it `case_study_only`.

## 5. Claim verification

Create a claim ledger:

| Claim | Type | Evidence from video | Independent source required? | Status |
|---|---|---|---|---|
| Example: “This setup wins 70%” | Performance claim | Presenter statement / timestamp | Yes: full trade log, sample, costs and independent verification | Unverified until proven |
| “The broker supports shorting this share” | Availability claim | Platform screenshot | Yes: current broker instrument/borrow status | Must recheck now |
| “A rule applies to every country” | Regulatory claim | Presenter statement | Yes: official regulator/exchange for the user's market | Reject as global claim |

Use claim statuses `supported_by_primary_source`, `supported_by_multiple_sources`, `presenter_claim_only`, `contradicted`, and `unverified`.

## 6. Short-side risk audit

For any short strategy extract: do not simulate an executable short in a real instrument unless the relevant market and broker permission gate passes. Evaluate borrow/locate requirements, live availability, fee, recall/buy-in, margin, dividends owed, price-test restrictions, circuit breakers/halts, squeeze risk, gap risk and unbounded upside price risk. A paper simulator may not model any of these accurately; label the exercise as chart observation if so.

## 7. Strategy-readiness decision

Use one of:

- `not_a_strategy`: concept only or no reproducible setup.
- `case_study_only`: one or few examples, hindsight/discretion.
- `incomplete_hypothesis`: some key rules missing.
- `ready_for_definition_review`: enough explicit details to draft a testable specification, but not yet validated.
- `ready_for_backtest_design`: strategy rules and data requirements are sufficiently explicit to design testing.

Never label a video strategy `validated` based solely on the video. Validation requires independent data, realistic costs, holdout testing, robustness checks and further paper testing under the main skill's backtesting section.

## 8. Lesson completion record

Record learner's answers, quiz score, chart exercise, unresolved misconceptions, paper assignment (if any), and next recommended topic. Do not infer competence only from a multiple-choice score; require the learner to explain the setup and its failure conditions in their own words.
