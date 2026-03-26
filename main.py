from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def is_safe(reports: list[int]) -> bool:
    increasing: bool = True
    decreasing: bool = True

    for a, b in zip(reports, reports[1:]):
        diff: int = b - a

        if diff < 1 or diff > 3:
            increasing = False
        if diff > -1 or diff < -3:
            decreasing = False

    return increasing or decreasing


def is_safe_dampened(reports: list[int]) -> bool:
    # If it's already safe without removing any level, it's valid
    if is_safe(reports):
        return True

    # Otherwise, try removing one level at a time and check if the remainder is safe
    for i in range(len(reports)):
        # Create a new list without the element at index i
        modified_levels = reports[:i] + reports[i + 1:]

        if is_safe(modified_levels):
            return True

    return False


def main() -> None:
    lines: list[str] = INPUT_FILE.read_text().splitlines()
    reports = []
    for line in lines:
        if line.strip():  # Ignore any empty lines
            # Convert space-separated strings into a list of integers
            levels = list(map(int, line.strip().split()))
            reports.append(levels)

    # part 1 - count reports that are already safe
    safe_report_count: int = sum(is_safe(r) for r in reports)
    print(f"Part 1: {safe_report_count}")

    # part 2 - count reports that are safe after removing one level
    safe_dampened_report_count: int = sum(1 for report in reports if is_safe_dampened(report))
    print(f"Part 2: {safe_dampened_report_count}")


if __name__ == "__main__":
    main()
