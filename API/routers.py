from fastapi import APIRouter
students = APIRouter(prefix = "/students", tags=['Students'])
@students.get("/")
def get_students():
    return ["Vuong", "Quoc Hung"]