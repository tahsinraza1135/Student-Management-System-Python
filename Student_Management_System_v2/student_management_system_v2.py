def find_sum(numbers):
    total=0
    for num in numbers:
        total=total+num
    return total

def average(numbers):
    total=0
    avg=0
    for num in numbers:
        total += num
    avg = total/len(numbers)
    return avg


def find_max(numbers):
    max_num=numbers[0]
    for num in numbers:
     if max_num<num:
        max_num=num
    return max_num

def find_min(numbers):
    min_num=numbers[0]
    for num in numbers:
        if min_num>num:
            min_num=num
    return min_num

def count_passed(numbers):
    count = 0
    for num in numbers:
        if num >= 40:
            count += 1
    return count

def count_failed(numbers):
    count = 0
    for num in numbers:
        if num < 40:
            count += 1
    return count

def input_marks():
    marks=[]
    num_students=int(input("How many students? "))
    for i in range(num_students):
        student_mark=int(input(f"Enter marks{i+1}: "))
        marks.append(student_mark)
    return marks

def input_students():
    students={}
    num_students=int(input("How many students?:  "))
    for i in range(num_students):
        stud_name=input("Enter name: ")
        stud_mark=int(input("Enter marks: "))
        students[stud_name]=stud_mark
    return students

def search_students(students):
    name = input("Enter student name: ")
    if name in students:
        print(f"{name} scored {students[name]}")
    else:
        print("Student not found")
    

def top_student(students):
    first_name, first_mark = next(iter(students.items()))
    topper_name = first_name
    topper_mark = first_mark
    for name, mark in students.items():
        if mark > topper_mark:
            topper_mark = mark
            topper_name = name
    return topper_name, topper_mark


def passed_students(students):
    for name, mark in students.items():
        if mark >= 40:
            print(f"{name} passed with {mark}")


def failed_students(students):
    for name, mark in students.items():
        if mark < 40:
            print(f"{name} failed with {mark}")


def update_marks(students):
    name = input("Enter student name: ")
    if name in students:
        new_mark = int(input("Enter marks: "))
        students[name] = new_mark
        print("Marks updated sucessfully.")
    else:
        print("Student not found.")


def delete_student(students):
    name = input("Enter name : ")
    if name in students:
        del students[name]
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def add_student(students):
    name = input("Enter name: ")
    mark = int(input("Enter marks: "))
    if name in students:
        print("Student  Already Exists")
    else:
        students[name] = mark
        print("Student Added.")


def load_students():
    students={}
    file = open("students.txt", "r")
    lines = file.readlines()
    for line in lines:
        name, mark = line.strip().split(',')
        mark = int(mark)
        students[name]=mark
    file.close()
    return students


def save_students(students):
    file = open("students.txt", "w")

    for name, mark in students.items():
        file.write(f"{name},{mark}\n")

    file.close()



students = load_students()
marks=list(students.values())

while True:
    print("==== Student Marks Analyzer===")
    print("1. Show Total")
    print("2. Show Average")    
    print("3. Show Highest")
    print("4. Show Lowest")
    print("5. Count Passed Students")
    print("6. Count Failed Students")
    print("7. Show Topper Name")
    print("8. Show Failed students")
    print("9. Search Students")
    print("10. Show Passed Students")
    print("11. Update Marks")
    print("12. Delete Student")
    print("13. Add Students")
    print("14. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        print(find_sum(marks))
    elif choice == 2:
        print(average(marks))
    elif choice == 3:
        print(find_max(marks))
    elif choice == 4:
        print(find_min(marks))
    elif choice == 5:
        print(count_passed(marks))
    elif choice == 6:
        print(count_failed(marks))
    elif choice == 7:
        name, mark = top_student(students)
        print(f"Topper: {name} ({mark})")
    elif choice == 8:
        failed_students(students)
    elif choice == 9:
        search_students(students)
    elif choice == 10:
        passed_students(students)
    elif choice == 11:
        update_marks(students)
        marks = list(students.values())
    elif choice == 12:
        delete_student(students)
        marks = list(students.values())
    elif choice == 13:
        add_student(students)
        marks = list(students.values())
    elif choice == 14:
        print(students)
        save_students(students)
        print("Thank you for using")
        break