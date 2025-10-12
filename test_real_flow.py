#!/usr/bin/env python3

import subprocess
import time
import sys
import os
import signal
import pty
import select
import re

class RealFlowTest:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.all_output = ""
        
    def start_with_play_script(self):
        self.master_fd, slave_fd = pty.openpty()
        
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        
        print("Starting with play.sh script to simulate real user flow...")
        self.process = subprocess.Popen(
            ['bash', 'play.sh'],
            stdin=slave_fd,
            stdout=slave_fd,
            stderr=slave_fd,
            env=env,
            cwd='/home/bert/Documents/dev/four-cross',
            preexec_fn=os.setsid
        )
        
        os.close(slave_fd)
        return True
    
    def read_output(self, timeout=3, verbose=False):
        output = ""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if select.select([self.master_fd], [], [], 0.1)[0]:
                try:
                    data = os.read(self.master_fd, 4096)
                    if data:
                        chunk = data.decode('utf-8', errors='ignore')
                        output += chunk
                        self.all_output += chunk
                        if verbose:
                            print(f"[READ] {repr(chunk)}")
                    else:
                        break
                except OSError:
                    break
            else:
                if output and time.time() - start_time > 0.5:
                    break
        
        return output
    
    def send_input(self, text, verbose=False):
        if self.master_fd:
            if verbose:
                print(f"[SEND] {repr(text)}")
            os.write(self.master_fd, text.encode())
            time.sleep(0.1)
    
    def simulate_user_flow(self):
        """Simulate exactly what the user described"""
        print("=== SIMULATING REAL USER FLOW ===\n")
        
        # Start with play.sh
        self.start_with_play_script()
        time.sleep(2)
        
        # Read initial output
        print("1. Reading startup output...")
        startup_output = self.read_output(3, verbose=True)
        print("STARTUP OUTPUT:")
        print(repr(startup_output))
        print("FORMATTED STARTUP:")
        print(startup_output)
        
        # Handle initial prompts
        if "Enter server host" in startup_output:
            print("\n2. Sending localhost (Enter)...")
            self.send_input('\n', verbose=True)
            time.sleep(0.5)
        
        host_output = self.read_output(2)
        print("HOST OUTPUT:")
        print(repr(host_output))
        
        if "Enter server port" in host_output:
            print("\n3. Sending port 8765 (Enter)...")
            self.send_input('\n', verbose=True)
            time.sleep(2)
        
        # Read main menu
        print("\n4. Reading main menu...")
        menu_output = self.read_output(3, verbose=True)
        print("MAIN MENU OUTPUT:")
        print(repr(menu_output))
        print("FORMATTED MENU:")
        print(menu_output)
        
        # Select option 1 (room creation)
        print("\n5. Selecting option 1 (room creation)...")
        self.send_input('1', verbose=True)
        time.sleep(1)
        
        # Read name prompt
        name_prompt_output = self.read_output(2, verbose=True)
        print("NAME PROMPT OUTPUT:")
        print(repr(name_prompt_output))
        print("FORMATTED NAME PROMPT:")
        print(name_prompt_output)
        
        # Enter name
        print("\n6. Entering test name...")
        self.send_input('TestUser\n', verbose=True)
        time.sleep(3)
        
        # This is where the scattering should appear - read the room display
        print("\n7. Reading room display (this is where scattering occurs)...")
        room_output = self.read_output(5, verbose=True)
        print("ROOM DISPLAY OUTPUT:")
        print(repr(room_output))
        print("FORMATTED ROOM DISPLAY:")
        print(room_output)
        
        # Analyze the scattering
        self.analyze_scattering(room_output)
        
        # Quit to clean up
        print("\n8. Quitting...")
        self.send_input('q', verbose=True)
        time.sleep(2)
        
        return room_output
    
    def analyze_scattering(self, output):
        """Analyze the room display for scattering issues"""
        print("\n" + "="*60)
        print("SCATTERING ANALYSIS")
        print("="*60)
        
        lines = output.split('\n')
        issues = []
        
        print("Line-by-line analysis:")
        for i, line in enumerate(lines):
            clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line).replace('\r', '')
            
            if clean_line.strip():  # Only analyze non-empty lines
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i:2d}: {leading_spaces:2d} spaces | {repr(line[:60])}...")
                
                # Check for specific elements
                if 'BATTLE ARENA DEPLOYED' in clean_line:
                    if leading_spaces != 2:
                        issues.append(f"Line {i}: BATTLE ARENA has {leading_spaces} leading spaces (expected 2)")
                
                if 'Secret Code:' in clean_line:
                    if leading_spaces != 2:
                        issues.append(f"Line {i}: Secret Code has {leading_spaces} leading spaces (expected 2)")
                
                if clean_line.startswith('|') and clean_line.endswith('|'):
                    if leading_spaces != 2:
                        issues.append(f"Line {i}: Border line has {leading_spaces} leading spaces (expected 2)")
        
        print(f"\nISSUES FOUND: {len(issues)}")
        for issue in issues:
            print(f"  ❌ {issue}")
        
        if not issues:
            print("  ✅ No obvious scattering detected in analysis")
    
    def save_full_analysis(self):
        """Save complete output for debugging"""
        with open('/home/bert/Documents/dev/four-cross/real_flow_debug.log', 'w') as f:
            f.write("Real User Flow Simulation Debug Log\n")
            f.write("=" * 50 + "\n\n")
            f.write("Complete captured output:\n")
            f.write(self.all_output)
        
        print("Complete debug log saved to: real_flow_debug.log")
    
    def cleanup(self):
        if self.process:
            try:
                # Try to exit gracefully
                self.send_input('5')
                time.sleep(0.5)
                
                if self.process.poll() is None:
                    os.killpg(os.getpgid(self.process.pid), signal.SIGTERM)
                    time.sleep(1)
                    
                    if self.process.poll() is None:
                        os.killpg(os.getpgid(self.process.pid), signal.SIGKILL)
            except:
                pass
        
        if self.master_fd:
            try:
                os.close(self.master_fd)
            except:
                pass

def main():
    tester = RealFlowTest()
    
    try:
        # Simulate the exact user flow described
        room_output = tester.simulate_user_flow()
        
        # Save debug information
        tester.save_full_analysis()
        
        print("\n" + "="*60)
        print("REAL FLOW SIMULATION COMPLETE")
        print("="*60)
        print("Check real_flow_debug.log for complete output details")
        
        # Ask user to verify the results
        print(f"\nWas scattering visible in the room display above?")
        print(f"The complete output has been saved for detailed analysis.")
        
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
        tester.cleanup()
        sys.exit(1)
    except Exception as e:
        print(f"Test error: {e}")
        import traceback
        traceback.print_exc()
        tester.cleanup()
        sys.exit(1)
    finally:
        tester.cleanup()

if __name__ == "__main__":
    main()