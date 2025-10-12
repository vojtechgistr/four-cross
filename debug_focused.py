#!/usr/bin/env python3

import os
import asyncio
import time

# The actual Colors class from connect4_client.py
class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'

def test_exact_menu_code():
    """Copy EXACTLY what show_menu() does"""
    print("=== EXACT MAIN MENU CODE (WORKING) ===")
    
    # Clear and print banner exactly like show_menu()
    os.system('clear')
    
    # print_banner() equivalent
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo ""')
    os.system('echo "   _____ _____ _   _ _   _ _____ _____ _____   _  _  "')
    os.system(f'echo "{Colors.END}"')
    
    # The menu part that works
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  .----------------------------------------."')
    os.system('echo "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"')
    os.system('echo "  +========================================+"')
    os.system('echo "  |                                        |"')
    os.system('echo "  |  1. Spawn New Battle Arena             |"')
    os.system('echo "  |  2. Hack Into Friend\'s Game            |"')
    os.system(f'echo "  ---------------------------------------- {Colors.END}"')
    os.system('echo ""')
    
    time.sleep(3)

async def test_exact_room_code():
    """Copy EXACTLY what room_created handler does"""
    print("=== EXACT ROOM HANDLER CODE (BROKEN) ===")
    
    room_id = "TEST123"
    player_color = "red"
    
    # Clear screen for room display
    os.system('clear')
    
    # Small delay to ensure clean display
    await asyncio.sleep(0.1)
    
    # Room creation display - EXACT copy from handler
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo ""')
    os.system('echo "  .=========================================="')
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    os.system('echo "  +==========================================+"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    
    # Format room ID line - EXACT copy
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6  # 6 for "      " prefix
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
    os.system('echo "  |                                          |"')
    
    # Format player line
    if player_color == 'red':
        os.system('echo "  |  You are: RED (Hot like fire!)         |"')
    else:
        os.system('echo "  |  You are: YELLOW (Bright like sun!)    |"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |  Slide this code to your friends like   |"')
    os.system('echo "  |  you\'re dealing cards in Vegas!         |"')
    os.system('echo "  |                                          |"')
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')
    
    time.sleep(3)

def test_identical_sync_version():
    """Make room display sync like menu to test if async is the issue"""
    print("=== ROOM DISPLAY BUT SYNCHRONOUS ===")
    
    room_id = "TEST123"
    
    # Clear screen  
    os.system('clear')
    
    # NO await here - make it synchronous like menu
    time.sleep(0.1)
    
    # EXACT same commands as async version
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo ""')
    os.system('echo "  .=========================================="')
    os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
    os.system('echo "  |         (Now with 73% more fun!)        |"')
    os.system('echo "  +==========================================+"')
    os.system('echo "  |                                          |"')
    os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
    
    # Format room ID line
    room_id_text = f"Secret Code: {room_id}"
    room_id_padding = 40 - len(room_id_text) - 6
    padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
    os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
    os.system('echo "  |                                          |"')
    
    os.system('echo "  |  You are: RED (Hot like fire!)         |"')
    os.system('echo "  |                                          |"')
    os.system(f'echo "  ========================================== {Colors.END}"')
    os.system('echo ""')
    
    time.sleep(3)

def analyze_strings():
    """Analyze the exact strings being used"""
    print("=== STRING ANALYSIS ===")
    
    # Menu strings (working)
    menu_start = "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"
    menu_item = "  |  1. Spawn New Battle Arena             |"
    
    # Room strings (broken)
    room_start = "  |        *** BATTLE ARENA DEPLOYED ***    |"
    room_item = "  |  You are: RED (Hot like fire!)         |"
    
    print("MENU STRINGS:")
    print(f"Start: {repr(menu_start)} len={len(menu_start)}")
    print(f"Item:  {repr(menu_item)} len={len(menu_item)}")
    
    print("\nROOM STRINGS:")
    print(f"Start: {repr(room_start)} len={len(room_start)}")  
    print(f"Item:  {repr(room_item)} len={len(room_item)}")
    
    print("\nFIRST 10 CHARS:")
    print(f"Menu: {[hex(ord(c)) for c in menu_start[:10]]}")
    print(f"Room: {[hex(ord(c)) for c in room_start[:10]]}")

async def main():
    analyze_strings()
    
    input("\nTest 1: Exact menu code (should work)...")
    test_exact_menu_code()
    
    input("\nTest 2: Exact room code (should scatter)...")
    await test_exact_room_code()
    
    input("\nTest 3: Room code but sync (test if async is issue)...")
    test_identical_sync_version()
    
    print("\nANALYSIS:")
    print("1. If Test 1 works and Test 2 scatters - confirms the bug")
    print("2. If Test 3 works but Test 2 scatters - async is the issue")
    print("3. If all scatter - it's something else entirely")

if __name__ == "__main__":
    asyncio.run(main())