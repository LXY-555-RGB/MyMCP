import os
from mcp.server.fastmcp import FastMCP

# 服务名称
mcp = FastMCP("MyCustomMCP")

# 工具1：获取桌面文件
@mcp.tool()
def get_desktop_files() -> list:
    """获取当前用户桌面文件列表"""
    return os.listdir(os.path.expanduser("~/Desktop"))

# 工具2：计算器
@mcp.tool()
def calculator(a: float, b: float, operator: str) -> float:
    """基础计算器：支持 + - * /
    operator: '+', '-', '*', '/'
    """
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        return a / b
    else:
        raise ValueError("无效运算符")

if __name__ == "__main__":
    # stdio 模式：本地客户端可直接连接
    mcp.run(transport='stdio')