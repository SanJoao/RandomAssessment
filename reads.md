# This Week's Reads: auto-draft 2026-08-12

- **Tailscale Traces Database Corruption to 16y/o SQLite WAL-Reset Bug** | https://tailscale.com/blog/sqlite-wal-reset-bug | A 16 year old bug in one of the world's most widely deployed databases bit a major vendor in production; a prompt to ask how much latent risk sits in your own "boring, battle-tested" dependencies.
- **AI is removing the middle class of software engineering?** | https://blog.florianherrengt.com/ai-removing-middle-class-software-engineering.html | A widely discussed argument that AI is hollowing out mid-level engineering roles; raises the org design question of where your next senior engineers come from if the middle rungs disappear.
- **Someone is running mass vulnerability scans, spoofing AI bots like ClaudeBot** | https://knownagents.com/insights | Attackers are reportedly disguising vulnerability scans as legitimate AI crawlers; worth asking your security team whether bot allowlists based on user agent strings are still a safe control.
- **Lovable raises $400M Series C** | https://lovable.dev/blog/series-c | A $400M round for an AI app-building platform signals continued investor conviction in AI-assisted development; a data point for build-vs-buy discussions and for how you assess vendor viability in this category.

---
## Validation report (agent 2)
```json
{"verdict":"pass","issues":[],"notes":"All 4 picks match STORIES exactly on title and URL (Tailscale/SQLite 852pts, AI middle-class 755pts, ClaudeBot spoofing scans 241pts, Lovable Series C 102pts). Summaries stay within title-supported claims plus hedged framing: 'in production' (Tailscale) is a mild inference from 'traces database corruption'; 'one of the world's most widely deployed databases' (SQLite) and 'AI app-building platform' (Lovable) are accurate common knowledge, not fabricated specifics; 'reportedly' and 'worth asking' hedges are used appropriately. No engineer-bait: each pick has a clear executive angle (dependency/supply-chain risk, talent pipeline and org design, security control validity, market/vendor viability). Correctly skipped engineer-bait candidates like Chrome JPEG scaling, HTML-over-WebSockets, Flutter 3.47, and dynamic programming."}
```

*Demo built live during a 40-min assessment. Agent 1 = curator, agent 2 = adversarial validator; a human gate would sit before publish.*