#!/usr/bin/env python3

import subprocess
import time
import sys
import os
import signal
import pty
import select
import threading

class RealRenderingTest:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.all_output = ""
        
    def start_client(self):
        self.master_fd, slave_fd = pty.openpty()
        
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        
        print("Starting real Connect4 client...")
        self.process = subprocess.Popen(
            ['bash', '-c', 'cd /home/bert/Documents/dev/four-cross && source connect4_env/bin/activate && python3 connect4_client.py'],
            stdin=slave_fd,
            stdout=slave_fd,
            stderr=slave_fd,
            env=env,
            preexec_fn=os.setsid
        )
        
        os.close(slave_fd)
        return True
    
    def read_output(self, timeout=3):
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
                    else:
                        break
                except OSError:
                    break
            else:
                if output and time.time() - start_time > 0.5:
                    break
        
        return output
    
    def send_input(self, text):
        if self.master_fd:
            os.write(self.master_fd, text.encode())
            time.sleep(0.1)
    
    def test_actual_flow(self):
        print("=== TESTING ACTUAL CLIENT RENDERING ===\n")
        
        # Start client
        self.start_client()
        time.sleep(1)
        
        # Get past initial prompts
        print("1. Getting past initial setup...")
        initial_output = self.read_output(2)
        print("Initial prompt:")
        print(repr(initial_output))
        
        if "Enter server host" in initial_output:
            print("Sending Enter for localhost...")
            self.send_input('\n')
            time.sleep(0.5)
        
        port_output = self.read_output(2)
        print("Port prompt:")
        print(repr(port_output))
        
        if "Enter server port" in port_output:
            print("Sending Enter for port 8765...")
            self.send_input('\n')
            time.sleep(2)
        
        # Capture main menu
        print("\n2. Main Menu Rendering:")
        menu_output = self.read_output(3)
        print("=== RAW OUTPUT ===")
        print(repr(menu_output))
        print("\n=== FORMATTED DISPLAY ===")
        print(menu_output)
        
        # Check for specific issues
        lines = menu_output.split('\n')
        issues = []
        
        for i, line in enumerate(lines):
            if 'MAIN TERMINAL' in line:
                print(f"Line {i}: {repr(line)}")
                if line.count('|') != 2:
                    issues.append(f"Border issue in line {i}")
            
            if 'Spawn New Battle Arena' in line:
                print(f"Line {i}: {repr(line)}")
                expected_length = len("  |  1. Spawn New Battle Arena             |")
                if len(line.replace('\x1b[96m', '').replace('\x1b[0m', '').replace('\r', '')) != expected_length:
                    issues.append(f"Length issue in line {i}")
        
        # Test invalid input
        print("\n3. Testing invalid input...")
        self.send_input('9')
        time.sleep(1)
        
        invalid_output = self.read_output(2)
        print("=== INVALID CHOICE OUTPUT ===")
        print(repr(invalid_output))
        print("\n=== FORMATTED INVALID CHOICE ===")
        print(invalid_output)
        
        # Test help menu
        print("\n4. Testing help menu...")
        self.send_input('4')
        time.sleep(2)
        
        help_output = self.read_output(4)
        print("=== HELP MENU OUTPUT ===")
        print(repr(help_output[:500]) + "..." if len(help_output) > 500 else repr(help_output))
        print("\n=== FORMATTED HELP MENU ===")
        print(help_output[:500] + "..." if len(help_output) > 500 else help_output)
        
        # Return to main menu
        self.send_input(' ')
        time.sleep(1)
        back_output = self.read_output(2)
        
        # Test room creation
        print("\n5. Testing room creation...")
        self.send_input('1')
        time.sleep(1)
        
        name_prompt = self.read_output(2)
        print("Name prompt:", repr(name_prompt))
        
        self.send_input('TestPlayer\n')
        time.sleep(3)
        
        room_output = self.read_output(4)
        print("=== ROOM CREATION OUTPUT ===")
        print(repr(room_output))
        print("\n=== FORMATTED ROOM DISPLAY ===")
        print(room_output)
        
        # Check room display issues
        room_lines = room_output.split('\n')
        for i, line in enumerate(room_lines):
            if 'Secret Code:' in line:
                print(f"Room ID line {i}: {repr(line)}")
                if line.count('|') != 2:
                    issues.append(f"Room display border issue in line {i}")
        
        # Quit
        self.send_input('q')
        time.sleep(1)
        quit_output = self.read_output(2)
        
        print("\n=== SUMMARY ===")
        if issues:
            print("❌ Issues found:")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print("✅ No major formatting issues detected")
        
        return issues
    
    def cleanup(self):
        if self.process:
            try:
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
    
    def save_full_output(self):
        with open('/home/bert/Documents/dev/four-cross/real_rendering_log.txt', 'w') as f:
            f.write("Complete Real Rendering Test Log\n")
            f.write("=" * 50 + "\n\n")
            f.write("Full captured output:\n")
            f.write(self.all_output)
        print("Full output saved to: real_rendering_log.txt")

def main():
    tester = RealRenderingTest()
    
    try:
        issues = tester.test_actual_flow()
        tester.save_full_output()
        
        if issues:
            print(f"\n❌ Found {len(issues)} rendering issues")
            sys.exit(1)
        else:
            print("\n✅ Rendering test completed successfully")
            sys.exit(0)
            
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