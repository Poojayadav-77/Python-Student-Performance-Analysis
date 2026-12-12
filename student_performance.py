
"""
Student Performance Analysis Using Python
"""

students = [
    {"name": "Aarav", "marks": [82, 76, 91]},
    {"name": "Diya", "marks": [95, 88, 92]},
    {"name": "Kabir", "marks": [68, 74, 71]},
    {"name": "Meera", "marks": [86, 90, 84]},
    {"name": "Ishaan", "marks": [72, 80, 77]}
]


def calculate_average(marks):
    return sum(marks) / len(marks)


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "Needs Improvement"


def analyse_students(records):

    class_averages = []

    print("STUDENT PERFORMANCE REPORT")
    print("-" * 40)

    for student in records:

        average = calculate_average(student["marks"])
        class_averages.append(average)

        grade = get_grade(average)

        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("Average:", round(average, 2))
        print("Grade:", grade)
        print("-" * 40)

    top_index = class_averages.index(max(class_averages))
    lowest_index = class_averages.index(min(class_averages))

    print("Class Average:",
          round(sum(class_averages) / len(class_averages), 2))

    print("Top Performer:", records[top_index]["name"])
    print("Lowest Average:", records[lowest_index]["name"])


if __name__ == "__main__":
    analyse_students(students)
