"""Sample script for testing Gemini Web GitHub repository import."""


def moving_average(values: list[float], window: int) -> list[float]:
    """Compute a simple moving average over a non-empty list of numbers."""
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(values):
        return []

    result: list[float] = []
    running_sum = sum(values[:window])
    result.append(running_sum / window)

    for idx in range(window, len(values)):
        running_sum += values[idx] - values[idx - window]
        result.append(running_sum / window)
    return result


if __name__ == "__main__":
    sample = [10.0, 12.0, 14.0, 18.0, 20.0]
    print("3-point moving average:", moving_average(sample, 3))
