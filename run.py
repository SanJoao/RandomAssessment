import subprocess, urllib.request, json, datetime, os

# allow running even from inside another Claude Code session (nested-session guard)
ENV = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}

SRC = "https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=25"

def agent(prompt):
    # Windows: multiline prompt as argv gets mangled by the shell -> pipe via stdin
    r = subprocess.run("claude -p", input=prompt, capture_output=True,
                       text=True, encoding="utf-8", timeout=300, shell=True, env=ENV)
    if not r.stdout.strip():
        raise RuntimeError(f"empty agent output; stderr: {r.stderr[:500]}")
    return r.stdout.strip()

hits = json.loads(urllib.request.urlopen(SRC).read().decode())["hits"]
stories = "\n".join(f"- {h['title']} | {h.get('url','')} | {h['points']} pts"
                    for h in hits)

draft = agent(f"""You curate "This Week's Reads" for ctaio.dev, a site for CTOs,
CAIOs and CIOs. From these Hacker News front-page stories, select the 4 most
relevant to TECH EXECUTIVES (budget, org design, AI strategy, risk), NOT
engineer-only interest. For each: the title, the url, and a one-line summary
through the executive lens (what a board or C-suite reader should take from it).
Output as a markdown list. Do not invent stories or urls. Summaries may only
state facts supported by the story title and points; frame relevance as a
question or angle, never as invented facts. Style: no em dashes, plain
punctuation only.
STORIES:
{stories}""")

verdict = agent(f"""Adversarial validator. Check DRAFT against STORIES: every
picked item must exist in STORIES with matching url; summaries must not claim
facts absent from the title; flag any pick that is engineer-bait rather than
executive-relevant. Return strict JSON:
{{"verdict":"pass"|"fail","issues":["..."],"notes":"..."}}
DRAFT:
{draft}
STORIES:
{stories}""")

out = (f"# This Week's Reads: auto-draft {datetime.date.today()}\n\n{draft}\n\n"
       f"---\n## Validation report (agent 2)\n```json\n{verdict}\n```\n\n"
       f"*Demo built live during a 40-min assessment. Agent 1 = curator, "
       f"agent 2 = adversarial validator; a human gate would sit before publish.*")
open("reads.md", "w", encoding="utf-8").write(out)
print(out)
