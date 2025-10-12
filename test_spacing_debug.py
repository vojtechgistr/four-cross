#!/usr/bin/env python3

import os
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

def test_room_display_step_by_step():
    """Test each line of the room display to see where spacing gets added"""
    print("=== TESTING ROOM DISPLAY LINE BY LINE ===")
    print("This will show each line as it's output to identify where extra spacing comes from")
    input("Press Enter to start...")
    
    clear_screen()
    
    # Set the color first
    print("Setting CYAN color...")
    os.system(f'echo "{Colors.CYAN}"')
    input("Press Enter to continue...")
    
    # Empty line
    print("Adding empty line...")
    os.system('echo ""')
    input("Press Enter to continue...")
    
    # Top border
    print("Adding top border...")
    os.system('echo "  .=========================================="')
    input("Press Enter to continue...")
    
    # Header line
    print("Adding header line...")
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    input("Press Enter to continue...")
    
    # Subtitle line  
    print("Adding subtitle line...")
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    input("Press Enter to continue...")
    
    # Separator line
    print("Adding separator line...")
    os.system('echo "  +==========================================+"')
    input("Press Enter to continue...")
    
    # Empty content line
    print("Adding empty content line...")
    os.system('echo "  |                                          |"')
    input("Press Enter to continue...")
    
    # Room spawned line
    print("Adding room spawned line...")
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    input("Press Enter to continue...")
    
    # Secret code line (this is where things might go wrong)
    print("Adding secret code line...")
    room_id = "TEST1234"
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    
    print(f"Room ID text: '{room_id_text}'")
    print(f"Padding calculation: 40 - {len(room_id_text)} - 6 = {room_id_padding}")
    print(f"Padding spaces: '{padding_spaces}' (length: {len(padding_spaces)})")
    
    line_to_output = f"  |      {room_id_text}{padding_spaces} |"
    print(f"Complete line: '{line_to_output}' (length: {len(line_to_output)})")
    os.system(f'echo "{line_to_output}"')
    input("Press Enter to continue...")
    
    # Continue with remaining lines
    print("Adding remaining lines...")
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
    
    print("Adding bottom border...")
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')
    
    print("\n=== LINE BY LINE TEST COMPLETE ===")
    print("Did you notice where the spacing started to go wrong?")

def test_simple_echo_sequence():
    """Test if the issue is with echo itself or something else"""
    print("\n=== TESTING SIMPLE ECHO SEQUENCE ===")
    input("Press Enter to start...")
    
    clear_screen()
    
    print("Testing 10 identical lines to see if spacing accumulates...")
    for i in range(10):
        print(f"Line {i+1}:")
        os.system('echo "  |  This is a test line                     |"')
        time.sleep(0.2)
    
    print("\n=== SIMPLE ECHO TEST COMPLETE ===")
    print("Did the lines stay aligned or did they drift?")

def test_color_impact():
    """Test if color codes are causing the issue"""
    print("\n=== TESTING COLOR IMPACT ===")
    input("Press Enter to start...")
    
    clear_screen()
    
    print("Testing with color codes:")
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  |  Line with color active                  |"')
    os.system('echo "  |  Second line with color active          |"')
    os.system('echo "  |  Third line with color active           |"')
    os.system(f'echo "{Colors.END}"')
    
    print("\nTesting without color codes:")
    os.system('echo "  |  Line without color                     |"')
    os.system('echo "  |  Second line without color              |"')
    os.system('echo "  |  Third line without color               |"')
    
    print("\n=== COLOR IMPACT TEST COMPLETE ===")

def main():
    print("CONNECT 4 SPACING DEBUG TOOL")
    print("============================")
    print("This tool will help identify what's causing the incremental spacing issue.")
    print()
    
    while True:
        print("Choose a test:")
        print("1. Test room display line by line")
        print("2. Test simple echo sequence")
        print("3. Test color impact")
        print("4. Exit")
        
        choice = input("\nChoice (1-4): ")
        
        if choice == '1':
            test_room_display_step_by_step()
        elif choice == '2':
            test_simple_echo_sequence()
        elif choice == '3':
            test_color_impact()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()