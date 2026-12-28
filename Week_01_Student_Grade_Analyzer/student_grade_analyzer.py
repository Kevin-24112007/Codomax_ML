
def get_student_details():
    student_name = input("Enter student name: ").strip()
    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects <= 0:
                print("Number of subjects must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    subjects = []
    for i in range(num_subjects):
        subject_name = input(f"Enter subject {i + 1} name: ").strip()
        while True:
            try:
                marks = float(input(f"Enter marks for {subject_name}: "))
                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100.")
                    continue
                break
            except ValueError:
                print("Please enter valid numeric marks.")

        subjects.append({"subject": subject_name, "marks": marks})

    return student_name, subjects


def calculate_performance(subjects):
    """Calculate total marks, average, grade, and pass/fail status."""

    total_marks = 0
    failed_subjects = []

    for subject in subjects:
        total_marks += subject["marks"]
        if subject["marks"] < 35:
            failed_subjects.append(subject["subject"])

    average_marks = total_marks / len(subjects)
    if average_marks >= 90:
        grade = "A+"
    elif average_marks >= 80:
        grade = "A"
    elif average_marks >= 70:
        grade = "B"
    elif average_marks >= 60:
        grade = "C"
    elif average_marks >= 50:
        grade = "D"
    else:
        grade = "F"

    if len(failed_subjects) == 0 and average_marks >= 35:
        result = "PASS"
    else:
        result = "FAIL"

    return total_marks, average_marks, grade, result, failed_subjects


def display_report(student_name, subjects, total, average, grade, result, failed_subjects):
    """Display the student's academic performance report."""

    print("       STUDENT PERFORMANCE REPORT\n")

    print(f"\nStudent Name : {student_name}\n")

    for subject in subjects:
        print(f"{subject['subject']:<20} {subject['marks']:>7.2f}")

    print(f"Total Marks : {total:.2f}")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")
    print(f"Result      : {result}")

    if failed_subjects:
        print("Failed Subjects:", ", ".join(failed_subjects))


def main():
    student_name, subjects = get_student_details()

    total, average, grade, result, failed_subjects = calculate_performance(subjects)

    display_report(
        student_name,
        subjects,
        total,
        average,
        grade,
        result,
        failed_subjects
    )


if __name__ == "__main__":
    main()
