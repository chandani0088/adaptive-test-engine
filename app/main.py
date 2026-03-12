from fastapi import FastAPI
from app.database import sessions_collection
from app.adaptive import update_ability, get_next_question
from app.database import sessions_collection, questions_collection

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Adaptive Test Engine Running"}

@app.post("/start-test")

def start_test(user_id:str):

    session = {
        "user_id": user_id,
        "ability_score":0.5,
        "answers":[]
    }

    sessions_collection.insert_one(session)

    question = get_next_question(0.5)

    return question

@app.post("/submit-answer")

def submit_answer(user_id:str, question_id:str, answer:str):

    session = sessions_collection.find_one({"user_id":user_id})

    ability = session["ability_score"]

    question = questions_collection.find_one({"_id":question_id})

    correct = answer == question["correct_answer"]

    new_ability = update_ability(ability, correct)

    sessions_collection.update_one(
        {"user_id":user_id},
        {"$set":{"ability_score":new_ability}}
    )

    next_question = get_next_question(new_ability)

    return next_question