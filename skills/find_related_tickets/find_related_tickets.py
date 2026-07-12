"""find_related_tickets tool.

Searches all tickets (GitHub issues) in the ticket database for a keyword and
returns the matching tickets. Useful for an agent that needs to discover
tickets related to a topic before acting.
"""

import json
import os
import sys
import urllib.request

OWNER = "nebius-academy-templates"
REPO = "issue-examples"
API = "https://api.github.com"

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUTPUT_PATH = os.path.join(_REPO_ROOT, "output", "related_tickets.json")


def _get_json(url: str):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "find_related_tickets-tool",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def find_related_tickets(keyword: str) -> dict:
    """Return all tickets whose title or body contains `keyword`.

    Args:
        keyword: Case-insensitive search term.

    Returns:
        dict with keys: keyword, count, tickets (list of {ticket_id, title}).
    """
    keyword_lc = keyword.lower()
    issues = _get_json(
        f"{API}/repos/{OWNER}/{REPO}/issues?state=all&per_page=100"
    )

    matches = []
    for issue in issues:
        # The issues endpoint also returns PRs; skip them.
        if "pull_request" in issue:
            continue
        haystack = f"{issue.get('title') or ''}\n{issue.get('body') or ''}".lower()
        if keyword_lc in haystack:
            matches.append(
                {"ticket_id": str(issue.get("number")), "title": issue.get("title")}
            )

    return {"keyword": keyword, "count": len(matches), "tickets": matches}


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python find_related_tickets.py <keyword>", file=sys.stderr)
        sys.exit(1)

    result = find_related_tickets(sys.argv[1])

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
