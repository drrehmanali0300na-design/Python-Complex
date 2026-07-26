# ==========================================================
#       STUDENT REPORT CARD MANAGEMENT SYSTEM
#                   MARKS MODULE
# ==========================================================


# Marks Storage

marks_data = []




#              FRONTEND / API MARKS FUNCTION

def add_marks(roll, subjects):


    marks = {


        "roll": str(roll),

        "english": int(subjects["English"]),

        "math": int(subjects["Mathematics"]),

        "computer": int(subjects["Computer"]),

        "physics": int(subjects["Physics"]),

        "chemistry": int(subjects["Chemistry"])

    }


    marks_data.append(marks)


    return "Marks Added Successfully!"





#              TERMINAL MARKS FUNCTION


def enter_marks():


    print("\n----- Enter Student Marks -----")


    roll = input("Enter Student Roll Number: ")


    print("\nEnter Marks of 5 Subjects")


    english = int(input("English Marks: "))

    math = int(input("Mathematics Marks: "))

    computer = int(input("Computer Marks: "))

    physics = int(input("Physics Marks: "))

    chemistry = int(input("Chemistry Marks: "))



    marks = {


        "roll": roll,

        "english": english,

        "math": math,

        "computer": computer,

        "physics": physics,

        "chemistry": chemistry

    }



    marks_data.append(marks)



    print("\nMarks Added Successfully!")






#              CALCULATE TOTAL FUNCTION

def calculate_total(marks):


    total = (

        marks["english"] +

        marks["math"] +

        marks["computer"] +

        marks["physics"] +

        marks["chemistry"]

    )


    return total






#              CALCULATE PERCENTAGE FUNCTION

def calculate_percentage(total):


    percentage = (total / 500) * 100


    return percentage






#              ASSIGN GRADE FUNCTION


def assign_grade(percentage):


    if percentage >= 90:

        return "A+"


    elif percentage >= 80:

        return "A"


    elif percentage >= 70:

        return "B"


    elif percentage >= 60:

        return "C"


    else:

        return "Fail"






#              GET MARKS FUNCTION

def get_marks():


    return marks_data