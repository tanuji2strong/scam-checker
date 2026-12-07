from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

from check import judge_llm
from db import save_check

app = FastAPI()


class CheckRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=2000)


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/check")
def check_message(request: CheckRequest):
    result = judge_llm(request.message)
    new_id = save_check(request.message, result)
    result["id"] = new_id
    return result
