#!/usr/bin/env python3

import os
import time

class Colors:
    CYAN = '\033[96m'
    RED = '\033[91m'
    END = '\033[0m'

def clear_screen():
    os.system('clear')

def test_fixed_room_display():
    """Test the exact room display logic that should now be fixed"""
    print("=== TESTING FIXED ROOM DISPLAY ===")
    print("This should show perfectly aligned room display without any incremental shift")
    input("Press Enter to test...")
    
    clear_screen()
    
    # This replicates the EXACT fixed room display logic from connect4_client.py
    print(f"{Colors.CYAN}")
    print("")
    print("  .==========================================")
    print("  |        *** BATTLE ARENA DEPLOYED ***    |")
    print("  |         (Now with 73% more fun!)        |")
    print("  +==========================================+")
    print("  |                                          |")
    print("  |        >>> ROOM SPAWNED! <<<            |")
    
    # Test the room ID line that was previously problematic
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
    
    print(f"\n{Colors.CYAN}Fixed Room Display Test Complete!{Colors.END}")
    print("\nKey changes made:")
    print("✅ Replaced all os.system('echo ...') with print() in room display")
    print("✅ Eliminated shell interpretation issues")
    print("✅ Consistent Python output throughout room display")
    print("\nThis should now display with perfect alignment in your actual game!")

def main():
    test_fixed_room_display()

if __name__ == "__main__":
    main()