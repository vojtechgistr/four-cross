#!/usr/bin/env python3

import subprocess
import os
import signal
import time

def test_actual_script():
    """Test the actual play.sh script with the fix"""
    print("=== FINAL VALIDATION TEST ===")
    print("Testing the ACTUAL play.sh script with room creation...")
    print("This simulates exactly what you experience interactively.")
    print()
    
    # Make sure server is running
    print("1. Starting server...")
    server_process = subprocess.Popen(
        ['bash', '-c', 'cd /home/bert/Documents/dev/four-cross && source connect4_env/bin/activate && python3 connect4_server.py'],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    time.sleep(2)  # Give server time to start
    
    try:
        print("2. Running play.sh with room creation flow...")
        
        # Create input that mimics user interaction:
        # - localhost (Enter for default)
        # - 8765 (Enter for default) 
        # - 1 (create room)
        # - TestUser (player name)
        # - q (quit from room)
        input_sequence = "\n\n1\nTestUser\nq\n"
        
        # Run the actual play.sh
        process = subprocess.Popen(
            ['bash', './play.sh'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd='/home/bert/Documents/dev/four-cross'
        )
        
        try:
            stdout, stderr = process.communicate(input=input_sequence, timeout=10)
            
            print("3. Analyzing output for scattering...")
            
            # Look for the room display section
            lines = stdout.split('\n')
            room_section = []
            capturing = False
            
            for line in lines:
                if "BATTLE ARENA DEPLOYED" in line:
                    capturing = True
                    room_section.append(line)
                elif capturing:
                    room_section.append(line)
                    if "==========" in line and not line.strip().startswith('.') and not line.strip().startswith('+'):
                        break
            
            print("4. Room Display Output:")
            print("=" * 50)
            for line in room_section:
                print(repr(line))  # Show exact spacing
            print("=" * 50)
            
            # Check alignment
            content_lines = [line for line in room_section if line.strip().startswith('|')]
            if content_lines:
                first_indent = len(content_lines[0]) - len(content_lines[0].lstrip())
                all_consistent = all(
                    len(line) - len(line.lstrip()) == first_indent 
                    for line in content_lines
                )
                
                if all_consistent:
                    print(f"✅ SUCCESS: All lines have consistent {first_indent} leading spaces")
                    print("✅ NO SCATTERING DETECTED!")
                    print("✅ The fix appears to be working!")
                else:
                    print("❌ SCATTERING STILL PRESENT")
                    for i, line in enumerate(content_lines):
                        indent = len(line) - len(line.lstrip())
                        print(f"   Line {i+1}: {indent} spaces - {repr(line)}")
            else:
                print("❌ Could not find room content lines")
                
        except subprocess.TimeoutExpired:
            print("❌ Script timed out")
            process.kill()
            
    finally:
        # Clean up server
        print("\n5. Cleaning up server...")
        server_process.terminate()
        try:
            server_process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            server_process.kill()
    
    print("\n=== VALIDATION COMPLETE ===")

if __name__ == "__main__":
    test_actual_script()