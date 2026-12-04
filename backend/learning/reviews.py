"""Spaced-repetition scheduler: intervals 1d -> 3d -> 7d -> 14d -> 30d.

Pure functions (no database) so the logic is unit-testable on its own.
Grading mirrors the v2 player card (Again / Hard / Good / Easy).
"""
from datetime import timedelta

REVIEW_INTERVALS_DAYS = [1, 3, 7, 14, 30]


def next_ease_step(current_step: int, grade: str) -> int:
    """Return the new interval index after a grade."""
    last = len(REVIEW_INTERVALS_DAYS) - 1
    if grade == "again":
        return 0
    if grade == "hard":
        return current_step  # repeat at the same interval
    if grade == "good":
        return min(current_step + 1, last)
    if grade == "easy":
        return min(current_step + 2, last)
    raise ValueError(f"Unknown grade: {grade!r}")


def next_due_at(now, current_step: int, grade: str):
    """Return the datetime a card is next due after being graded."""
    step = next_ease_step(current_step, grade)
    return now + timedelta(days=REVIEW_INTERVALS_DAYS[step]), step
