# 调用智谱 GLM 大模型生成学习计划
import os
import httpx
from dotenv import load_dotenv

# 读取 backend/.env 中的 API Key
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

API_KEY = os.getenv("ZHIPU_API_KEY", "")
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
MODEL = "glm-4-flash"  # 免费模型，如需更高质量可改为 glm-4-plus

# 学习时间（黑马程序员真实作息）
STUDY_TIME = """每天早上8点半到12点半，下午两点半到六点半，晚自习2~3个小时。两天上课一天自习/休息。"""

# 课程安排（黑马程序员三阶段课程）
COURSE_PLAN = """第一阶段：vibecoding方式熟悉整个项目
第二阶段：利用python完成Agent开发
第三阶段：把Agent融入到企业级项目当中，Java开发业务版本，Python开发智能体。"""


def build_prompt(student: dict) -> str:
    """根据学生信息和课程安排拼装发给大模型的提示词"""
    return f"""你是一位资深编程培训规划师。请根据以下学生信息和黑马程序员的课程安排，为该学生定制未来半年的学习计划。

【学生信息】
姓名：{student['name']}
年龄：{student['age']}
学历：{student['education']}
编程基础：{student['background']}

【学习时间】
{STUDY_TIME}

【课程安排】
{COURSE_PLAN}

【要求】
1. 定制具体的学习建议，并给出可实施的方案，时间跨度必须完整覆盖未来6个月。
2. 按三个阶段拆分，三个阶段的总时长加起来必须是6个月（例如每阶段约2个月，可根据课程难度和学员基础灵活分配），每个阶段给出：时间周期、学习目标、核心学习内容、每日时间安排（结合8:30-12:30、14:30-18:30上课及晚自习的作息表）。
3. 结合学生编程基础给出针对性建议（如基础薄弱需补什么）。
4. 使用清晰的标题和列表输出，不要输出与学习计划无关的内容。"""


def generate_plan(student: dict) -> str:
    """调用智谱 GLM 生成学习计划，返回纯文本"""
    if not API_KEY:
        raise RuntimeError("未配置智谱 API Key，请在 backend/.env 中填写 ZHIPU_API_KEY")

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "你是一位资深编程培训规划师，输出的学习计划要具体、可执行。"},
            {"role": "user", "content": build_prompt(student)},
        ],
        "temperature": 0.7,
        "max_tokens": 4096,
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    with httpx.Client(timeout=120) as client:
        resp = client.post(API_URL, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()

    return data["choices"][0]["message"]["content"].strip()
