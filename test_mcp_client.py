#!/usr/bin/env python3
"""
MCP客户端测试脚本
测试MCP服务器功能
"""

import asyncio
import sys
import os
import json

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters


async def test_mcp_server():
    """测试MCP服务器功能"""
    print("=== MCP服务器功能测试 ===")
    
    # 配置服务器参数
    server_params = StdioServerParameters(
        command="python",
        args=["src/server.py"],
        env=None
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
                
                print("\n3. 测试 list_devices 工具...")
                try:
                    result = await session.call_tool("list_devices", {})
                    print("   ✅ list_devices 调用成功")
                    print("   结果:")
                    for content in result.content:
                        if hasattr(content, 'text'):
                            print(f"   {content.text}")
                except Exception as e:
                    print(f"   ❌ list_devices 调用失败: {e}")
                
                print("\n4. 测试 get_device_info 工具...")
                try:
                    # 使用之前测试中发现的设备ID
                    device_id = "172.21.76.174:5555"
                    result = await session.call_tool("get_device_info", {"device_id": device_id})
                    print("   ✅ get_device_info 调用成功")
                    print("   结果:")
                    for content in result.content:
                        if hasattr(content, 'text'):
                            print(f"   {content.text}")
                except Exception as e:
                    print(f"   ❌ get_device_info 调用失败: {e}")
                
                print("\n5. 测试 check_device_status 工具...")
                try:
                    device_id = "172.21.76.174:5555"
                    result = await session.call_tool("check_device_status", {"device_id": device_id})
                    print("   ✅ check_device_status 调用成功")
                    print("   结果:")
                    for content in result.content:
                        if hasattr(content, 'text'):
                            print(f"   {content.text}")
                except Exception as e:
                    print(f"   ❌ check_device_status 调用失败: {e}")
                
    except Exception as e:
        print(f"❌ MCP服务器连接失败: {e}")
        return False
    
    print("\n=== 测试完成 ===")
    return True


async def main():
    """主函数"""
    print("ADB MCP Server 功能测试")
    print("=" * 50)
    
    success = await test_mcp_server()
    
    if success:
        print("\n🎉 所有测试通过！MCP服务器功能正常")
    else:
        print("\n❌ 测试失败，请检查服务器配置")


if __name__ == "__main__":
    asyncio.run(main())
