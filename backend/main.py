from fastapi import FastAPI
from database import engine, SessionLocal, Base
from models import StudentDB
from schemas import Student


app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.get("/")
def home():
    return {"message":"hi"}


@app.post("/students")
def create_student(student:Student):
    db = SessionLocal()
    new_student = StudentDB(
        name= student.name,
        age= student.age,
        
    )

    db.add(new_student)

    db.commit()

    return {"message" : "Student Added"}


@app.get("/students")
def get_students():
    db = SessionLocal()
    student = db.query(StudentDB).all()

    return student

@app.put("/student/{id}")
def update_student(id:int, student:Student):
    db = SessionLocal()

    std_data = db.query(StudentDB).filter(StudentDB.id == id).first()

    std_data.name = student.name
    std_data.age = student.age

    db.commit()

    return{
        "message":"update data!!!!!"
    }

@app.delete("/student/{id}")
def delete_student(id:int, student:Student):
    db = SessionLocal()

    data = db.query(StudentDB).first()

    db.delete(data)
    db.commit()

    return {
        "message": "deleted data!"
    }