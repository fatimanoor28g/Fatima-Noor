from flask import Flask, jsonify, request,render_template


from db import (
    add_student,
    create_table,
    delete_student,
    get_all_students,
    get_student,
    update_student,
)


app = Flask(__name__)
create_table()


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/test")
def home():
    return jsonify({"message": "Student API is running"}), 200


@app.post("/students")
def create_student_api():
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "name and email are required"}), 400

    student_id = add_student(data["name"], data["email"])
    return jsonify(get_student(student_id)), 201


@app.get("/students")
def get_students_api():
    return jsonify(get_all_students()), 200


@app.get("/students/<int:student_id>")
def get_student_api(student_id):
    student = get_student(student_id)

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student), 200


@app.put("/students/<int:student_id>")
def update_student_api(student_id):
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "name and email are required"}), 400

    updated = update_student(student_id, data["name"], data["email"])

    if not updated:
        return jsonify({"error": "student not found"}), 404

    return jsonify(get_student(student_id)), 200


@app.delete("/students/<int:student_id>")
def delete_student_api(student_id):
    deleted = delete_student(student_id)

    if not deleted:
        return jsonify({"error": "student not found"}), 404

    return jsonify({"message": "student deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)