# Task 1: Grade Checker
# Takes a score as input and prints the grade using if / else.

score_text = input("Enter your score (0-100): ")

if score_text.replace(".", "", 1).isdigit():
    score = float(score_text)

    if score > 100:
        print("Invalid score! Please enter a number between 0 and 100.")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
else:
    print("Invalid input! Please enter a number.")
