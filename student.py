# ==========================================================
#       STUDENT REPORT CARD MANAGEMENT SYSTEM
#                   STUDENT MODULE
# ==========================================================


# Student Data Store

students = []



# ==========================================================
#              ADD STUDENT FUNCTION
#              (FRONTEND API)
# ==========================================================

def add_student(name, roll, course):


    student = {


        "name": name,

        "roll": str(roll),

        "course": course

    }


    students.append(student)


    return "Student Added Successfully!"





# ==========================================================
#              TERMINAL ADD STUDENT
# ==========================================================

def enter_student():


    print("\n----- Add Student -----")


    name = input("Enter Student Name: ")

    roll = input("Enter Roll Number: ")

    course = input("Enter Course: ")



    result = add_student(

        name,

        roll,

        course

    )


    print(result)





# ==========================================================
#              DISPLAY STUDENT
# ==========================================================

def display_student():


    print("\n----- Student Details -----")


    if len(students) == 0:

        print("No Student Record Found.")

        return



    for student in students:


        print("-------------------------")

        print("Name :", student["name"])

        print("Roll :", student["roll"])

        print("Course :", student["course"])

        print("-------------------------")





# ==========================================================
#              GET STUDENTS
# ==========================================================

def get_students():

    return students





# ==========================================================
#              SEARCH STUDENT
# ==========================================================

def find_student(roll):


    for student in students:


        if str(student["roll"]) == str(roll):

            return student



    return None





# ==========================================================
#              COUNT STUDENTS
# ==========================================================

def total_students():

    return len(students)