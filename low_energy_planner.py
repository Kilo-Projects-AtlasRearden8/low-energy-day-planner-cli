"""low_energy_planner.py

A small, local-first CLI for low-energy and ADHD-friendly day planning.

Features:
  - Add tasks with an energy level (low / medium / high)
  - Tasks are broken into small steps
  - Task list is sorted by energy level (low first) so tired users
    always see the easiest next step first
  - `next` shows one tiny step at a time
  - `rest` prints a rest reminder
  - All data is stored in a local JSON file (tasks.json). No accounts,
    no API keys, no internet required.

Usage:
  python3 low_energy_planner.py add "Shower" --energy low --step "Turn on water" --step "Step in"
  python3 low_energy_planner.py list
  python3 low_energy_planner.py next
  python3 low_energy_planner.py advance 1
  python3 low_energy_planner.py done 1
  python3 low_energy_planner.py rest
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from typing import Any

DATA_FILE = "tasks.json"

ENERGY_ORDER = {"low": 0, "medium": 1, "high": 2}
ENERGY_LEVELS = ("low", "medium", "high")


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _new_id(tasks: list[dict[str, Any]]) -> int:
    if not tasks:
        return 1
    return max(int(t.get("id", 0)) for t in tasks) + 1


def load_tasks(path: str = DATA_FILE) -> list[dict[str, Any]]:
    """Load tasks from the local JSON storage file.

    Returns an empty list when the file is missing or contains invalid
    JSON so a tired user is never greeted with a traceback.
    """
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(data, list):
        return []
    return data


def save_tasks(tasks: list[dict[str, Any]], path: str = DATA_FILE) -> None:
    """Persist tasks to the local JSON storage file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def sort_tasks(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sort tasks by energy level (low first), then by creation time.

    This is the core sorting logic for low-energy days: the easiest
    tasks surface first so the user never has to prioritize when
    tired.
    """
    return sorted(
        tasks,
        key=lambda t: (
            ENERGY_ORDER.get(str(t.get("energy", "medium")).lower(), 1),
            str(t.get("created_at", "")),
        ),
    )


def incomplete_tasks(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [t for t in tasks if not t.get("done", False)]


def next_step(tasks: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the next tiny step to take: current step of the first
    incomplete task in energy-sorted order. None when nothing remains."""
    ordered = sort_tasks(tasks)
    for task in incomplete_tasks(ordered):
        steps = task.get("steps") or []
        idx = int(task.get("step_index", 0))
        if idx < len(steps):
            return {
                "task_id": task.get("id"),
                "task": task.get("title"),
                "energy": task.get("energy"),
                "step_index": idx,
                "step": steps[idx],
                "total_steps": len(steps),
            }
    return None


def add_task(
    title: str,
    energy: str = "medium",
    steps: list[str] | None = None,
    path: str = DATA_FILE,
) -> dict[str, Any]:
    """Add a task and persist it. Returns the created task."""
    energy = energy.strip().lower()
    if energy not in ENERGY_ORDER:
        raise ValueError(f"energy must be one of {ENERGY_LEVELS}")
    if not steps:
        steps = [title]
    steps = [s for s in steps if s.strip()]
    tasks = load_tasks(path)
    task: dict[str, Any] = {
        "id": _new_id(tasks),
        "title": title,
        "energy": energy,
        "steps": steps,
        "step_index": 0,
        "done": False,
        "created_at": now_iso(),
    }
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def mark_done(task_id: int, path: str = DATA_FILE) -> dict[str, Any] | None:
    """Mark a task as done and persist. Returns the task or None."""
    tasks = load_tasks(path)
    for task in tasks:
        if int(task.get("id", 0)) == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return task
    return None


def advance_step(task_id: int, path: str = DATA_FILE) -> dict[str, Any] | None:
    """Advance a task to its next small step.

    Increments ``step_index``. When the last step was already current,
    marks the task done instead. Returns the updated task or None when
    the task is not found.
    """
    tasks = load_tasks(path)
    for task in tasks:
        if int(task.get("id", 0)) != task_id:
            continue
        steps = task.get("steps") or []
        idx = int(task.get("step_index", 0))
        if idx >= len(steps):
            task["done"] = True
        else:
            task["step_index"] = idx + 1
            if task["step_index"] >= len(steps):
                task["done"] = True
        save_tasks(tasks, path)
        return task
    return None


def rest_reminder(minutes: int = 5) -> str:
    """Return a rest reminder message. Local-first, no notifications."""
    return (
        f"Rest reminder: take a {minutes}-minute break. "
        "Step away from the screen, stretch, drink water, or close your eyes. "
        "The tasks will still be here when you get back."
    )


def _format_task(task: dict[str, Any]) -> str:
    steps = task.get("steps") or []
    idx = int(task.get("step_index", 0))
    step_text = steps[idx] if idx < len(steps) else "(all steps done)"
    status = "done" if task.get("done") else "open"
    return (
        f"#{task.get('id')} [{task.get('energy')}] {task.get('title')} ({status})\n"
        f"    step {idx + 1}/{len(steps)}: {step_text}"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="low_energy_planner",
        description="Low-energy and ADHD-friendly day planner (local JSON storage).",
    )
    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="add a task")
    p_add.add_argument("title", help="task title")
    p_add.add_argument(
        "--energy",
        choices=ENERGY_LEVELS,
        default="medium",
        help="energy level (default: medium)",
    )
    p_add.add_argument(
        "--step",
        action="append",
        default=[],
        help="small step for the task (repeatable)",
    )

    sub.add_parser("list", help="list tasks sorted by energy level")
    sub.add_parser("next", help="show the next tiny step")

    p_advance = sub.add_parser("advance", help="move to the next small step of a task")
    p_advance.add_argument("id", type=int, help="task id")

    p_done = sub.add_parser("done", help="mark a task as done")
    p_done.add_argument("id", type=int, help="task id")

    p_rest = sub.add_parser("rest", help="print a rest reminder")
    p_rest.add_argument(
        "--minutes",
        type=int,
        default=5,
        help="suggested rest length in minutes (default: 5)",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        try:
            task = add_task(args.title, args.energy, args.step or None)
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        print(f"added task #{task['id']}: {task['title']} [{task['energy']}]")
        return 0

    if args.command == "list":
        tasks = sort_tasks(load_tasks())
        if not tasks:
            print("No tasks yet. Add one with: python3 low_energy_planner.py add \"<task>\"")
            return 0
        for task in tasks:
            print(_format_task(task))
        return 0

    if args.command == "next":
        tasks = load_tasks()
        step = next_step(tasks)
        if step is None:
            print("All done! Time to rest.")
            return 0
        print(
            f"Next step for #{step['task_id']} [{step['energy']}] "
            f"\"{step['task']}\" ({step['step_index'] + 1}/{step['total_steps']}):\n"
            f"  {step['step']}"
        )
        return 0

    if args.command == "advance":
        task = advance_step(args.id)
        if task is None:
            print(f"error: task #{args.id} not found", file=sys.stderr)
            return 1
        steps = task.get("steps") or []
        idx = int(task.get("step_index", 0))
        if task.get("done"):
            print(
                f"task #{task['id']} \"{task['title']}\" is complete — all steps done."
            )
        else:
            print(
                f"advanced task #{task['id']} [{task['energy']}] \"{task['title']}\" "
                f"to step {idx + 1}/{len(steps)}: {steps[idx]}"
            )
        return 0

    if args.command == "done":
        task = mark_done(args.id)
        if task is None:
            print(f"error: task #{args.id} not found", file=sys.stderr)
            return 1
        print(f"marked task #{task['id']} done: {task['title']}")
        return 0

    if args.command == "rest":
        print(rest_reminder(args.minutes))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
