#!/usr/bin/env python3

import os
import sys
import asyncio
import time
from connect4_client import Connect4Client, Colors

def test_synchronous_menu():
    """Test the EXACT show_menu code that works"""
    print("=== TESTING EXACT show_menu() CODE ===")
    
    for i in range(3):
        print(f"\nSync test {i+1}")
        
        # EXACT copy from show_menu()
        os.system('clear')
        
        # Print banner first (like show_menu does)
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "   _____ _____ _   _ _   _ _____ _____ _____   _  _  "')
        os.system(f'echo "{Colors.END}"')
        
        # Now the menu part
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .----------------------------------------."')
        os.system('echo "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"')
        os.system('echo "  +========================================+"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |  1. Spawn New Battle Arena             |"')
        os.system('echo "  |  2. Hack Into Friend\'s Game            |"')
        os.system('echo "  |  3. Challenge the Machine Overlord     |"')
        os.system('echo "  |  4. Access Ancient Wisdom Files        |"')
        os.system('echo "  |  5. Escape to DOS                      |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  | [ Press key - No ENTER needed, n00b ] |"')
        os.system(f'echo "  ---------------------------------------- {Colors.END}"')
        os.system('echo ""')
        
        time.sleep(1)

async def test_async_room_display():
    """Test the EXACT room_created handler code"""
    print("\n=== TESTING EXACT room_created HANDLER ===")
    
    for i in range(3):
        print(f"\nAsync test {i+1}")
        
        # EXACT copy from room_created handler
        os.system('clear')
        
        # Small delay to ensure clean display (from handler)
        await asyncio.sleep(0.1)
        
        # Room creation display - EXACT same pattern as working main menu
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "  .=========================================="')
        os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
        os.system('echo "  |         (Now with 73% more fun!)        |"')
        os.system('echo "  +==========================================+"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
        os.system('echo "  |      Secret Code: TESTROOM123           |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |  You are: RED (Hot like fire!)         |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |  Slide this code to your friends like   |"')
        os.system('echo "  |  you\'re dealing cards in Vegas!         |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |   Waiting for brave soul to challenge   |"')
        os.system('echo "  |   your Connect 4 supremacy...            |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |        Press \'q\' to abandon ship         |"')
        os.system('echo "  |                                          |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        os.system('echo ""')
        
        await asyncio.sleep(1)

def test_raw_strings():
    """Test if raw strings make a difference"""
    print("\n=== TESTING RAW STRINGS ===")
    
    for i in range(3):
        print(f"\nRaw string test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        os.system(r'echo "\033[96m"')
        os.system(r'echo ""')
        os.system(r'echo "  .=========================================="')
        os.system(r'echo "  |        *** RAW STRING TEST ***         |"')
        os.system(r'echo "  |  Testing raw string literals           |"')
        os.system(r'echo "  ========================================== \033[0m"')
        os.system(r'echo ""')
        
        time.sleep(1)

def test_context_differences():
    """Test different execution contexts"""
    print("\n=== TESTING EXECUTION CONTEXTS ===")
    
    # Test 1: Direct os.system calls (like menu)
    print("\n1. Direct calls (menu style)")
    os.system('clear')
    os.system('echo "\033[96m"')
    os.system('echo "  DIRECT CALL TEST"')
    os.system('echo "  Should be aligned"')
    os.system('echo "\033[0m"')
    time.sleep(2)
    
    # Test 2: Through function call
    print("\n2. Function call")
    def display_through_function():
        os.system('clear')
        os.system('echo "\033[96m"')
        os.system('echo "  FUNCTION CALL TEST"')
        os.system('echo "  Should be aligned"')
        os.system('echo "\033[0m"')
    
    display_through_function()
    time.sleep(2)
    
    # Test 3: Through async function
    print("\n3. Async function")
    async def display_through_async():
        os.system('clear')
        await asyncio.sleep(0.1)
        os.system('echo "\033[96m"')
        os.system('echo "  ASYNC CALL TEST"')
        os.system('echo "  Should be aligned"')
        os.system('echo "\033[0m"')
    
    asyncio.run(display_through_async())
    time.sleep(2)

def test_character_by_character():
    """Analyze each character in the output strings"""
    print("\n=== CHARACTER ANALYSIS ===")
    
    # Menu string (working)
    menu_line = "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"
    print(f"Menu line: {repr(menu_line)}")
    print(f"Length: {len(menu_line)}")
    print(f"Chars: {[ord(c) for c in menu_line[:10]]}")
    
    # Room string (broken) 
    room_line = "  |        *** BATTLE ARENA DEPLOYED ***    |"
    print(f"Room line: {repr(room_line)}")
    print(f"Length: {len(room_line)}")
    print(f"Chars: {[ord(c) for c in room_line[:10]]}")

async def test_websocket_simulation():
    """Simulate the actual WebSocket context"""
    print("\n=== WEBSOCKET CONTEXT SIMULATION ===")
    
    client = Connect4Client()
    
    # Simulate the exact sequence that happens
    for i in range(3):
        print(f"\nWebSocket simulation {i+1}")
        
        # This simulates handle_server_message being called in async context
        fake_data = {
            "type": "room_created",
            "room_id": f"TEST{i+1:03d}",
            "player_id": f"player{i+1}",
            "color": "red"
        }
        
        # This calls the actual problematic handler
        await client.handle_server_message(fake_data)
        
        await asyncio.sleep(1)

async def main():
    print("COMPREHENSIVE DEBUGGING OF SCATTERING ISSUE")
    print("=" * 60)
    
    test_character_by_character()
    
    input("\nPress Enter for sync menu test...")
    test_synchronous_menu()
    
    input("\nPress Enter for async room test...")
    await test_async_room_display()
    
    input("\nPress Enter for raw string test...")
    test_raw_strings()
    
    input("\nPress Enter for context test...")
    test_context_differences()
    
    input("\nPress Enter for WebSocket simulation...")
    await test_websocket_simulation()
    
    print("\n=== ANALYSIS COMPLETE ===")

if __name__ == "__main__":
    asyncio.run(main())