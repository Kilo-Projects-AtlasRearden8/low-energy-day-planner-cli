"""Tests for low_energy_planner.py

Run offline with:  python3 -m pytest
"""

from __future__ import annotations

import low_energy_planner as lep


def _task(title, energy="medium", created_at="2026-01-01T00:00:00+00:00", done=False, steps=None):
    return {
        "id": 1,
        "title": title,
        "energy": energy,
        "steps": steps or [title],
        "step_index": 0,
        "done": done,
        "created_at": created_at,
    }


def test_sort_puts_low_energy_first():
    tasks = [
        _task("hard task", "high", "2026-01-01T00:00:00+00:00"),
        _task("easy task", "low", "2026-01-01T01:00:00+00:00"),
        _task("mid task", "medium", "2026-01-01T00:30:00+00:00"),
    ]
    ordered = lep.sort_tasks(tasks)
    energies = [t["energy"] for t in ordered]
    assert energies == ["low", "medium", "high"]


def test_sort_keeps_created_at_order_within_same_energy():
    tasks = [
        _task("newer low", "low", "2026-01-01T02:00:00+00:00"),
        _task("older low", "low", "2026-01-01T01:00:00+00:00"),
    ]
    ordered = lep.sort_tasks(tasks)
    assert [t["title"] for t in ordered] == ["older low", "newer low"]


def test_sort_defaults_unknown_energy_to_medium():
    tasks = [
        _task("weird", "banana"),
        _task("low", "low"),
    ]
    ordered = lep.sort_tasks(tasks)
    assert ordered[0]["title"] == "low"


def test_next_returns_first_incomplete_step_low_energy_first():
    tasks = [
        _task("high energy task", "high", steps=["run", "lift"]),
        _task("low energy task", "low", steps=["sit", "breathe"]),
        _task("done low task", "low", steps=["rest"], done=True),
    ]
    step = lep.next_step(tasks)
    assert step is not None
    assert step["task"] == "low energy task"
    assert step["step"] == "sit"


def test_next_returns_none_when_all_done():
    tasks = [_task("done task", "low", done=True)]
    assert lep.next_step(tasks) is None


def test_next_moves_to_next_step():
    tasks = [_task("two step", "low", steps=["first", "second"])]
    step1 = lep.next_step(tasks)
    assert step1["step"] == "first"
    tasks[0]["step_index"] = 1
    step2 = lep.next_step(tasks)
    assert step2["step"] == "second"
    tasks[0]["step_index"] = 2
    assert lep.next_step(tasks) is None


def test_add_and_done(tmp_path, monkeypatch):
    data_file = str(tmp_path / "tasks.json")
    monkeypatch.setattr(lep, "DATA_FILE", data_file)

    created = lep.add_task("Walk dog", "low", ["leash", "walk"], path=data_file)
    assert created["id"] == 1
    assert created["done"] is False
    assert created["steps"] == ["leash", "walk"]

    tasks = lep.load_tasks(path=data_file)
    assert len(tasks) == 1

    marked = lep.mark_done(1, path=data_file)
    assert marked is not None
    assert marked["done"] is True
    assert lep.mark_done(999, path=data_file) is None


def test_add_defaults_steps_to_title(tmp_path):
    data_file = str(tmp_path / "tasks.json")
    created = lep.add_task("Just breathe", "low", path=data_file)
    assert created["steps"] == ["Just breathe"]


def test_add_rejects_bad_energy():
    try:
        lep.add_task("x", "mars", path="nonexistent.json")
    except ValueError:
        return
    raise AssertionError("expected ValueError for bad energy")


def test_rest_reminder_message():
    msg = lep.rest_reminder(5)
    assert "Rest reminder" in msg
    assert "5-minute" in msg


if __name__ == "__main__":
    raise SystemExit("run with pytest")
