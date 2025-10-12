#!/usr/bin/env python3

import os
import asyncio
import sys
import termios
import tty
import time

class Colors:
    CYAN = '\033[96m'
    END = '\033[0m'

def test_normal_display():
    """Test without any terminal manipulation"""
    print("=== NORMAL DISPLAY (NO TERMINAL MANIPULATION) ===")
    
    for i in range(3):
        os.system('clear')
        time.sleep(0.1)
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |     NORMAL TERMINAL MODE TEST          |"')
        os.system(f'echo "  |     Test {i+1} - Should be aligned      |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        
        time.sleep(1.5)

def simulate_get_char():
    """Simulate the get_char() terminal manipulation"""
    try:
        old_settings = termios.tcgetattr(sys.stdin)
        # This is what get_char() does
        tty.setraw(sys.stdin.fileno())
        # Immediately restore (simulating quick character read)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
    except:
        pass

def test_with_terminal_manipulation():
    """Test with terminal manipulation like get_char() does"""
    print("=== WITH TERMINAL MANIPULATION (LIKE get_char()) ===")
    
    for i in range(3):
        os.system('clear')
        time.sleep(0.1)
        
        # Do terminal manipulation BEFORE display
        simulate_get_char()
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |   AFTER TERMINAL MANIPULATION TEST    |"')
        os.system(f'echo "  |     Test {i+1} - Might be scattered?   |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        
        time.sleep(1.5)

async def test_concurrent_terminal_manipulation():
    """Test terminal manipulation happening concurrently with display"""
    print("=== CONCURRENT TERMINAL MANIPULATION ===")
    
    async def constant_terminal_manipulation():
        """Simulate the async input handler constantly calling get_char()"""
        while True:
            simulate_get_char()
            await asyncio.sleep(0.05)  # Frequent manipulation
    
    async def display_rooms():
        """Display rooms while terminal is being manipulated"""
        for i in range(3):
            os.system('clear')
            await asyncio.sleep(0.1)
            
            os.system(f'echo "{Colors.CYAN}"')
            os.system('echo "  .=========================================="')
            os.system('echo "  |   CONCURRENT MANIPULATION TEST        |"')
            os.system(f'echo "  |     Test {i+1} - Likely to scatter!    |"')
            os.system('echo "  |                                        |"')
            os.system(f'echo "  ========================================== {Colors.END}"')
            
            await asyncio.sleep(2)
    
    # Run both concurrently
    try:
        await asyncio.wait_for(
            asyncio.gather(
                display_rooms(),
                constant_terminal_manipulation(),
                return_exceptions=True
            ),
            timeout=8
        )
    except asyncio.TimeoutError:
        pass

def test_exact_client_sequence():
    """Test the exact sequence from the client"""
    print("=== EXACT CLIENT SEQUENCE ===")
    
    try:
        # Simulate client initialization
        old_settings = termios.tcgetattr(sys.stdin)
        
        # Show room display
        os.system('clear')
        time.sleep(0.1)
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***  |"')
        os.system('echo "  |      Secret Code: TESTROOM123          |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        
        print("Room displayed... now simulating user input handling...")
        time.sleep(1)
        
        # Now simulate what happens when user presses a key (like 'q')
        # This is what causes the corruption!
        print("Simulating get_char() call...")
        tty.setraw(sys.stdin.fileno())
        # In real client, this would read a character
        time.sleep(0.1)  # Simulate reading time
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        
        print("get_char() completed. Now showing next display...")
        time.sleep(1)
        
        # Show another display - this might be scattered!
        os.system('clear')
        time.sleep(0.1)
        
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |       AFTER get_char() CALL           |"')
        os.system('echo "  |      This might be scattered!          |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================== {Colors.END}"')
        
        time.sleep(3)
        
    except Exception as e:
        print(f"Terminal test error: {e}")

async def main():
    print("TESTING TERMINAL SETTINGS CORRUPTION THEORY")
    print("=" * 60)
    print("This tests if terminal manipulation in get_char() causes scattering")
    
    input("Test 1: Normal display (no manipulation)...")
    test_normal_display()
    
    input("Test 2: With terminal manipulation...")
    test_with_terminal_manipulation()
    
    input("Test 3: Concurrent terminal manipulation...")
    await test_concurrent_terminal_manipulation()
    
    input("Test 4: Exact client sequence...")
    test_exact_client_sequence()
    
    print("\nANALYSIS:")
    print("- If only Test 1 is aligned: terminal manipulation is the cause")
    print("- If Test 3 scatters most: concurrent terminal changes cause corruption")
    print("- If Test 4 scatters: the get_char() sequence is the exact problem")

if __name__ == "__main__":
    asyncio.run(main())