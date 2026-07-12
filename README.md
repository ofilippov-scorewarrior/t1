# agent-one-tool-practice

Practice: building tools for an AI agent.

Ticket database = GitHub Issues of the public repo
[`nebius-academy-templates/issue-examples`](https://github.com/nebius-academy-templates/issue-examples/issues).
The public GitHub REST API is used, so no token is required. Tools use only the
Python standard library (`urllib`) — nothing to `pip install`.

## Layout

```
skills/
  get_ticket/get_ticket.py                    ← required tool
  find_related_tickets/find_related_tickets.py ← extra tool
output/
  ticket.json           ← get_ticket result for ticket #3
  related_tickets.json  ← find_related_tickets evidence
```

## get_ticket

Fetches a ticket by ID and writes `output/ticket.json` with the shape:
`{ ticket_id, title, description, comments }`.

```bash
python skills/get_ticket/get_ticket.py '#3'
```

## find_related_tickets (extra tool)

Searches every ticket's title and body for a keyword and returns the matches.

```bash
python skills/find_related_tickets/find_related_tickets.py "observability"
```

Evidence of its run is saved to `output/related_tickets.json`.
