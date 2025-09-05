#!/usr/bin/env python3
"""
测试MCP服务器工具注册
"""

import asyncio
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters


async def test_tool_registration():
    """测试工具注册"""
    print("=== 测试MCP工具注册 ===")
    
    # 配置服务器参数
    server_params = StdioServerParameters(
        command="python",
        args=["src/server.py"],
        env={"PYTHONPATH": "/mnt/hgfs/11WorkSpace/mcp_server_adb/src"}
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                print("1. 初始化MCP会话...")
                await session.initialize()
                print("   ✅ 会话初始化成功")
                
                print("\n2. 获取可用工具列表...")
                tools = await session.list_tools()
                print(f"   找到 {len(tools.tools)} 个工具:")
                
                for tool in tools.tools:
                    print(f"   - {tool.name}: {tool.description}")
                    print(f"     输入模式: {tool.inputSchema}")
                
                if len(tools.tools) > 0:
                    print("\n✅ 工具注册成功！")
                    return True
                else:
                    print("\n❌ 没有找到注册的工具")
                    return False
                
    except Exception as e:
        print(f"❌ MCP服务器连接失败: {e}")
        return False


async def main():
    """主函数"""
    print("MCP工具注册测试")
    print("=" * 50)
    
    success = await test_tool_registration()
    
    if success:
        print("\n🎉 工具注册测试通过！")
        print("现在可以在Cursor中重启MCP服务，应该能看到工具了。")
    else:
        print("\n❌ 工具注册测试失败")


if __name__ == "__main__":
    asyncio.run(main())

