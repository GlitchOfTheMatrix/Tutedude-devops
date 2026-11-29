grades = {}

while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Print all grades")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Student name: ")
        if name in grades:
            print("Student already exists. Use update instead.")
        else:
            grades[name] = input("Grade: ")
            print("Student added.")
    elif choice == "2":
        name = input("Student name: ")
        if name in grades:
            grades[name] = input("New grade: ")
            print("Grade updated.")
        else:
            print("Student not found.")
    elif choice == "3":
        if len(grades) == 0:
            print("No students yet.")
        else:
            for name, grade in grades.items():
                print(name, ":", grade)
    elif choice == "4":
        break
    else:
        print("Invalid option.")
