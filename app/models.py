from pydantic import BaseModel

class Question(BaseModel):
    question: str
    options: list
    correct_answer: str
    difficulty: float
    topic: str
    tags: list