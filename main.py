from fastapi import FastAPI
from pydantic import BaseModel
from deep_translator import GoogleTranslator
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS sozlash — Flutter yoki Web frontend ulanishi uchun
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Ishlab chiqishda hamma originga ruxsat, productionda domainni belgilang
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# So‘rov modeli
class TranslateRequest(BaseModel):
    text: str
    source: str  # 'auto' yoki 'en', 'ru', 'uz', ...
    target: str  # 'uz', 'en', 'ru', ...

@app.post("/translate")
def translate(req: TranslateRequest):
    try:
        translated = GoogleTranslator(source=req.source, target=req.target).translate(req.text)
        return {"translatedText": translated}
    except Exception as e:
        return {"error": str(e)}