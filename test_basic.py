#!/usr/bin/env python3
"""
基础功能测试脚本
验证ADB客户端和配置管理功能
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from config.settings import settings
from adb.client import ADBClient


def test_config():
    """测试配置管理"""
    print("=== 测试配置管理 ===")
    print(f"ADB路径: {settings.get_adb_path()}")
    print(f"命令超时: {settings.get_command_timeout()}秒")
    print(f"设备超时: {settings.get_device_timeout()}秒")
    print()


def test_adb_client():
    """测试ADB客户端"""
    print("=== 测试ADB客户端 ===")
    
    try:
        client = ADBClient()
        print(f"ADB客户端初始化成功")
        print(f"使用的ADB路径: {client.adb_path}")
        print()
        
        # 测试ADB版本
        success, stdout, stderr = client.execute_command(['version'])
        if success:
            print("ADB版本信息:")
            print(stdout.strip())
        else:
            print(f"获取ADB版本失败: {stderr}")
        print()
        
        # 测试设备列表
        print("获取设备列表...")
        devices = client.list_devices()
        print(f"找到 {len(devices)} 个设备:")
        
        if devices:
            for device in devices:
                print(f"  - {device.device_id} ({device.status})")
                if device.product:
                    print(f"    产品: {device.product}")
                if device.model:
                    print(f"    型号: {device.model}")
        else:
            print("  没有找到连接的设备")
        print()
        
        # 如果有设备，测试设备信息获取
        if devices:
            for device in devices:
                if device.status == 'device':  # 只测试在线的设备
                    print(f"获取设备 {device.device_id} 的详细信息...")
                    try:
                        info = client.get_device_info(device.device_id)
                        print(f"  制造商: {info.get('manufacturer', '未知')}")
                        print(f"  型号: {info.get('model', '未知')}")
                        print(f"  Android版本: {info.get('android_version', '未知')}")
                    except Exception as e:
                        print(f"  获取设备信息失败: {e}")
                    print()
        
    except Exception as e:
        print(f"ADB客户端测试失败: {e}")
        print()


def main():
    """主测试函数"""
    print("ADB MCP Server 基础功能测试")
    print("=" * 50)
    print()
    
    test_config()
    test_adb_client()
    
    print("测试完成")


if __name__ == "__main__":
    main()
