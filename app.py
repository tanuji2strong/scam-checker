from fastapi import FastAPI
from pydantic import BaseModel

from check import judge_llm

app = FastAPI()


class CheckRequest(BaseModel):
    message: str


@app.post("/check")
def check_message(request: CheckRequest):
    # Your part goes here
    return judge_llm(request.message)