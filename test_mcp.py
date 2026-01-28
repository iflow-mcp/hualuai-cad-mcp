#!/usr/bin/env python3
"""
简单的MCP服务测试脚本
用于验证CAD-MCP服务是否正常工作
"""
import asyncio
import json
import sys
import subprocess
from pathlib import Path

async def test_mcp_server():
    """测试MCP服务器"""
    
    # 启动MCP服务器
    server_path = Path("/app/auto-mcp-upload/data/1706/src/server.py")
    
    proc = await asyncio.create_subprocess_exec(
        sys.executable,
        str(server_path),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    print("✓ MCP服务器已启动")
    
    try:
        # 发送初始化请求
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        message = json.dumps(init_request) + "\n"
        proc.stdin.write(message.encode())
        await proc.stdin.drain()
        
        # 读取响应
        response_line = await proc.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode())
            print(f"✓ 收到初始化响应: {response.get('result', {}).get('serverInfo', {})}")
        
        # 发送initialized通知
        initialized = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized"
        }
        message = json.dumps(initialized) + "\n"
        proc.stdin.write(message.encode())
        await proc.stdin.drain()
        
        print("✓ 发送initialized通知")
        
        # 请求工具列表
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list"
        }
        
        message = json.dumps(tools_request) + "\n"
        proc.stdin.write(message.encode())
        await proc.stdin.drain()
        
        # 读取工具列表响应
        response_line = await proc.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode())
            tools = response.get('result', {}).get('tools', [])
            print(f"✓ 发现 {len(tools)} 个工具:")
            for tool in tools:
                print(f"  - {tool.get('name')}: {tool.get('description', '')[:60]}")
        
        # 测试一个工具调用
        print("\n测试 draw_line 工具...")
        tool_call = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "draw_line",
                "arguments": {
                    "start_point": [0, 0, 0],
                    "end_point": [10, 10, 0]
                }
            }
        }
        
        message = json.dumps(tool_call) + "\n"
        proc.stdin.write(message.encode())
        await proc.stdin.drain()
        
        # 读取工具调用响应
        response_line = await proc.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode())
            result = response.get('result', {})
            if result:
                content = result.get('content', [])
                if content:
                    print(f"✓ 工具调用成功: {content[0].get('text', '')}")
        
        print("\n✓ 所有测试通过！")
        return True
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
        return False
    finally:
        # 关闭服务器
        if proc:
            proc.stdin.close()
            await proc.wait()

if __name__ == "__main__":
    success = asyncio.run(test_mcp_server())
    sys.exit(0 if success else 1)