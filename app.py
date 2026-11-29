from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

from check import judge_llm

app = FastAPI()


class CheckRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=2000)


@app.post("/check")
def check_message(request: CheckRequest):
    return judge_llm(request.message)