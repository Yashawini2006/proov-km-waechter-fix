# fleet_utils.py
# Utility functions for fleet reporting.

MILES_PER_KM = 0.621371


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number with one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a value as a whole-number percentage."""
    return f"{value:.0f}%"


def mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of a list."""
    if not values:
        return 0

    return sum(values) / len(values)


def is_due(pct: float, threshold: float) -> bool:
    """Return whether wear has reached the threshold."""
    return pct >= threshold


def parse_service_date(text: str) -> tuple[int, int, int] | None:
    """Parse a service date in DD.MM.YYYY format."""
    parts = text.split(".")

    if len(parts) != 3:
        return None

    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])

    return year, month, day


def chunk_list(items: list, size: int) -> list[list]:
    """Split a list into chunks of the requested size."""
    chunks = []
    current = []

    for item in items:
        current.append(item)

        if len(current) == size:
            chunks.append(current)
            current = []

    if current:
        chunks.append(current)

    return chunks