# ctaio-reads-pipeline

Two-agent pipeline for ctaio.dev's weekly "This Week's Reads" section, built
live during a 40-minute assessment.

**Chain:** HN front page (Algolia API, deterministic fetch) -> Agent 1
(executive-lens curator: picks 4 stories a CTO/CAIO/CIO audience should care
about, one-line board-level summaries) -> Agent 2 (adversarial validator:
checks every pick exists in the source data, flags summary claims not
supported by the source, flags engineer-bait) -> publish-ready markdown with
the validation verdict attached. A human gate would sit before real publish.

**Run:** `python run.py` (needs Claude Code CLI installed; agents run headless
via `claude -p`).

**Honest note:** on its first real run the validator FAILED the curator's
draft: one pick's summary asserted facts absent from the source (exactly the
failure mode the second agent exists to catch). Output preserved verbatim in
`reads.md`.
