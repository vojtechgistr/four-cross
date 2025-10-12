#!/usr/bin/env python3

import os
import time

class Colors:
    CYAN = '\033[96m'
    END = '\033[0m'

def test_main_menu_pattern():
    """Test the main menu pattern (that works)"""
    print("=== MAIN MENU PATTERN (WORKS) ===")
    
    for i in range(3):
        print(f"Main menu test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        # EXACT pattern from show_menu()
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

def test_room_display_pattern():
    """Test the room display pattern (now matching main menu)"""
    print("\n=== ROOM DISPLAY PATTERN (NOW MATCHING) ===")
    
    for i in range(3):
        print(f"Room display test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        # EXACT pattern from room_created handler (after fix)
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
        
        time.sleep(1)

def show_pattern_analysis():
    """Show the exact pattern structure"""
    print("\n=== PATTERN ANALYSIS ===")
    print("Both now use IDENTICAL structure:")
    print("1. os.system(f'echo \"{Colors.CYAN}\"')      # Standalone color")
    print("2. os.system('echo \"content\"')              # Pure content")
    print("3. os.system('echo \"more content\"')         # More content") 
    print("4. os.system(f'echo \"content {Colors.END}\"') # Color reset in last line")
    print()
    print("This eliminates any timing or buffering differences!")

if __name__ == "__main__":
    show_pattern_analysis()
    
    input("Press Enter to test main menu pattern...")
    test_main_menu_pattern()
    
    input("Press Enter to test room display pattern...")
    test_room_display_pattern()
    
    print("\n=== COMPARISON COMPLETE ===")
    print("Both patterns should show identical alignment behavior!")