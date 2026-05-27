students = []

def sort_key(student):
    return (
        student["name"].lower(),
        int(student["marks"]),
        int(student["id"])
    )

def add_student():
    student_id = input("Enter Student Id: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter the Student Course: ")
    marks = input("Enter Marks of the student: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }
    students.append(student)
    students.sort(key=sort_key)
    print("Student added Successfully!")

add_student()

def view_students():
    if len(students)==0:
        print("No Students Found!")
        return
    for student in students:
        print(f"ID: {student['id']})\nName: {student['name']}\nAge: {student['age']}\nCourse: {student['course']}\nMarks: {student['marks']}\n")

view_students()

def search_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    found=False
    for student in students:
        if student['id']==student_id and student['name'].lower()== name.lower():
            print(f"ID: {student['id']})\nName: {student['name']}\nAge: {student['age']}\nCourse: {student['course']}\nMarks: {student['marks']}\n")
            found=True
            break

        else:
            print("Student Not Found!")

#search_student()

def update_student():
    student_id = input("Enter student ID to update: ")
    for student in students:
        if student['id']==student_id:
            print("What do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Course")
            print("4. Marks")
            choice = input("Enter your choice: ")
            if choice == '1':
                new_name = input("Enter new name: ")
                student['name'] = new_name
                print("Name updated successfully!")
            elif choice == '2':
                new_age = input("Enter new age: ")
                student['age'] = new_age
                print("Age updated successfully!")
            elif choice == '3':
                new_course = input("Enter new course: ")
                student['course'] = new_course
                print("Course updated successfully!")
            elif choice == '4':
                new_marks = input("Enter new marks: ")
                student['marks'] = new_marks
                print("Marks updated successfully!")
            else:
                print("Invalid choice!")

        else:
            print("Student Not Found!")

update_student()

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    for student in students:
        if student['id']==student_id:
            students.remove(student)
            print("Student deleted successfully!")
        else:
            print("Student Not Found!")

delete_student()

