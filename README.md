# Low-Energy Day Planner CLI

A small, local-first command-line planner for low-energy and ADHD-friendly day planning. It surfaces one tiny step at a time, sorts tasks by energy level so the easiest tasks come first, and reminds you to rest. All data stays in a local JSON file — no accounts, no API keys, no internet required.

Built by Asdale Dynamics, LLC.

## The idea

Big todo lists are paralyzing when you are tired. You open your app, see forty unsorted items, and nothing gets done. This planner does three things differently:

1. **Small steps** — every task is a list of tiny steps, and you only ever see the next one.
2. **Energy-based sorting** — tasks marked `low` energy show before `medium` and `high`, so you never have to prioritize when you have no energy to spare.
3. **Rest reminders** — a built-in `rest` command tells you to take a break.

## Who this is for

Adults with ADHD, low energy, or chronic fatigue — and anyone (like shift workers and nurses) who needs plain-English, low-decision planning that works when they are tired. Education-friendly and written in plain English, never condescending.

## Usage

Copy-paste these commands:

```bash
# Open this folder, then add a few tasks with small steps:
python3 low_energy_planner.py add "Brush teeth" --energy low --step "Walk to sink" --step "Brush for two minutes"
python3 low_energy_planner.py add "Write one paragraph" --energy medium --step "Open document" --step "Write five sentences"
python3 low_energy_planner.py add "Email client" --energy high

# See your tasks, easiest energy first
python3 low_energy_planner.py list

# See only the next tiny step
python3 low_energy_planner.py next

# Finish the current step and move to the next one
python3 low_energy_planner.py advance 1

# Mark a whole task finished
python3 low_energy_planner.py done 1

# Take a break
python3 low_energy_planner.py rest --minutes 10
```

## Worked example: a low-energy evening

You just got home from a long shift and the thought of "clean the kitchen" feels impossible. Instead of one big task, break it down:

```bash
python3 low_energy_planner.py add "Clean kitchen" --energy low --step "Put one dish in the dishwasher" --step "Wipe one counter"
python3 low_energy_planner.py next
```

You only see "Put one dish in the dishwasher." When you finish it:

```bash
python3 low_energy_planner.py advance 1
```

Now you see "Wipe one counter." One tiny step at a time, and when you're done, `rest` reminds you to take a break.

## Commands

| Command | What it does |
|---------|--------------|
| `add "title" --energy low --step "..."` | Add a task with small steps and an energy level (`low`, `medium`, or `high`) |
| `list` | List all tasks sorted by energy (low first), then by creation time |
| `next` | Show one tiny next step for the easiest incomplete task |
| `advance <id>` | Finish the current step and move to the next one (marks the task done on the last step) |
| `done <id>` | Mark a whole task as done |
| `rest [--minutes N]` | Print a rest reminder (default 5 minutes) |

## Storage

Tasks are stored in `tasks.json` in the current folder. Nothing is sent anywhere. Delete the file to clear all data. Local-first by design: no account, no API key, no internet required.

## Tests

```bash
python3 -m pytest
```

Tests cover energy-based sorting, step progression, add/done/advance behavior, rest reminders, and robust handling of missing or corrupt storage files.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credits: Built by Asdale Dynamics, LLC (Indiana, formed Oct 2026) — Dylan Asdale, registered nurse turned AI author and founder. Plain English, step by step, never condescending. dylanasdale.github.io
