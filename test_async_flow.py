#!/usr/bin/env python3

import os
import time
import asyncio

class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'

def clear_screen():
    os.system('clear')

def simulate_waiting_message():
    """Simulate the exact waiting message from create_room_flow"""
    print("=== SIMULATING WAITING MESSAGE ===")
    
    # This replicates the exact create_room_flow logic
    os.system('echo ""')
    os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
    os.system('echo "Play with friends in real-time!"')
    os.system('echo ""')
    os.system('echo "Creating room..."')
    os.system('echo "Please wait..."')

def simulate_room_display():
    """Simulate the exact room display from handle_server_message"""
    print("=== SIMULATING ROOM DISPLAY ===")
    
    # Clear screen for room display (this is what the real client does)
    clear_screen()
    
    # Small delay to ensure clean display
    time.sleep(0.1)
    
    # Room creation display - use Python print
    print(f"{Colors.CYAN}")
    print("")
    print("  .==========================================")
    print("  |        *** BATTLE ARENA DEPLOYED ***    |")
    print("  |         (Now with 73% more fun!)        |")
    print("  +==========================================+")
    print("  |                                          |")
    print("  |        >>> ROOM SPAWNED! <<<            |")
    
    # Format room ID line
    room_id = "TEST1234"
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6  
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    print(f"  |      {room_id_text}{padding_spaces} |")
    print("  |                                          |")
    
    print("  |  You are: RED (Hot like fire!)         |")
    print("  |                                          |")
    print("  |  Slide this code to your friends like   |")
    print("  |  you're dealing cards in Vegas!         |")
    print("  |                                          |")
    print("  |   Waiting for brave soul to challenge   |")
    print("  |   your Connect 4 supremacy...            |")
    print("  |                                          |")
    print("  |        Press 'q' to abandon ship         |")
    print("  |                                          |")
    print(f"  ========================================== {Colors.END}")
    print("")

async def simulate_complete_flow():
    """Simulate the complete flow: menu -> name input -> waiting -> room display"""
    
    print("COMPLETE FLOW SIMULATION")
    print("=" * 50)
    
    # 1. Show menu (simplified)
    print("Step 1: Showing main menu")
    clear_screen()
    print("CONNECT 4 MENU")
    print("1. Create Room")
    print("Choose: 1")
    time.sleep(1)
    
    # 2. Name input
    print("\nStep 2: Name input")
    print("Enter name: TestUser")
    time.sleep(1)
    
    # 3. Show waiting message
    print("\nStep 3: Waiting message")
    simulate_waiting_message()
    time.sleep(2)
    
    # 4. Simulate async room creation (this is where the issue might be)
    print("\nStep 4: Async room display (after server responds)")
    simulate_room_display()
    
    print("=== FLOW COMPLETE ===")
    print("Did you see any scattering in the room display?")

def main():
    print("ASYNC FLOW SCATTERING TEST")
    print("=" * 30)
    print("This simulates the exact flow that happens in the real client:")
    print("1. Menu selection")
    print("2. Name input") 
    print("3. Waiting message with os.system calls")
    print("4. Async room display with print calls")
    print()
    
    try:
        asyncio.run(simulate_complete_flow())
    except KeyboardInterrupt:
        print("\nTest interrupted")

if __name__ == "__main__":
    main()