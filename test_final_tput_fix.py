#!/usr/bin/env python3

import subprocess
import time
import sys
import select

def test_interactive_play():
    """Test the actual play.sh with our tput fix"""
    print("=== FINAL TPUT FIX TEST ===")
    print("This will run the actual play.sh script!")
    print("INSTRUCTIONS:")
    print("1. Watch for the main menu to appear")
    print("2. Press '1' to create a room") 
    print("3. Enter any name when prompted")
    print("4. Observe the room display - check for scattering!")
    print("5. Press 'q' to quit back to menu")
    print("6. Press '5' to exit completely")
    print()
    
    ready = input("Ready to test? Press Enter to start play.sh or 'n' to skip: ")
    if ready.lower().startswith('n'):
        print("Test skipped.")
        return
    
    print("\n🚀 LAUNCHING PLAY.SH...")
    print("=" * 50)
    
    # Run play.sh in interactive mode
    try:
        # Start the process but don't capture stdout so user can see real-time output
        process = subprocess.Popen(
            ['bash', './play.sh'],
            cwd='/home/bert/Documents/dev/four-cross'
        )
        
        # Wait for it to complete
        process.wait()
        
        print("\n=" * 50)
        print("✅ play.sh session completed!")
        print()
        print("ANALYSIS:")
        print("- Did the main menu display correctly?")
        print("- When you created a room, was the room display perfectly aligned?")
        print("- Did you notice any incremental shifting or scattering?")
        print()
        
        verdict = input("Was the room display properly aligned? (y/n): ")
        if verdict.lower().startswith('y'):
            print("🎉 SUCCESS! The tput fix appears to have resolved the scattering issue!")
        else:
            print("❌ The issue persists. May need further investigation.")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        try:
            process.terminate()
        except:
            pass
    except Exception as e:
        print(f"❌ Error running test: {e}")

def alternative_test():
    """Alternative test using expect-like behavior"""
    print("\n=== ALTERNATIVE AUTOMATED TEST ===")
    print("Running automated room creation test...")
    
    try:
        # Set up the input sequence
        input_data = "\n\n1\nTestPlayer\nq\n5\n"
        
        # Run with timeout to prevent hanging
        process = subprocess.Popen(
            ['timeout', '10s', 'bash', './play.sh'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd='/home/bert/Documents/dev/four-cross'
        )
        
        # Send input and get output
        stdout, stderr = process.communicate(input=input_data)
        
        print("📊 CAPTURED OUTPUT:")
        print("-" * 30)
        print(stdout[-1000:])  # Show last 1000 chars
        print("-" * 30)
        
        # Check for room display
        if "BATTLE ARENA DEPLOYED" in stdout:
            print("✅ Room creation flow executed successfully")
            
            # Check for consistent spacing in room display
            lines = stdout.split('\n')
            room_lines = []
            capturing = False
            
            for line in lines:
                if "BATTLE ARENA DEPLOYED" in line:
                    capturing = True
                elif capturing and line.strip().startswith('|'):
                    room_lines.append(line)
                elif capturing and "==========" in line and not line.strip().startswith('.'):
                    break
            
            if room_lines:
                first_indent = len(room_lines[0]) - len(room_lines[0].lstrip())
                consistent = all(
                    len(line) - len(line.lstrip()) == first_indent 
                    for line in room_lines if line.strip().startswith('|')
                )
                
                if consistent:
                    print(f"✅ All room display lines have consistent {first_indent} spaces")
                    print("✅ NO SCATTERING DETECTED with tput approach!")
                else:
                    print("❌ Inconsistent spacing still detected")
                    for line in room_lines[:3]:  # Show first 3 lines
                        indent = len(line) - len(line.lstrip())
                        print(f"   {indent} spaces: {line}")
            else:
                print("⚠️  Could not analyze room display lines")
        else:
            print("❌ Room creation flow not detected in output")
            
    except Exception as e:
        print(f"❌ Automated test error: {e}")

if __name__ == "__main__":
    print("FINAL VALIDATION: TPUT FIX FOR ROOM DISPLAY SCATTERING")
    print("=" * 60)
    
    choice = input("Choose test type:\n1. Interactive test (you control)\n2. Automated test\n3. Both\nChoice (1/2/3): ")
    
    if choice in ['1', '3']:
        test_interactive_play()
    
    if choice in ['2', '3']:
        alternative_test()
    
    print("\n🏁 TESTING COMPLETE!")
    print("The tput approach should provide more stable terminal output.")