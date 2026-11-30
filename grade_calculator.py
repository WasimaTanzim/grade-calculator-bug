"""
Grade calculator: averages a student's scores and returns a letter grade.
"""


def average(scores):
    """Return the average of a list of scores."""
    if not scores:
        raise ValueError("scores cannot be empty")

    total = 0
    for score in scores:
        total += score
    return total / len(scores)


def letter_grade(avg):
    """Convert an average score into a letter grade."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


if __name__ == "__main__":
    scores = [85, 90, 78, 92]
    avg = average(scores)
    print(f"Scores: {scores}")
    print(f"Average: {avg:.2f}")
    print(f"Letter grade: {letter_grade(avg)}")