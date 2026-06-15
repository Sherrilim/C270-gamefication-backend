from pydantic import BaseModel


class Question(BaseModel):
    question: str
    options: list[str]


class AnswerSubmission(BaseModel):
    module: str
    level: int
    question_index: int
    selected_answer: str


class AnswerResult(BaseModel):
    correct: bool


class QuizResult(BaseModel):
    module: str
    level: int
    score: int
    total: int