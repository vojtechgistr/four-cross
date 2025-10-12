#!/usr/bin/env python3

import os
import time

# Test the consistent os.system() approach
def test_consistent_output():
    """Test that all output uses os.system consistently"""
    
    print("=== Testing Consistent Output (All os.system) ===")
    
    # Simulate multiple room creation flows
    for i in range(3):
        print(f"\n--- Test Run {i+1} ---")
        
        # Clear like in actual client
        os.system('clear')
        time.sleep(0.1)
        
        # Simulate banner (already consistent)
        os.system('echo "\033[96m"')  # CYAN
        os.system('echo "   CONNECT 4 - BATTLE ARENA"')
        os.system('echo "   Ready for epic battles!"')
        os.system('echo "\033[0m"')  # END
        
        # Simulate room display (now consistent with os.system)
        os.system('echo "\033[96m"')
        os.system('echo ""')
        os.system('echo "  .=========================================="')
        os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
        os.system('echo "  +==========================================+"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
        os.system('echo "  |      Secret Code: TESTROOM12345         |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  |  You are: RED (Hot like fire!)         |"')
        os.system('echo "  |                                          |"')
        os.system('echo "  ========================================== \033[0m"')
        os.system('echo ""')
        
        # Continue with consistent output
        os.system('echo "All output now uses os.system - consistent!"')
        
        time.sleep(1)
    
    print("\n=== Test Complete ===")
    print("If alignment looks perfect across all runs, the fix worked!")

if __name__ == "__main__":
    test_consistent_output()