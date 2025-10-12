#!/usr/bin/env python3

import os
import time

# Test mixing print() and os.system() with terminal codes
def test_mixed_output():
    """Test that reproduces the scattering issue"""
    
    print("=== Testing Mixed Output Methods ===")
    
    # Simulate the exact flow from your client
    for i in range(3):
        print(f"\n--- Test Run {i+1} ---")
        
        # First clear (like in room creation)
        os.system('clear')
        time.sleep(0.1)
        
        # Mix os.system outputs with color codes (like banner)
        os.system('echo "\033[96m"')  # CYAN
        os.system('echo "  Terminal Menu"')
        os.system('echo "\033[0m"')  # END
        
        # Then switch to print() with colors (like room display)
        print("\033[96m")  # CYAN
        print("  Room Display using print():")
        print("  |  Room ID: ABC123  |")
        print("  |  Player: RED      |")
        print("\033[0m")  # END
        
        # Back to os.system
        os.system('echo "Back to os.system output"')
        
        time.sleep(1)

    # Test the exact sequence from room_created handler
    print("\n=== Testing Exact Room Creation Sequence ===")
    
    # Clear like in room_created
    os.system('clear')
    time.sleep(0.1)
    
    # Use print like in room_created message handler
    print("\033[96m")
    print("")
    print("  .==========================================")
    print("  |        *** BATTLE ARENA DEPLOYED ***    |")
    print("  |         (Now with 73% more fun!)        |")
    print("  +==========================================+")
    print("  |                                          |")
    print("  |        >>> ROOM SPAWNED! <<<            |")
    print("  |      Secret Code: TESTROOM12345         |")
    print("  |                                          |")
    print("  |  You are: RED (Hot like fire!)         |")
    print("  |                                          |")
    print("  ========================================== \033[0m")
    print("")
    
    time.sleep(2)
    
    # Now continue with os.system calls (like subsequent menu display)
    os.system('echo "Continuing with os.system..."')
    os.system('echo "This might cause positioning issues"')

if __name__ == "__main__":
    test_mixed_output()