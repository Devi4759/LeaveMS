from fastapi import FastAPI
from pymongo import MongoClient
import json

app = FastAPI()

client = MongoClient("mongodb://localhost:27017/")
db = client["resume_db"]
collection = db["resumes"]

@app.post("/upload/")
def upload_json():
    with open("sample.json") as f:
        data = json.load(f)

    # Replace if resume with same name exists, otherwise insert
    result = collection.replace_one({"name": data["name"]}, data, upsert=True)
    return {"message": "Resume uploaded/updated"}

@app.get("/resumes/")
def get_all_resumes():
    resumes = list(collection.find({}, {"_id": 0}))
    return {"resumes": resumes}

@app.get("/resume/{name}")
def get_resume_by_name(name: str):
    resume = collection.find_one({"name": name}, {"_id": 0})
    if resume:
        return {"resume": resume}
    else:
        return {"message": "Resume not found"}

@app.get("/resumes/skill/{skill}")
def get_resumes_by_skill(skill: str):
    resumes = list(collection.find({"skills": skill}, {"_id": 0}))
    if resumes:
        return {"resumes": resumes}
    else:
        return {"message": f"No resumes found with the skill {skill}"}
