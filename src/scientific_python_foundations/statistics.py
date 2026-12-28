def arithmetic_mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("Input values must not be empty.")

    return sum(values) / len(values)
