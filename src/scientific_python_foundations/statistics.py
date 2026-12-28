def arithmetic_mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("Input values must not be empty.")

    return sum(values) / len(values)


def sample_variance(values: list[float]) -> float:
    """Calculate the sample variance of a list of observations."""
    if len(values) < 2:
        raise ValueError("At least two observations are required.")

    mean = arithmetic_mean(values)

    return sum((value - mean) ** 2 for value in values) / (len(values) - 1)
