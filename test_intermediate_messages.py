#!/usr/bin/env python3

import os
import asyncio
import time

class Colors:
    CYAN = '\033[96m'
    END = '\033[0m'

async def test_with_intermediate_messages():
    """Test room display WITH the intermediate messages like real flow"""
    print("=== TEST WITH INTERMEDIATE MESSAGES (LIKE REAL FLOW) ===")
    
    # Simulate the create_room_flow sequence
    room_id = "TEST123"
    
    # First clear for main menu (this works fine)
    os.system('clear')
    
    # Show the main menu first (works fine)
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  .----------------------------------------."')
    os.system('echo "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"')
    os.system('echo "  |  1. Spawn New Battle Arena             |"')
    os.system(f'echo "  ---------------------------------------- {Colors.END}"')
    
    print("Menu displayed - should be aligned")
    time.sleep(2)
    
    # Now simulate what happens after user picks option 1
    # The intermediate messages from create_room_flow()
    os.system('echo ""')
    os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
    os.system('echo "Play with friends in real-time!"')
    os.system('echo ""')
    os.system('echo "Creating room..."')
    os.system('echo "Please wait..."')
    
    print("Intermediate messages shown")
    time.sleep(2)
    
    # Now the room_created handler displays the room (this might scatter!)
    # Clear screen for room display
    os.system('clear')
    
    # Small delay to ensure clean display
    await asyncio.sleep(0.1)
    
    # Room creation display
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo ""')
    os.system('echo "  .=========================================="')
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    os.system('echo "  +==========================================+"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
    os.system('echo "  |                                          |"')
    
    os.system('echo "  |  You are: RED (Hot like fire!)         |"')
    os.system('echo "  |                                          |"')
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')
    
    print("Room display shown - check if this scattered!")
    time.sleep(3)

async def test_without_intermediate_messages():
    """Test room display WITHOUT intermediate messages"""
    print("=== TEST WITHOUT INTERMEDIATE MESSAGES (CLEAN) ===")
    
    room_id = "TEST123"
    
    # Show menu first
    os.system('clear')
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  .----------------------------------------."')
    os.system('echo "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"')
    os.system('echo "  |  1. Spawn New Battle Arena             |"')
    os.system(f'echo "  ---------------------------------------- {Colors.END}"')
    
    print("Menu displayed - should be aligned")
    time.sleep(2)
    
    # NO INTERMEDIATE MESSAGES - go straight to room display
    
    # Clear and show room display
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
    
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
    os.system('echo "  |                                          |"')
    
    os.system('echo "  |  You are: RED (Hot like fire!)         |"')
    os.system('echo "  |                                          |"')
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')
    
    print("Room display shown - this should be aligned!")
    time.sleep(3)

def test_intermediate_messages_only():
    """Test just the intermediate messages to see if they corrupt terminal state"""
    print("=== TEST INTERMEDIATE MESSAGES ONLY ===")
    
    for i in range(3):
        print(f"Intermediate test {i+1}")
        os.system('clear')
        
        # Show aligned content first
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  BEFORE INTERMEDIATE MESSAGES"')
        os.system('echo "  This should be aligned"')
        os.system(f'echo "{Colors.END}"')
        
        time.sleep(1)
        
        # The problematic intermediate messages
        os.system('echo ""')
        os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
        os.system('echo "Play with friends in real-time!"')
        os.system('echo ""')
        os.system('echo "Creating room..."')
        os.system('echo "Please wait..."')
        
        time.sleep(1)
        
        # Show aligned content after
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  AFTER INTERMEDIATE MESSAGES"')
        os.system('echo "  Is this still aligned?"')
        os.system(f'echo "{Colors.END}"')
        
        time.sleep(2)

async def main():
    print("TESTING INTERMEDIATE MESSAGES THEORY")
    print("=" * 50)
    
    input("Test 1: With intermediate messages (like real flow)...")
    await test_with_intermediate_messages()
    
    input("Test 2: Without intermediate messages (clean)...")
    await test_without_intermediate_messages()
    
    input("Test 3: Just intermediate messages effect...")
    test_intermediate_messages_only()
    
    print("\nANALYSIS:")
    print("- If Test 1 scatters but Test 2 doesn't: intermediate messages are the culprit")
    print("- If Test 3 shows corruption: the intermediate messages mess up terminal state")

if __name__ == "__main__":
    asyncio.run(main())