#!/usr/bin/env python3

# This is a minimal reproduction of the room display to test the scattering
import os
import sys
import time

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

def debug_room_display():
    """Replicate the exact room display logic to debug scattering"""
    
    # Clear screen first
    print("About to clear screen...")
    time.sleep(1)
    clear_screen()
    
    print("About to delay...")
    time.sleep(0.1)
    
    print("About to start room display...")
    
    # This is EXACTLY the room display logic from the current connect4_client.py
    print(f"{Colors.CYAN}")
    print("")
    print("  .==========================================")
    print("  |        *** BATTLE ARENA DEPLOYED ***    |")
    print("  |         (Now with 73% more fun!)        |")
    print("  +==========================================+")
    print("  |                                          |")
    print("  |        >>> ROOM SPAWNED! <<<            |")
    
    # Format room ID line - this is the suspect line
    room_id = "DEBUG123"
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6  # 6 for "      " prefix
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    
    print(f"DEBUG: room_id_text = '{room_id_text}'")
    print(f"DEBUG: room_id_padding = {room_id_padding}")
    print(f"DEBUG: padding_spaces length = {len(padding_spaces)}")
    print(f"DEBUG: full line = '  |      {room_id_text}{padding_spaces} |'")
    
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

def debug_multiple_displays():
    """Test multiple room displays to see if scattering accumulates"""
    
    for i in range(3):
        print(f"\n=== ROOM DISPLAY {i+1} ===")
        debug_room_display()
        
        if i < 2:
            print("Press Enter for next room display...")
            input()

def main():
    print("CONNECT 4 SCATTERING DEBUG")
    print("=" * 30)
    print("This will replicate the exact room display logic")
    print("to identify what's causing the scattering issue.")
    
    while True:
        print("\nChoose test:")
        print("1. Single room display")
        print("2. Multiple room displays")
        print("3. Exit")
        
        choice = input("Choice (1-3): ")
        
        if choice == '1':
            debug_room_display()
        elif choice == '2':
            debug_multiple_displays()
        elif choice == '3':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()