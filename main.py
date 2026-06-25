students = []


# -------------------- Load Students --------------------
def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                roll, name, course = line.split(",")

                student = {
                    "roll": roll,
                    "name": name,
                    "course": course
                }

                students.append(student)

    except FileNotFoundError:
        pass


# -------------------- Save Students --------------------
def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(f"{student['roll']},{student['name']},{student['course']}\n")


# -------------------- Add Student --------------------
def add_student():

    roll = input("Enter Roll Number: ")

    # Check duplicate roll number
    for student in students:
        if student["roll"] == roll:
            print("Roll Number Already Exists!")
            return

    name = input("Enter Name: ")
    course = input("Enter Course: ")

    student = {
        "roll": roll,
        "name": name,
        "course": course
    }

    students.append(student)

    save_students()

    print("Student Added Successfully!")


# -------------------- View Students --------------------
def view_students():

    if not students:
        print("No students found.")
        return

    print("\n===== Student List =====")

    for student in students:
        print("-------------------------")
        print("Roll   :", student["roll"])
        print("Name   :", student["name"])
        print("Course :", student["course"])


# -------------------- Search Student --------------------
def search_student():

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found")
            print("-------------------------")
            print("Roll   :", student["roll"])
            print("Name   :", student["name"])
            print("Course :", student["course"])
            return

    print("Student Not Found")


# -------------------- Delete Student --------------------
def delete_student():

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)

            save_students()

            print("Student Deleted Successfully!")
            return

    print("Student Not Found")


# -------------------- Main Program --------------------

load_students()

while True:

    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")