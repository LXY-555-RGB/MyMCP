import asyncio
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters
from contextlib import AsyncExitStack


async def main():
    exit_stack = AsyncExitStack()

    try:
        # 连接MCP服务端
        params = StdioServerParameters(
            command="python",
            args=["test.py"],
        )

        read_stream, write_stream = await exit_stack.enter_async_context(
            stdio_client(params)
        )

        session = await exit_stack.enter_async_context(
            ClientSession(read_stream, write_stream)
        )
        await session.initialize()

        # ======================
        # 手动输入计算逻辑
        # ======================
        print("🧮 MCP 手动计算器")
        print("支持：+ - * /")
        print("-" * 30)

        # 手动输入
        a = float(input("请输入第一个数字："))
        b = float(input("第二个数字："))
        operator = input("运算符(+ - * /)：")

        # 调用MCP服务端工具
        res = await session.call_tool(
            "calculator",
            arguments={"a": a, "b": b, "operator": operator}
        )

        # ✅ 修复：新版 MCP 正确取值方式
        result_text = res.content[0].text

        # 输出结果
        print(f"\n✅ 计算结果：{a} {operator} {b} = {result_text}")

    except Exception as e:
        print(f"\n❌ 错误：{e}")
    finally:
        await exit_stack.aclose()


if __name__ == "__main__":
    asyncio.run(main())