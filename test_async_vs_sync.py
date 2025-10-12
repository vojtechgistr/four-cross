#!/usr/bin/env python3

import asyncio
import os
import time

class Colors:
    CYAN = '\033[96m'
    END = '\033[0m'

def sync_display():
    """Test synchronous display like main menu"""
    print("=== SYNC DISPLAY TEST (like main menu) ===")
    
    for i in range(3):
        print(f"Sync iteration {i+1}")
        os.system('clear')
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "  .========================================"')
        os.system('echo "  |        SYNC CONTEXT TEST           |"')
        os.system('echo "  |  This should be perfectly aligned  |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
        time.sleep(0.8)

async def async_display():
    """Test asynchronous display like room creation"""
    print("\n=== ASYNC DISPLAY TEST (like room creation) ===")
    
    for i in range(3):
        print(f"Async iteration {i+1}")
        os.system('clear')
        
        # Add async context like in WebSocket handler
        await asyncio.sleep(0.1)  # Like the time.sleep(0.1) in room_created
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "  .========================================"')
        os.system('echo "  |        ASYNC CONTEXT TEST          |"')
        os.system('echo "  |  This might cause scattering!      |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
        
        await asyncio.sleep(0.8)

async def async_embedded_display():
    """Test async with embedded color codes"""
    print("\n=== ASYNC EMBEDDED COLORS TEST ===")
    
    for i in range(3):
        print(f"Async embedded iteration {i+1}")
        os.system('clear')
        
        await asyncio.sleep(0.1)
        
        os.system('echo ""')
        os.system(f'echo "{Colors.CYAN}  .========================================"')
        os.system('echo "  |      ASYNC EMBEDDED TEST           |"')
        os.system('echo "  |  Colors embedded in first line     |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
        
        await asyncio.sleep(0.8)

async def test_with_websocket_simulation():
    """Simulate the exact conditions during WebSocket message handling"""
    print("\n=== WEBSOCKET SIMULATION TEST ===")
    
    # Simulate multiple WebSocket messages arriving
    for i in range(3):
        print(f"WebSocket simulation {i+1}")
        
        # This simulates the handle_server_message being called
        await simulate_room_created_handler(f"ROOM{i+1}")
        
        await asyncio.sleep(1)

async def simulate_room_created_handler(room_id):
    """Exactly simulate the room_created message handler"""
    # Clear screen for room display
    os.system('clear')
    
    # Small delay to ensure clean display
    await asyncio.sleep(0.1)
    
    # Room creation display - using current approach
    os.system('echo ""')
    os.system(f'echo "{Colors.CYAN}  .==========================================="')
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    os.system('echo "  +==========================================+"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    os.system(f'echo "  |      Secret Code: {room_id}                |"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |  You are: RED (Hot like fire!)         |"')
    os.system('echo "  |                                          |"')
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')

async def main():
    print("TESTING SYNC VS ASYNC TERMINAL OUTPUT")
    print("Watch carefully for alignment differences...")
    
    input("Press Enter to start sync test...")
    sync_display()
    
    input("Press Enter to start async test...")
    await async_display()
    
    input("Press Enter to start async embedded test...")
    await async_embedded_display()
    
    input("Press Enter to start WebSocket simulation...")
    await test_with_websocket_simulation()
    
    print("\n=== ALL TESTS COMPLETE ===")
    print("Did you notice any alignment differences between sync and async contexts?")

if __name__ == "__main__":
    asyncio.run(main())