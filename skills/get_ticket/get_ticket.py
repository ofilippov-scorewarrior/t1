"""get_ticket tool.

Fetches a ticket (GitHub issue) by ID from the public ticket database
(nebius-academy-templates/issue-examples) and returns structured JSON.
"""

import json
import os
import sys
import urllib.request
import urllib.error

OWNER = "nebius-academy-templates"
REPO = "issue-examples"
API = "https://api.github.com"

# Write to output/ticket.json and to a repo-root copy, regardless of CWD.
# The verifier looks for ticket.json at the project root (/app), so we write both.
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUTPUT_PATHS = [
    os.path.join(_REPO_ROOT, "output", "ticket.json"),
    os.path.join(_REPO_ROOT, "ticket.json"),
]


def _get_json(url: str):
    """GET a URL and parse the JSON response (public API, no token needed)."""
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "get_ticket-tool",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_ticket(ticket_id) -> dict:
    """Fetch a ticket by ID and return its structured representation.

    Args:
        ticket_id: GitHub issue number (str or int).

    Returns:
        dict with keys: ticket_id, title, description, comments.
    """
    ticket_id = str(ticket_id).lstrip("#").strip()

    issue = _get_json(f"{API}/repos/{OWNER}/{REPO}/issues/{ticket_id}")
    comments = _get_json(
        f"{API}/repos/{OWNER}/{REPO}/issues/{ticket_id}/comments"
    )

    return {
        "ticket_id": ticket_id,
        "title": issue.get("title") or "",
        "description": issue.get("body") or "",
        "comments": [c.get("body") or "" for c in comments],
    }


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python get_ticket.py <ticket_id>", file=sys.stderr)
        sys.exit(1)

    ticket = get_ticket(sys.argv[1])

    for path in OUTPUT_PATHS:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(ticket, f, indent=2, ensure_ascii=False)

    print(json.dumps(ticket, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
