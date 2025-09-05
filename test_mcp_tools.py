#!/usr/bin/env python3
"""
直接测试MCP工具功能
不通过MCP协议，直接调用工具函数
"""

import sys
import os
import asyncio

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from adb.client import ADBClient


async def test_list_devices():
    """测试设备列表功能"""
    print("=== 测试 list_devices 功能 ===")
    try:
        client = ADBClient()
        devices = client.list_devices()
        
        result_text = f"找到 {len(devices)} 个设备:\n"
        for device in devices:
            result_text += f"- {device.device_id} ({device.status})\n"
            if device.product:
                result_text += f"  产品: {device.product}\n"
            if device.model:
                result_text += f"  型号: {device.model}\n"
        
        print("✅ list_devices 功能正常")
        print("结果:")
        print(result_text)
        return devices
    except Exception as e:
        print(f"❌ list_devices 功能失败: {e}")
        return []


async def test_get_device_info(device_id):
    """测试设备信息获取功能"""
    print(f"\n=== 测试 get_device_info 功能 (设备: {device_id}) ===")
    try:
        client = ADBClient()
        info = client.get_device_info(device_id)
        
        info_text = f"设备 {device_id} 的详细信息:\n"
        for key, value in info.items():
            if key == 'properties':
                info_text += f"- {key}: [系统属性]\n"
            else:
                info_text += f"- {key}: {value}\n"
        
        print("✅ get_device_info 功能正常")
        print("结果:")
        print(info_text)
        return True
    except Exception as e:
        print(f"❌ get_device_info 功能失败: {e}")
        return False


async def test_check_device_status(device_id):
    """测试设备状态检查功能"""
    print(f"\n=== 测试 check_device_status 功能 (设备: {device_id}) ===")
    try:
        client = ADBClient()
        is_online = client.check_device_status(device_id)
        status = "在线" if is_online else "离线"
        
        print("✅ check_device_status 功能正常")
        print(f"结果: 设备 {device_id} 状态: {status}")
        return True
    except Exception as e:
        print(f"❌ check_device_status 功能失败: {e}")
        return False


async def main():
    """主测试函数"""
    print("ADB MCP Server 工具功能直接测试")
    print("=" * 50)
    
    # 测试设备列表
    devices = await test_list_devices()
    
    # 如果有设备，测试其他功能
    if devices:
        for device in devices:
            if device.status == 'device':  # 只测试在线的设备
                await test_get_device_info(device.device_id)
                await test_check_device_status(device.device_id)
                break  # 只测试第一个在线设备
    
    print("\n=== 测试完成 ===")
    print("🎉 所有MCP工具功能测试完成！")


if __name__ == "__main__":
    asyncio.run(main())
