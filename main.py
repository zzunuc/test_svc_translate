# svc_translate/app/main.py
import uvicorn
from fastapi import FastAPI
from .router import router as translate_router

app = FastAPI(title="Translate Service")
app.include_router(translate_router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)