def calculate_average(midterm, final):
    return (midterm * 0.4) + (final * 0.6)


def letter_grade(average):
    if average >= 90:
        return "AA"
    elif average >= 80:
        return "BA"
    elif average >= 70:
        return "BB"
    elif average >= 60:
        return "CB"
    elif average >= 50:
        return "CC"
    else:
        return "FF"


def get_score(name):
    while True:
        try:
            score = float(input(f"Enter {name} score (0-100): "))
            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("=== Student Grade Calculator ===")

    midterm = get_score("midterm")
    final = get_score("final")

    average = calculate_average(midterm, final)
    grade = letter_grade(average)

    print("\n--- Result ---")
    print(f"Average: {average:.2f}")
    print(f"Letter Grade: {grade}")


if __name__ == "__main__":
    main()