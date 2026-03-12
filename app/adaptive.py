import math
from app.database import questions_collection

def irt_probability(theta, difficulty):
    return 1 / (1 + math.exp(-(theta - difficulty)))


def update_ability(theta, difficulty, correct):

    p = irt_probability(theta, difficulty)

    if correct:
        theta = theta + 0.1 * (1 - p)
    else:
        theta = theta - 0.1 * p

    return theta


def get_next_question(ability):

    question = questions_collection.find_one(
        {
            "difficulty": {
                "$gte": ability - 0.1,
                "$lte": ability + 0.1
            }
        }
    )

    return question