# Low-Energy Day Planner CLI

A small, local-first command-line planner for low-energy and ADHD-friendly day planning. It surfaces one tiny step at a time, sorts tasks by energy level so the easiest tasks come first, and reminds you to rest. All data stays in a local JSON file — no accounts, no API keys, no internet required.

Built by Asdale Dynamics, LLC.

## The idea

Big todo lists are paralyzing when you are tired. This planner does three things differently:

1. **Small steps** — every task is a list of tiny steps, and you only ever see the next one.
2. **Energy-based sorting** — tasks marked `low` energy show before `medium` and `high`, so you never have to prioritize when you have no energy to spare.
3. **Rest reminders** — a built-in `rest` command tells you to take a break.

## Usage

Copy-paste these commands:

```bash
# Clone or open this folder, then run:
python3 low_energy_planner.py add "Brush teeth" --energy low --step "Walk to sink" --step "Brush for two minutes"
python3 low_energy_planner.py add "Write one paragraph" --energy medium --step "Open document" --step "Write five sentences"
python3 low_energy_planner.py add "Email client" --energy high

# See your tasks, easiest first
python3 low_energy_planner.py list

# See the next tiny step only
python3 low_energy_planner.py next

# Mark a task finished
python3 low_energy_planner.py done 1

# Take a break
python3 low_energy_planner.py rest --minutes 10
```

## Commands

| Command | What it does |
|---------|--------------|
| `add "title" --energy low --step "..."` | Add a task with small steps and an energy level |
| `list` | List all tasks sorted by energy (low first), then by creation time |
| `next` | Show one tiny next step for the easiest incomplete task |
| `done <id>` | Mark a task as done |
| `rest [--minutes N]` | Print a rest reminder (default 5 minutes) |

## Storage

Tasks are stored in `tasks.json` in the current folder. Nothing is sent anywhere. Delete the file to clear all data.

## Tests

```bash
python3 -m pytest
```

Tests cover the energy-based sorting logic, step progression, add/done behavior, and rest reminders.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credits: Built by Asdale Dynamics, LLC (Indiana, formed Oct 2026) — Dylan Asdale, registered nurse turned AI author and founder. Plain English, step by step, never condescending. dylanasdale.github.io
