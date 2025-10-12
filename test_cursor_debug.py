#!/usr/bin/env python3

import os
import time

def test_ansi_cursor_issues():
    """Test if ANSI codes in os.system cause cursor positioning issues"""
    
    print("=== TESTING CURSOR POSITIONING ISSUES ===")
    
    # Test 1: No ANSI codes at all
    print("\n1. TEST: No ANSI codes (should be perfect)")
    for i in range(3):
        os.system('clear')
        os.system('echo ""')
        os.system('echo "  .========================================"')
        os.system('echo "  |       NO COLORS - TEST 1           |"')
        os.system('echo "  |  This should always be aligned     |"')
        os.system('echo "  ========================================"')
        time.sleep(1)
    
    # Test 2: ANSI codes embedded in os.system
    print("\n2. TEST: ANSI codes in os.system (potential issue)")
    Colors = type('Colors', (), {
        'CYAN': '\033[96m',
        'END': '\033[0m'
    })
    
    for i in range(3):
        os.system('clear')
        os.system('echo ""')
        os.system(f'echo "{Colors.CYAN}  .========================================"')
        os.system('echo "  |      ANSI IN OS.SYSTEM - TEST 2     |"')
        os.system('echo "  |  This might cause cursor issues    |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        time.sleep(1)
    
    # Test 3: Use tput for colors instead of ANSI
    print("\n3. TEST: Using tput instead of ANSI codes")
    for i in range(3):
        os.system('clear')
        os.system('echo ""')
        os.system('tput setaf 6')  # Set foreground to cyan
        os.system('echo "  .========================================"')
        os.system('echo "  |       USING TPUT - TEST 3          |"')
        os.system('echo "  |  This might work better             |"')
        os.system('echo "  ========================================"')
        os.system('tput sgr0')  # Reset all attributes
        time.sleep(1)
    
    # Test 4: Use printf instead of echo for ANSI codes
    print("\n4. TEST: Using printf instead of echo")
    for i in range(3):
        os.system('clear')
        os.system('printf "\\n"')
        os.system(f'printf "{Colors.CYAN}  .========================================\\n"')
        os.system('printf "  |       USING PRINTF - TEST 4         |\\n"')
        os.system('printf "  |  This might handle ANSI better      |\\n"')
        os.system(f'printf "  ======================================== {Colors.END}\\n"')
        time.sleep(1)
    
    print("\n=== CURSOR TESTS COMPLETE ===")
    print("Check which method shows consistent alignment across all 3 iterations")

if __name__ == "__main__":
    test_ansi_cursor_issues()