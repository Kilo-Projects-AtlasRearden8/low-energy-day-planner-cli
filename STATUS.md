# STATUS

## What was built

A local-first Python CLI for low-energy and ADHD-friendly day planning: `low_energy_planner.py`.

Features:
- `add` — add a task with an energy level (low/medium/high) and small steps
- `list` — list tasks sorted by energy (low first), then by creation time
- `next` — show one tiny next step at a time
- `done <id>` — mark a task complete
- `rest [--minutes N]` — print a rest reminder
- Local JSON storage (`tasks.json`) — no accounts, no API keys, no internet
- Tests in `tests/test_low_energy_planner.py` covering sorting logic, step progression, add/done, and rest reminders

## Files

- `idea.md` — problem statement and build verdict (VERDICT: BUILD)
- `README.md` — usage, commands, license, credit to Asdale Dynamics, LLC
- `LICENSE` — MIT, copyright line exactly "Copyright (c) 2026 Asdale Dynamics, LLC"
- `low_energy_planner.py` — CLI and planner logic
- `tests/test_low_energy_planner.py` — 10 tests
- `STATUS.md` — this file

## How to run

```bash
python3 low_energy_planner.py add "Shower" --energy low --step "Turn on water" --step "Step in"
python3 low_energy_planner.py list
python3 low_energy_planner.py next
python3 low_energy_planner.py done 1
python3 low_energy_planner.py rest --minutes 10
```

## Verification results

- `python3 -m pytest`: 10 passed, 0 failed
- Manual CLI smoke test: add, list, next, done, rest all work as expected
- No TODOs, stubs, or placeholder content in code
- No secrets, API keys, or personal data in files
- No `.github/workflows` directory created

## Known gaps

- No actual countdown timer for `rest` (prints a reminder only)
- Tasks persist in `tasks.json` in the current working directory; no configurable path flag
- No sync, cloud backup, or multi-user support (by design: local-first)
- Healthcare content is education only, never medical advice
