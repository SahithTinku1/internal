from flask import Flask, request, jsonify

app = Flask(__name__)

# Data Structure (Dictionary → acts like DB)
employees = {
    1: {"employeeName": "John", "salary": 50000},
    2: {"employeeName": "Alice", "salary": 60000},
}

# CREATE
@app.post("/employees/<int:emp_id>")
def create_employee(emp_id):
    if emp_id in employees:
        return {"error": "Employee already exists"}, 400

    data = request.json
    employees[emp_id] = data
    return {"message": "Employee created", "data": employees[emp_id]}, 201


# READ ALL
@app.get("/employees")
def get_all():
    return employees


# READ ONE
@app.get("/employees/<int:emp_id>")
def get_one(emp_id):
    if emp_id not in employees:
        return {"error": "Not found"}, 404
    return employees[emp_id]


# UPDATE
@app.put("/employees/<int:emp_id>")
def update_employee(emp_id):
    if emp_id not in employees:
        return {"error": "Not found"}, 404

    data = request.json
    employees[emp_id].update(data)
    return {"message": "Updated", "data": employees[emp_id]}


# DELETE
@app.delete("/employees/<int:emp_id>")
def delete_employee(emp_id):
    if emp_id not in employees:
        return {"error": "Not found"}, 404

    del employees[emp_id]
    return {"message": "Employee deleted"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
