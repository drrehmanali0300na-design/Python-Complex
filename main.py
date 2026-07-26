# ==========================================================
#       STUDENT REPORT CARD MANAGEMENT SYSTEM
#                   MAIN PROGRAM
# ==========================================================


import student

import marks

import report



# Main Loop

while True:


    print("\n===================================")

    print(" STUDENT REPORT CARD MANAGEMENT ")

    print("===================================")


    print("1. Add Student")

    print("2. Enter Marks")

    print("3. Show Report Card")

    print("4. Exit")


    choice = input("\nEnter Your Choice: ")



    
    # Add Student
    

    if choice == "1":


        student.add_student()



    
    # Enter Marks
    

    elif choice == "2":


        marks.enter_marks()



   
    # Show Report Card
    
    elif choice == "3":


        roll = input("Enter Student Roll Number: ")



        student_data = student.find_student(roll)



        mark_data = None



        for item in marks.get_marks():


            if item["roll"] == roll:

                mark_data = item



        if student_data and mark_data:


            total = marks.calculate_total(mark_data)


            percentage = marks.calculate_percentage(total)


            grade = marks.assign_grade(percentage)



            report.print_report(

                student_data,

                mark_data,

                total,

                percentage,

                grade

            )



        else:


            print("\nRecord Not Found!")




    
    # Exit
    

    elif choice == "4":


        print("\nProgram Closed. Thank You!")

        break



    else:


        print("\nInvalid Choice! Try Again.")