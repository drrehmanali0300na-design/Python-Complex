# ==========================================================
#                 IMPORT MODULES
# ==========================================================

from flask import Flask, render_template, request, jsonify
import csv
import os


# ==========================================================
#                 FLASK APP
# ==========================================================

app = Flask(__name__)


# ==========================================================
#                 CSV FILE
# ==========================================================

CSV_FILE = "students.csv"


# ==========================================================
#           CREATE CSV FILE IF NOT EXISTS
# ==========================================================

if not os.path.exists(CSV_FILE):

    with open(CSV_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Student Name",
            "Roll Number",
            "Course",
            "Marks",
            "Grade"
        ])


# ==========================================================
#               CALCULATE GRADE
# ==========================================================

def calculate_grade(marks):

    if marks >= 90:
        return "A+"

    elif marks >= 80:
        return "A"

    elif marks >= 70:
        return "B"

    elif marks >= 60:
        return "C"

    elif marks >= 50:
        return "D"

    else:
        return "Fail"


# ==========================================================
#               SAVE STUDENT
# ==========================================================

def save_student(student):

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(student)


# ==========================================================
#               LOAD STUDENTS
# ==========================================================

def load_students():

    students = []

    try:

        with open(CSV_FILE, "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                students.append(row)

    except FileNotFoundError:

        pass

    return students


# ==========================================================
#                   HOME PAGE
# ==========================================================

@app.route("/")

def home():

    return render_template("assignment.html")
    # ==========================================================
#                   ADD STUDENT API
# ==========================================================

@app.route("/add_student", methods=["POST"])

def add_student():

    try:

        data = request.get_json()

        name = data.get("studentName", "").strip()

        roll = data.get("rollNumber", "").strip()

        course = data.get("course", "").strip()

        marks = float(data.get("marks"))


        # ==========================
        # Validation
        # ==========================

        if name == "" or roll == "" or course == "":

            return jsonify({

                "success": False,

                "message": "All fields are required."

            })


        if marks < 0 or marks > 100:

            return jsonify({

                "success": False,

                "message": "Marks must be between 0 and 100."

            })


        # ==========================
        # Duplicate Roll Number
        # ==========================

        students = load_students()

        for student in students:

            if student["Roll Number"] == roll:

                return jsonify({

                    "success": False,

                    "message": "Roll Number already exists."

                })


        # ==========================
        # Grade
        # ==========================

        grade = calculate_grade(marks)


        # ==========================
        # Save Student
        # ==========================

        save_student([

            name,

            roll,

            course,

            marks,

            grade

        ])


        return jsonify({

            "success": True,

            "message": "Student added successfully."

        })


    except ValueError:

        return jsonify({

            "success": False,

            "message": "Invalid marks."

        })


    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        })


# ==========================================================
#                   GET ALL STUDENTS
# ==========================================================

@app.route("/students", methods=["GET"])

def get_students():

    return jsonify(load_students())
# ==========================================================
#               UPDATE STUDENT
# ==========================================================

@app.route("/update_student", methods=["POST"])

def update_student():

    try:

        data = request.get_json()

        roll = data.get("rollNumber")

        name = data.get("studentName")

        course = data.get("course")

        marks = float(data.get("marks"))

        grade = calculate_grade(marks)

        students = load_students()

        updated = False

        with open(CSV_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student Name",
                "Roll Number",
                "Course",
                "Marks",
                "Grade"
            ])

            for student in students:

                if student["Roll Number"] == roll:

                    writer.writerow([
                        name,
                        roll,
                        course,
                        marks,
                        grade
                    ])

                    updated = True

                else:

                    writer.writerow([
                        student["Student Name"],
                        student["Roll Number"],
                        student["Course"],
                        student["Marks"],
                        student["Grade"]
                    ])

        if updated:

            return jsonify({

                "success": True,

                "message": "Student updated successfully."

            })

        return jsonify({

            "success": False,

            "message": "Student not found."

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        })


# ==========================================================
#               DELETE STUDENT
# ==========================================================

@app.route("/delete_student/<roll>", methods=["DELETE"])

def delete_student(roll):

    try:

        students = load_students()

        deleted = False

        with open(CSV_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student Name",
                "Roll Number",
                "Course",
                "Marks",
                "Grade"
            ])

            for student in students:

                if student["Roll Number"] == roll:

                    deleted = True

                    continue

                writer.writerow([
                    student["Student Name"],
                    student["Roll Number"],
                    student["Course"],
                    student["Marks"],
                    student["Grade"]
                ])

        if deleted:

            return jsonify({

                "success": True,

                "message": "Student deleted successfully."

            })

        return jsonify({

            "success": False,

            "message": "Student not found."

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        })


# ==========================================================
#               SEARCH STUDENT
# ==========================================================

@app.route("/search/<keyword>", methods=["GET"])

def search_student(keyword):

    keyword = keyword.lower()

    students = load_students()

    result = []

    for student in students:

        if (
            keyword in student["Student Name"].lower()
            or keyword in student["Roll Number"].lower()
            or keyword in student["Course"].lower()
        ):

            result.append(student)

    return jsonify(result)


# ==========================================================
#               RUN APPLICATION
# ==========================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )