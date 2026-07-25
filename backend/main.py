from pydantic import BaseModel
#pydantic专门管数据的解析和校验。BaseModel 是它提供的“数据模型”基类：继承它，就能声明“某一类数据长什么样”
from fastapi import FastAPI

app=FastAPI()

profile = {
    "heroTitle": "关于我",
    "heroSubtitle": "项目，创意，灵感，心得，我的作品",
}

class AnalyzeRequest(BaseModel):
    text: str


@app.get("/api/profile")
def get_profile():
    return profile


@app.post("/api/analyze")
def analyze(req:AnalyzeRequest):
    return {
        "text":req.text,
        "score":0.5,
        "label":"偏平静",
        "pinyin": "（模块 6 再说）",
    }
#uvicorn main:app --reload
