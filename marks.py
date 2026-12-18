import math


def calculate_class_average(students: dict[str, float]) -> float:
    """Return the arithmetic mean of all student marks, or 0.0 if empty."""
    if not students:
        return 0.0
    return sum(students.values()) / len(students)


def prompt_mark(student_name: str) -> float:
    """Prompt until the user enters a valid non-negative finite number."""
    while True:
        raw_mark = input(f"Enter marks for {student_name}: ").strip()
        try:
            mark = float(raw_mark)
        except ValueError:
            print("Invalid input. Please enter a numeric mark.")
            continue

        if not math.isfinite(mark) or mark < 0:
            print("Invalid mark. Please enter a non-negative number.")
            continue

        return mark


def collect_student_marks() -> dict[str, float]:
    """Interactively collect student names and marks into a dictionary."""
    students: dict[str, float] = {}

    while True:
        name = input("Enter student name (or press Enter to finish): ").strip()
        if not name:
            break

        mark = prompt_mark(name)
        if name in students:
            print(f"Updated marks for {name}.")
        students[name] = mark

    return students


def display_results(students: dict[str, float]) -> None:
    """Print stored student marks and the overall class average."""
    if not students:
        print("\nNo student marks were entered.")
        return

    name_width = max(len("Student"), *(len(name) for name in students))
    print("\n--- Student Marks ---")
    print(f"{'Student':<{name_width}}  {'Marks':>8}")
    print("-" * (name_width + 10))
    for name, mark in students.items():
        print(f"{name:<{name_width}}  {mark:>8.2f}")

    average = calculate_class_average(students)
    print("-" * (name_width + 10))
    print(f"Total Students: {len(students)}")
    print(f"Class Average : {average:.2f}")


def main() -> None:
    try:
        students = collect_student_marks()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        return

    display_results(students)


if __name__ == "__main__":
    main()
