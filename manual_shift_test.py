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

def show_room_display(room_id, room_num):
    """Simulate the room display that should appear after the fix"""
    clear_screen()
    
    # This replicates the exact room display logic from the fixed code
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo ""')
    os.system('echo "  .=========================================="')
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    os.system('echo "  +==========================================+"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    
    # Format room ID line - need exactly 40 chars inside ||
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6  # 6 for "      " prefix
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
    os.system('echo "  |                                          |"')
    
    os.system(f'echo "  |  You are: {Colors.RED}●{Colors.END}{Colors.CYAN} (RED) (Hot like fire!)      |"')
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
    
    print(f"\n{Colors.BOLD}{Colors.WHITE}Room Display #{room_num} - Check alignment{Colors.END}")

def show_waiting_message():
    """Simulate the waiting message that appears before room display"""
    clear_screen()
    # This replicates the fixed create_room_flow logic
    os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
    os.system('echo "Play with friends in real-time!"')
    os.system('echo ""')
    os.system('echo "Creating room..."')
    os.system('echo "Please wait..."')
    
    print(f"\n{Colors.BOLD}{Colors.WHITE}Waiting message (fixed version){Colors.END}")

def main():
    print(f"{Colors.BOLD}{Colors.CYAN}=== MANUAL SHIFT VERIFICATION TEST ==={Colors.END}")
    print("\nThis test simulates the room creation flow to verify the shift fix.")
    print("Watch carefully for any incremental shifting in the displays.")
    print(f"\n{Colors.YELLOW}Press Enter to continue through each display...{Colors.END}")
    input()
    
    # Test the waiting message
    print("1. Testing waiting message display...")
    time.sleep(1)
    show_waiting_message()
    input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.END}")
    
    # Test multiple room displays
    room_ids = ["TEST1234", "ABCD5678", "XYZU9012"]
    
    for i, room_id in enumerate(room_ids, 1):
        print(f"{i+1}. Testing room display #{i}...")
        time.sleep(1)
        show_room_display(room_id, i)
        input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.END}")
    
    # Final comparison
    clear_screen()
    print(f"{Colors.BOLD}{Colors.GREEN}=== MANUAL VERIFICATION COMPLETE ==={Colors.END}")
    print("\nIf you saw the following, the fix is working:")
    print(f"  {Colors.GREEN}✓{Colors.END} All room displays aligned consistently")
    print(f"  {Colors.GREEN}✓{Colors.END} No incremental shift to the right")  
    print(f"  {Colors.GREEN}✓{Colors.END} All borders properly formed")
    print(f"  {Colors.GREEN}✓{Colors.END} Secret Code lines have consistent padding")
    
    print("\nIf you saw shifting/misalignment, the issue persists.")
    
    print(f"\n{Colors.BOLD}Key Fix Applied:{Colors.END}")
    print("- Replaced mixed print()/os.system() calls with consistent os.system()")
    print("- Removed problematic output in create_room_flow() and ai_game_flow()")
    print("- Ensured all display functions use the same output method")

if __name__ == "__main__":
    main()