# FastAPI 后端：接收学生信息 -> 初步判断 -> 调用大模型 -> 保存 Excel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from llm import generate_plan
from excel import save_plan

app = FastAPI(title="学习计划定制")

# 允许前端直接打开 index.html 跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class StudentInfo(BaseModel):
    name: str = Field(..., description="姓名")
    age: int = Field(..., ge=1, le=100, description="年龄")
    education: str = Field(..., description="学历")
    background: str = Field(..., description="编程基础")


@app.post("/api/plan")
def create_plan(student: StudentInfo):
    info = student.model_dump()

    # 1. 初步判断：学历为「其他」直接劝退，不访问大模型
    if info["education"] == "其他":
        return {"success": False, "message": "同学，可以考虑其他非开发类的方向。"}

    # 2. 发送学生信息 + 学习时间 + 课程安排给大模型，生成学习计划
    plan_text = generate_plan(info)

    # 3. 保存到本地 Excel，文件名：未来半年学习计划.xlsx
    excel_path = save_plan(info, plan_text)

    return {
        "success": True,
        "plan": plan_text,
        "excel_path": excel_path,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
