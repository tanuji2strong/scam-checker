import os

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

from check import judge_llm
from db import count_checks_today, save_check

app = FastAPI()


class CheckRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=2000)


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/check")
def check_message(request: CheckRequest):
    # Stop before calling Groq once today's limit is used up.
    # If the database can't be counted (None), let the check through.
    limit = int(os.getenv("DAILY_LIMIT", "200"))
    count = count_checks_today()
    if count is not None and count >= limit:
        raise HTTPException(status_code=429, detail="daily limit reached")

    result = judge_llm(request.message)
    new_id = save_check(request.message, result)
    result["id"] = new_id
    return result
