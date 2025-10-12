#!/usr/bin/env python3

import os
import asyncio
import sys
import websockets
import json
import time
from connect4_client import Connect4Client

def test_without_any_async():
    """Test room display with no async at all - pure sync"""
    print("=== PURE SYNC TEST (NO ASYNC) ===")
    
    Colors = type('Colors', (), {'CYAN': '\033[96m', 'END': '\033[0m'})
    
    for i in range(3):
        print(f"Pure sync test {i+1}")
        
        # Exact room display code but completely synchronous
        os.system('clear')
        time.sleep(0.1)  # Regular sleep instead of await
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "  .=========================================="')
        os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
        os.system('echo "  |         (Now with 73% more fun!)        |"')
        os.system('echo "  +==========================================+"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
        os.system(f'echo "  |      Secret Code: SYNC{i+1}               |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |  You are: RED (Hot like fire!)         |"')
        os.system('echo "  |                                          |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        os.system('echo ""')
        
        time.sleep(2)

async def test_with_concurrent_tasks():
    """Test with concurrent async tasks running like in real client"""
    print("=== CONCURRENT TASKS TEST ===")
    
    Colors = type('Colors', (), {'CYAN': '\033[96m', 'END': '\033[0m'})
    
    async def background_task():
        """Simulate background tasks like WebSocket listening"""
        while True:
            await asyncio.sleep(0.05)  # Frequent background activity
    
    async def input_simulation():
        """Simulate input handling task"""
        while True:
            await asyncio.sleep(0.1)  # Input polling
    
    async def display_room():
        """Display room with background tasks running"""
        for i in range(3):
            print(f"Concurrent test {i+1}")
            
            os.system('clear')
            await asyncio.sleep(0.1)
            
            os.system(f'echo "{Colors.CYAN}"')
            os.system('echo ""')
            os.system('echo "  .=========================================="')
            os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
            os.system('echo "  |         (Now with 73% more fun!)        |"')
            os.system('echo "  +==========================================+"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
            os.system(f'echo "  |      Secret Code: CONC{i+1}              |"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |  You are: RED (Hot like fire!)         |"')
            os.system('echo "  |                                          |"')
            os.system(f'echo "  ========================================== {Colors.END}"')
            os.system('echo ""')
            
            await asyncio.sleep(2)
    
    # Run display with background tasks
    try:
        await asyncio.wait_for(
            asyncio.gather(
                display_room(),
                background_task(),
                input_simulation(),
                return_exceptions=True
            ),
            timeout=10
        )
    except asyncio.TimeoutError:
        pass

async def test_with_real_websocket():
    """Test with actual WebSocket connection"""
    print("=== REAL WEBSOCKET TEST ===")
    
    # Check if server is running
    try:
        uri = "ws://localhost:8765"
        async with websockets.connect(uri) as websocket:
            print("Connected to real server")
            
            # Send create room message
            await websocket.send(json.dumps({
                "type": "create_room",
                "player_name": "TestUser"
            }))
            
            # Wait for room_created response
            timeout_count = 0
            while timeout_count < 10:
                try:
                    message = await asyncio.wait_for(websocket.recv(), timeout=1.0)
                    data = json.loads(message)
                    
                    if data.get("type") == "room_created":
                        print("Got room_created message - this should trigger the scattering!")
                        
                        # Create a client and call the problematic handler
                        client = Connect4Client()
                        await client.handle_server_message(data)
                        
                        print("Room displayed via real WebSocket - did it scatter?")
                        await asyncio.sleep(3)
                        break
                        
                except asyncio.TimeoutError:
                    timeout_count += 1
                    print(f"Waiting for server response... {timeout_count}/10")
                    
    except Exception as e:
        print(f"WebSocket test failed: {e}")
        print("Make sure server is running: python3 connect4_server.py")

def test_terminal_settings():
    """Test if terminal settings affect output"""
    print("=== TERMINAL SETTINGS TEST ===")
    
    Colors = type('Colors', (), {'CYAN': '\033[96m', 'END': '\033[0m'})
    
    # Test with different terminal modes
    import termios
    import tty
    
    print("Testing with normal terminal settings...")
    try:
        old_settings = termios.tcgetattr(sys.stdin)
        
        os.system('clear')
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  NORMAL TERMINAL MODE"')
        os.system('echo "  |  Should be aligned  |"')
        os.system(f'echo "{Colors.END}"')
        time.sleep(2)
        
        print("Testing with raw terminal settings...")
        tty.setraw(sys.stdin.fileno())
        
        os.system('clear')
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  RAW TERMINAL MODE"')
        os.system('echo "  |  Might be scattered? |"')
        os.system(f'echo "{Colors.END}"')
        time.sleep(2)
        
        # Restore settings
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        
    except Exception as e:
        print(f"Terminal settings test failed: {e}")

async def main():
    print("TESTING REAL CONDITIONS THAT CAUSE SCATTERING")
    print("=" * 60)
    
    input("Test 1: Pure sync (no async at all)...")
    test_without_any_async()
    
    input("Test 2: With concurrent async tasks...")
    await test_with_concurrent_tasks()
    
    input("Test 3: With real WebSocket connection...")
    await test_with_real_websocket()
    
    input("Test 4: Terminal settings...")
    test_terminal_settings()
    
    print("\nANALYSIS:")
    print("- If only Test 3 scatters: WebSocket interaction is the cause")
    print("- If Test 2 scatters: concurrent async tasks are the cause") 
    print("- If Test 4 scatters: terminal mode changes are the cause")
    print("- If none scatter: there's something else in the real execution")

if __name__ == "__main__":
    asyncio.run(main())