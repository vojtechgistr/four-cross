#!/usr/bin/env python3

import os
import time

class Colors:
    CYAN = '\033[96m'
    END = '\033[0m'

def test_problematic_pattern():
    """Test the PROBLEMATIC pattern that causes scattering"""
    print("=== TESTING PROBLEMATIC PATTERN ===")
    print("(Standalone color codes - like old room display)")
    
    for i in range(3):
        print(f"\n--- Test {i+1} ---")
        os.system('clear')
        time.sleep(0.1)
        
        # PROBLEMATIC: Standalone color code command
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "  .========================================"')
        os.system('echo "  |        PROBLEMATIC PATTERN         |"')
        os.system('echo "  |  This might cause scattering!      |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
        
        time.sleep(1)

def test_working_pattern():
    """Test the WORKING pattern from main menu"""
    print("\n=== TESTING WORKING PATTERN ===")
    print("(Embedded color codes - like main/help menu)")
    
    for i in range(3):
        print(f"\n--- Test {i+1} ---")
        os.system('clear')
        time.sleep(0.1)
        
        # WORKING: Color code embedded within first echo command
        os.system('echo ""')
        os.system(f'echo "{Colors.CYAN}  .========================================"')
        os.system('echo "  |          WORKING PATTERN           |"')
        os.system('echo "  |  This should be perfectly aligned! |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
        
        time.sleep(1)

def side_by_side_test():
    """Show the exact difference"""
    print("\n=== SIDE BY SIDE COMPARISON ===")
    
    os.system('clear')
    print("PROBLEMATIC (causes scattering):")
    print("  os.system(f'echo \"{Colors.CYAN}\"')  # <-- STANDALONE")
    print("  os.system('echo \"content\"')")
    print()
    print("WORKING (no scattering):")
    print("  os.system(f'echo \"{Colors.CYAN}content\"')  # <-- EMBEDDED")
    print()
    input("Press Enter to see visual test...")

if __name__ == "__main__":
    side_by_side_test()
    test_problematic_pattern()
    test_working_pattern()