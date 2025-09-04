import asyncio
from mcp import Server
from .handlers.device_handlers import DeviceHandlers


class ADBMCPServer:
    """ADB MCP服务器主类"""
    
    def __init__(self):
        self.server = Server("adb-mcp-server")
        self.device_handlers = DeviceHandlers(self.server)
    
    async def run(self):
        """运行服务器"""
        await self.server.run()


async def main():
    """主函数"""
    server = ADBMCPServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
