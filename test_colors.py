#!/usr/bin/env python3

import os
import sys

# Add the directory to the Python path so we can import the client
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Colors

def test_colors():
    print("Testing color support in your terminal:")
    print()
    
    os.system(f'echo "{Colors.RED}● RED PIECE{Colors.END}"')
    os.system(f'echo "{Colors.YELLOW}● YELLOW PIECE{Colors.END}"')
    os.system(f'echo "{Colors.GREEN}✅ GREEN TEXT{Colors.END}"')
    os.system(f'echo "{Colors.BLUE}🔵 BLUE TEXT{Colors.END}"')
    os.system(f'echo "{Colors.CYAN}🔷 CYAN TEXT{Colors.END}"')
    os.system(f'echo "{Colors.BOLD}BOLD TEXT{Colors.END}"')
    
    print()
    print("Game board preview:")
    
    # Show a mini board with colored pieces
    os.system('echo "+-------+"')
    os.system(f'echo "|{Colors.RED}●{Colors.END} {Colors.YELLOW}●{Colors.END} ·|"')
    os.system(f'echo "|{Colors.YELLOW}●{Colors.END} {Colors.RED}●{Colors.END} ·|"')
    os.system(f'echo "|{Colors.RED}●{Colors.END} {Colors.YELLOW}●{Colors.END} {Colors.RED}●{Colors.END}|"')
    os.system('echo "+-------+"')
    
    print()
    print("If you see colors above, your terminal supports colors!")
    print("If not, colors will be displayed as plain text.")

if __name__ == "__main__":
    test_colors()