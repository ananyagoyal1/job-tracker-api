from fastapi import FastAPI

app = FastAPI()
applications = [
    {"id": 1, "company": "Infosys", "role": "Associate Software Engineer", "status": "applied"},
    {"id": 2, "company": "Metacube", "role": "Python Developer", "status": "interview"},
]
@app.get("/")
def home():
    return {"message": "Job Tracker API is running"}
    
@app.get("/applications")
def get_applications():
    return applications