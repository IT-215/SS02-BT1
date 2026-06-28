from fastapi import FastAPI

app = FastAPI()

student_database = {
    1: {"email": "khoa@gmail.com", "age": 18},
    2: {"email": "khang@gmail.com", "age": 18}
}

@app.get("/students")
def get_students():
    return list(student_database.values())