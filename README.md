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

**Honest iteration log:** run 1, the validator FAILED the curator's draft:
one pick's summary asserted facts absent from the source (invented "frontier
class release" claims about a bare model listing), exactly the failure mode
the second agent exists to catch. Fix: constrained the curator to
title-supported facts only, with relevance framed as questions rather than
invented claims. Run 2: pass, with the validator confirming hedged framing
and noting it correctly skipped engineer-bait candidates. Current `reads.md`
is the run-2 output.
