from fastapi import FastAPI
import uvicorn
import os

app = FastAPI(title="MCP 网页版服务")

# 工具1：计算器
@app.get("/calculator")
def calculator(a: float, b: float, op: str):
    if op == "+":
        return {"result": a + b}
    elif op == "-":
        return {"result": a - b}
    elif op == "*":
        return {"result": a * b}
    elif op == "/":
        return {"result": a / b}
    return {"error": "不支持的运算符"}

# 工具2：系统信息
@app.get("/system-info")
def system_info():
    return {
        "os": os.name,
        "path": os.getcwd(),
        "status": "运行正常"
    }

# 主页（打开就能用，修正了转义问题）
@app.get("/")
def home():
    return """
    <h1>MCP 服务已启动 ✅</h1>
    <p>计算器：<a href="/calculator?a=10&b=20&op=+">点击测试 10+20</a></p>
    <p>系统信息：<a href="/system-info">点击查看</a></p>
    """

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)