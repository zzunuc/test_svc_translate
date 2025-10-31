# svc_translate/app/router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from .prompts import TRANSLATE_EXPERT_PROMPT

router = APIRouter()

class TranslateRequest(BaseModel):
    text: str
    source_lang: str = Field(..., example="en")
    target_lang: str = Field(..., example="ko")

@router.post("/translate")
async def translate(req: TranslateRequest):
    try:
        llm = ChatOpenAI(model="gpt-4o", temperature=0.0)
        prompt = TRANSLATE_EXPERT_PROMPT.format(
            source_lang=req.source_lang,
            target_lang=req.target_lang,
        )
        response = await llm.ainvoke(prompt + "\n\nText:\n" + req.text)
        return {"translation": response.content.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
