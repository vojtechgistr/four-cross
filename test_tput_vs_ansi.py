#!/usr/bin/env python3

import os
import time

def test_ansi_approach():
    """Test with ANSI codes (the problematic approach)"""
    print("=== TESTING ANSI CODES APPROACH ===")
    
    Colors = type('Colors', (), {
        'CYAN': '\033[96m',
        'END': '\033[0m'
    })
    
    for i in range(3):
        print(f"ANSI test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        os.system('echo ""')
        os.system(f'echo "{Colors.CYAN}  .========================================="')
        os.system('echo "  |        *** ANSI CODES TEST ***        |"')
        os.system('echo "  |  This might cause cursor issues       |"')
        os.system('echo "  |      Secret Code: TESTROOM123         |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================= {Colors.END}"')
        os.system('echo ""')
        
        time.sleep(1)

def test_tput_approach():
    """Test with tput (the proper approach)"""
    print("\n=== TESTING TPUT APPROACH ===")
    
    for i in range(3):
        print(f"tput test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        os.system('echo ""')
        os.system('tput setaf 6')  # Set cyan
        os.system('echo "  .========================================="')
        os.system('echo "  |         *** TPUT TEST ***             |"')
        os.system('echo "  |  This should work better              |"')
        os.system('echo "  |      Secret Code: TESTROOM123         |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  ========================================= "')
        os.system('tput sgr0')  # Reset
        os.system('echo ""')
        
        time.sleep(1)

def test_no_colors_approach():
    """Test with no colors at all"""
    print("\n=== TESTING NO COLORS APPROACH ===")
    
    for i in range(3):
        print(f"No colors test {i+1}")
        os.system('clear')
        time.sleep(0.1)
        
        os.system('echo ""')
        os.system('echo "  .========================================="')
        os.system('echo "  |       *** NO COLORS TEST ***         |"')
        os.system('echo "  |  This should definitely work          |"')
        os.system('echo "  |      Secret Code: TESTROOM123         |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  ========================================= "')
        os.system('echo ""')
        
        time.sleep(1)

def side_by_side_comparison():
    """Show all approaches in sequence"""
    print("=== SIDE BY SIDE COMPARISON ===")
    print("Watch for any alignment differences between approaches...")
    
    input("Press Enter to test ANSI codes...")
    test_ansi_approach()
    
    input("Press Enter to test tput...")
    test_tput_approach()
    
    input("Press Enter to test no colors...")
    test_no_colors_approach()
    
    print("\n=== COMPARISON COMPLETE ===")
    print("Which approach showed the most consistent alignment?")

if __name__ == "__main__":
    side_by_side_comparison()