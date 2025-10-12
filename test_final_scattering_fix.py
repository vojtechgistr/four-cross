#!/usr/bin/env python3

import subprocess
import time
import os

def test_room_creation_fix():
    """Test the final fix for room creation scattering"""
    
    print("=== FINAL SCATTERING FIX TEST ===")
    print("This test simulates exactly what the user experiences:")
    print("1. Run play.sh")
    print("2. Select option 1 (room creation)")
    print("3. Enter a name")
    print("4. Observe room display for scattering")
    print()
    
    # Create input simulation
    input_sequence = "1\nTestPlayer\nq\n"
    
    # Run the actual play.sh script
    try:
        print("Running ./play.sh with simulated input...")
        
        process = subprocess.Popen(
            ['bash', './play.sh'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd='/home/bert/Documents/dev/four-cross'
        )
        
        # Send input and wait
        stdout, stderr = process.communicate(input=input_sequence, timeout=15)
        
        print("=== CAPTURED OUTPUT ===")
        print(stdout)
        
        if stderr:
            print("=== ERROR OUTPUT ===")
            print(stderr)
        
        # Analyze for consistent spacing
        lines = stdout.split('\n')
        room_display_lines = []
        in_room_display = False
        
        for line in lines:
            if "BATTLE ARENA DEPLOYED" in line:
                in_room_display = True
            elif in_room_display and line.strip().startswith('|'):
                room_display_lines.append(line)
            elif in_room_display and "==========" in line and not line.strip().startswith('.'):
                break
        
        print("\n=== ROOM DISPLAY ALIGNMENT ANALYSIS ===")
        if room_display_lines:
            for i, line in enumerate(room_display_lines):
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i+1}: {leading_spaces} leading spaces - '{line}'")
            
            # Check for consistent spacing
            if room_display_lines:
                expected_spaces = len(room_display_lines[0]) - len(room_display_lines[0].lstrip())
                consistent = all(
                    len(line) - len(line.lstrip()) == expected_spaces 
                    for line in room_display_lines 
                    if line.strip().startswith('|')
                )
                
                if consistent:
                    print(f"✅ SUCCESS: All room display lines have consistent {expected_spaces} leading spaces!")
                    print("✅ SCATTERING ISSUE APPEARS TO BE FIXED!")
                else:
                    print("❌ ISSUE: Inconsistent spacing detected")
            else:
                print("❌ No room display lines found in output")
        else:
            print("❌ Could not find room display in output")
        
    except subprocess.TimeoutExpired:
        print("❌ Test timed out - this might indicate the script hung")
        process.kill()
    except Exception as e:
        print(f"❌ Test error: {e}")
    
    print("\n=== TEST COMPLETE ===")

if __name__ == "__main__":
    test_room_creation_fix()