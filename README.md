# CES Hall Sweep

A reusable planning skill for the part of CES that doesn't fit in a calendar: verify booths, sweep one hall at a time, split team coverage, and tie every stop to an objective.

## Try it

Copy the `ces-hall-sweep` folder into `$CODEX_HOME/skills` (typically `~/.codex/skills`), then ask:

> Use $ces-hall-sweep to turn my current CES target list into hall routes, an owner schedule and a map. Do not book or contact anyone.

Optional local CSV check: `python3 scripts/validate_targets.py assets/synthetic-targets.csv`. The fixture is fictional. The skill and validator do not include a live directory integration or verify facts without sources.

Independent of CTA and CES. No event access, booking or private data is bundled.

For an all-source CES event sweep, use the [event discovery runbook](references/event-discovery.md). It combines official programs, organizer listings, public RSVP platforms and independent calendars, then applies one evidence and deduplication standard. Private or unindexed events are outside coverage.

## License

[MIT](LICENSE).
