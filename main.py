from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from data import questions
from models import (
    AnswerSubmission,
    AnswerResult,
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/questions/{module}/{level}")
def get_questions(module: str, level: int):

    if module not in questions:
        raise HTTPException(
            status_code=404,
            detail="Module not found"
        )

    if level not in questions[module]:
        raise HTTPException(
            status_code=404,
            detail="Level not found"
        )

    return [
        {
            "question": q["question"],
            "options": q["options"]
        }
        for q in questions[module][level]
    ]


@app.post(
    "/check-answer",
    response_model=AnswerResult
)
def check_answer(
    submission: AnswerSubmission
):

    try:
        question = questions[
            submission.module
        ][
            submission.level
        ][
            submission.question_index
        ]

    except (
        KeyError,
        IndexError
    ):
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    return {
        "correct":
        submission.selected_answer
        == question["answer"]
    }