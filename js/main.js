// 后端接口地址
const API_URL = "http://127.0.0.1:8000/api/plan";

const form = document.getElementById("planForm");
const btnGenerate = document.getElementById("btnGenerate");
const resultCard = document.getElementById("resultCard");
const resultTitle = document.getElementById("resultTitle");
const resultBody = document.getElementById("resultBody");
const excelPath = document.getElementById("excelPath");

// 表单提交
form.addEventListener("submit", async (e) => {
  e.preventDefault();

  // 收集表单数据
  const data = {
    name: document.getElementById("name").value.trim(),
    age: parseInt(document.getElementById("age").value, 10),
    education: document.getElementById("education").value,
    background: document.getElementById("background").value,
  };

  // 前端简单校验
  if (!data.name) {
    alert("请输入姓名");
    return;
  }
  if (!data.age || data.age < 15 || data.age > 60) {
    alert("请输入有效年龄（15~60）");
    return;
  }

  // 按钮进入加载状态
  btnGenerate.disabled = true;
  btnGenerate.textContent = "⏳ 生成中，请稍候...";
  resultCard.hidden = true;

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const result = await res.json();

    showResult(result);
  } catch (err) {
    alert("请求失败，请确认后端服务已启动（uvicorn backend.main:app --port 8000）\n\n" + err.message);
  } finally {
    btnGenerate.disabled = false;
    btnGenerate.textContent = "🚀 生成学习计划";
  }
});

// 展示后端返回结果
function showResult(result) {
  resultCard.hidden = false;

  if (!result.success) {
    // 劝退场景
    resultTitle.textContent = "温馨提示";
    resultBody.className = "result-body result-tip";
    resultBody.textContent = result.message;
    excelPath.textContent = "";
    return;
  }

  // 正常场景：显示学习计划 + Excel 位置
  resultTitle.textContent = "未来半年学习计划";
  resultBody.className = "result-body";
  resultBody.textContent = result.plan;
  excelPath.textContent = "📁 计划已保存到 Excel：" + result.excel_path;
}
