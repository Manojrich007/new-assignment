students = []

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

def add_student():
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Error: Name cannot be empty.")

    while True:
        mark_input = input("Enter mark (0-100): ").strip()
        try:
            mark = float(mark_input)
            if 0 <= mark <= 100:
                break
            else:
                print("Error: Mark must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")

    grade = get_grade(mark)
    mark_val = int(mark) if mark.is_integer() else mark
    students.append({"name": name, "mark": mark_val, "grade": grade})
    print(f"{name} added successfully.\n")

def show_results():
    if not students:
        print("\nNo students added yet.\n")
        return

    print(f"\n{'Name':<10} {'Mark':<6} {'Grade'}")
    marks = []
    for s in students:
        print(f"{s['name']:<10} {s['mark']:<6} {s['grade']}")
        marks.append(s['mark'])

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"\nAverage: {average:.1f}  Highest: {highest}  Lowest: {lowest}\n")

while True:
    print("1. Add student | 2. Show results | 3. Quit")
    choice = input("Choose an option (1/2/3): ").strip().lower()

    if choice in ("1", "add"):
        add_student()
    elif choice in ("2", "show"):
        show_results()
    elif choice in ("3", "quit", "q"):
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.\n")