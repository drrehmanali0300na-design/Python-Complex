# =====================================
# STUDENT REPORT CARD SYSTEM API
# MASTER.PY
# =====================================


from flask import Flask, request, jsonify
from flask_cors import CORS


from student import add_student, get_students
from marks import add_marks
from report import get_report



app = Flask(__name__)

CORS(app)




# HOME

@app.route("/")
def home():

    return jsonify({
        "message": "Student Report Card API Running Successfully"
    })



# =====================================
# ADD STUDENT
# =====================================

# @app.route("/add_student", methods=["POST"])
# def create_student():

#     try:

#         data = request.get_json()


#         result = add_student(

#             data["name"],

#             data["roll"],

#             data["course"]

#         )


#         return jsonify({

#             "status":"success",

#             "message":result

#         })


#     except Exception as e:

#         return jsonify({

#             "status":"error",

#             "message":str(e)

#         })


@app.route("/add_student", methods=["POST"])
def create_student():

    try:

        data = request.get_json()

        print("DATA FROM FRONTEND:")
        print(data)


        result = add_student(

            data["name"],
            data["roll"],
            data["course"]

        )


        print("CURRENT STUDENTS:")
        print(get_students())


        return jsonify({

            "status":"success",
            "message":result

        })


    except Exception as e:

        return jsonify({

            "status":"error",
            "message":str(e)

        })


# =====================================
# ADD MARKS
# =====================================

@app.route("/add_marks", methods=["POST"])
def create_marks():

    try:

        data = request.get_json()


        subjects = {

            "English": data["english"],

            "Mathematics": data["math"],

            "Computer": data["computer"],

            "Physics": data["physics"],

            "Chemistry": data["chemistry"]

        }



        result = add_marks(

            data["roll"],

            subjects

        )



        return jsonify({

            "status":"success",

            "message":result

        })



    except Exception as e:

        return jsonify({

            "status":"error",

            "message":str(e)

        })





# =====================================
# REPORT CARD
# =====================================

@app.route("/report/<roll>")
def student_report(roll):

    try:

        result = get_report(roll)


        return jsonify({

            "status":"success",

            "data":result

        })


    except Exception as e:


        return jsonify({

            "status":"error",

            "message":str(e)

        })





# =====================================
# START SERVER
# =====================================

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )