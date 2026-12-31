"""MedLab Sleep Cycle Planner - educational only, not medical advice."""
from datetime import datetime, timedelta

CYCLE_MINUTES = 90
FALL_ASLEEP_MINUTES = 15


def _fmt(dt: datetime) -> str:
    return dt.strftime("%I:%M %p").lstrip("0")


def bedtimes_for_wake(wake: datetime, cycles: tuple[int, ...] = (6, 5, 4)) -> list[dict]:
    """Suggest bedtimes so waking lands at the end of a full cycle."""
    result = []
    for count in cycles:
        sleep_needed = count * CYCLE_MINUTES + FALL_ASLEEP_MINUTES
        bedtime = wake - timedelta(minutes=sleep_needed)
        result.append({"cycles": count, "hours": count * 1.5, "bedtime": _fmt(bedtime)})
    return result


def wake_times_for_bed(bed: datetime, cycles: tuple[int, ...] = (4, 5, 6)) -> list[dict]:
    result = []
    for count in cycles:
        wake = bed + timedelta(minutes=count * CYCLE_MINUTES + FALL_ASLEEP_MINUTES)
        result.append({"cycles": count, "hours": count * 1.5, "wake_time": _fmt(wake)})
    return result


def sleep_duration_hours(bed: datetime, wake: datetime) -> float:
    delta = wake - bed
    if delta.total_seconds() <= 0:
        delta += timedelta(days=1)
    return round(delta.total_seconds() / 3600, 2)


def weekly_summary(nightly_hours: list[float]) -> dict:
    if not nightly_hours:
        raise ValueError("need at least one night")
    avg = sum(nightly_hours) / len(nightly_hours)
    short = sum(1 for h in nightly_hours if h < 7)
    return {"nights": len(nightly_hours), "average_hours": round(avg, 2),
            "total_hours": round(sum(nightly_hours), 1), "short_nights_under_7h": short,
            "best_night": max(nightly_hours), "worst_night": min(nightly_hours)}


def consistency_score(bedtime_minutes: list[int]) -> float:
    """Higher when bedtimes (minutes from midnight) are close together."""
    if len(bedtime_minutes) < 2:
        return 100.0
    mean = sum(bedtime_minutes) / len(bedtime_minutes)
    spread = sum(abs(x - mean) for x in bedtime_minutes) / len(bedtime_minutes)
    return round(max(0.0, 100 - spread), 1)


def demo() -> None:
    wake = datetime(2026, 1, 5, 6, 30)
    print("MedLab Sleep Cycle Planner (educational only)")
    print(f"To wake at {_fmt(wake)}, consider bedtimes:")
    for item in bedtimes_for_wake(wake):
        print(f"  {item['bedtime']} -> {item['cycles']} cycles ({item['hours']}h)")
    bed = datetime(2026, 1, 5, 22, 45)
    print(f"If in bed at {_fmt(bed)}, wake options:", wake_times_for_bed(bed))
    print("Weekly:", weekly_summary([7.5, 6.8, 8.0, 7.2, 6.5, 8.5, 7.8]))
    print("Consistency score:", consistency_score([1350, 1380, 1365, 1420, 1355]))


if __name__ == "__main__":
    demo()
