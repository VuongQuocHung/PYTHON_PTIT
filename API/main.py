from fastapi import FastAPI
from routers import students

app = FastAPI()
app.include_router(students)

@app.get("/")
def root():
    return {"message": "Wellcom to API"}
