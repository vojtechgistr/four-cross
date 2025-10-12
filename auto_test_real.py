#!/usr/bin/env python3

import subprocess
import time
import sys
import os

def run_real_test():
    print("=== RUNNING ACTUAL play.sh TO REPRODUCE SCATTERING ===")
    print("This will run the actual play.sh script and simulate user inputs")
    print("to see the REAL scattering issue that you're experiencing.")
    
    # Create input sequence
    inputs = [
        "\n",           # localhost (Enter)
        "\n",           # port 8765 (Enter)  
        "1",            # Choose option 1 (Create room)
        "TestUser\n",   # Enter name
        "q",            # Quit after seeing the room display
        "5"             # Exit the program
    ]
    
    # Join all inputs
    input_sequence = "".join(inputs)
    
    print(f"Input sequence to send: {repr(input_sequence)}")
    print("\nStarting play.sh...")
    
    try:
        # Run play.sh with the input sequence
        process = subprocess.Popen(
            ['./play.sh'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            cwd='/home/bert/Documents/dev/four-cross'
        )
        
        # Send all inputs and get output
        output, _ = process.communicate(input=input_sequence, timeout=30)
        
        print("=== ACTUAL OUTPUT FROM play.sh ===")
        print(output)
        print("=== END OUTPUT ===")
        
        # Analyze the output for scattering
        print("\n=== SCATTERING ANALYSIS ===")
        lines = output.split('\n')
        
        room_display_started = False
        issues_found = []
        
        for i, line in enumerate(lines):
            # Look for the start of room display
            if 'BATTLE ARENA DEPLOYED' in line:
                room_display_started = True
                print(f"Room display starts at line {i}")
            
            # Analyze lines in the room display
            if room_display_started and ('|' in line or '=' in line or '+' in line):
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i}: {leading_spaces} spaces | {repr(line[:50])}...")
                
                # Check if this line should have 2 leading spaces
                if line.strip().startswith('.') or line.strip().startswith('|') or line.strip().startswith('+') or line.strip().startswith('='):
                    if leading_spaces != 2:
                        issues_found.append(f"Line {i}: Expected 2 spaces, got {leading_spaces}")
            
            # Stop analyzing after room display ends
            if room_display_started and line.strip().startswith('>>>'):
                break
        
        if issues_found:
            print(f"\n❌ SCATTERING CONFIRMED - {len(issues_found)} issues found:")
            for issue in issues_found:
                print(f"  {issue}")
        else:
            print("\n✅ No scattering detected in this run")
        
        return len(issues_found) > 0
        
    except subprocess.TimeoutExpired:
        print("❌ Process timed out")
        process.kill()
        return True
    except Exception as e:
        print(f"❌ Error running test: {e}")
        return True

def main():
    print("REAL SCATTERING REPRODUCTION TEST")
    print("=" * 50)
    print("This will run your actual play.sh script to see the real scattering issue.")
    
    scattering_found = run_real_test()
    
    if scattering_found:
        print("\n🚨 SCATTERING ISSUE CONFIRMED")
        print("The issue is still present in the actual game.")
        print("Need to investigate further to find the real cause.")
    else:
        print("\n✅ NO SCATTERING DETECTED")
        print("The issue appears to be resolved.")

if __name__ == "__main__":
    main()