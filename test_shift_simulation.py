#!/usr/bin/env python3

import subprocess
import time
import sys
import os
import signal
import pty
import select
import re

class ShiftSimulationTest:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.all_output = ""
        self.room_displays = []
        
    def start_client(self):
        self.master_fd, slave_fd = pty.openpty()
        
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        
        print("Starting Connect4 client to test incremental shift...")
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
    
    def get_past_initial_prompts(self):
        output = self.read_output(2)
        if "Enter server host" in output:
            self.send_input('\n')
            time.sleep(0.5)
        
        output = self.read_output(2)
        if "Enter server port" in output:
            self.send_input('\n')
            time.sleep(2)
        
        menu_output = self.read_output(3)
        return menu_output
    
    def analyze_room_display_shift(self, output, test_number):
        """Analyze the horizontal positioning of room display elements"""
        lines = output.split('\n')
        
        print(f"\n=== ROOM DISPLAY {test_number} ANALYSIS ===")
        
        for i, line in enumerate(lines):
            # Clean line of ANSI codes for analysis
            clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line)
            clean_line = clean_line.replace('\r', '')
            
            if 'BATTLE ARENA DEPLOYED' in clean_line:
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i}: BATTLE ARENA - Leading spaces: {leading_spaces}")
                print(f"  Raw: {repr(line[:50])}...")
                
            elif 'Secret Code:' in clean_line:
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i}: Secret Code - Leading spaces: {leading_spaces}")
                print(f"  Raw: {repr(line[:50])}...")
                
            elif '|  You are:' in clean_line:
                leading_spaces = len(line) - len(line.lstrip())
                print(f"Line {i}: You are - Leading spaces: {leading_spaces}")
                print(f"  Raw: {repr(line[:50])}...")
        
        self.room_displays.append({
            'test_number': test_number,
            'output': output,
            'lines': lines
        })
    
    def test_multiple_room_creations(self):
        """Test creating multiple rooms to see incremental shift"""
        print("=== TESTING INCREMENTAL SHIFT IN ROOM CREATION ===\n")
        
        self.start_client()
        time.sleep(1)
        
        # Get past initial prompts
        self.get_past_initial_prompts()
        
        # Test room creation multiple times
        for test_num in range(1, 4):
            print(f"\n--- Creating Room #{test_num} ---")
            
            # Select option 1 (Create room)
            self.send_input('1')
            time.sleep(1)
            
            # Enter name
            name_output = self.read_output(2)
            print(f"Name prompt: {repr(name_output[-50:])}")
            
            self.send_input(f'TestPlayer{test_num}\n')
            time.sleep(3)
            
            # Capture room display
            room_output = self.read_output(4)
            print(f"Room display length: {len(room_output)} chars")
            
            # Analyze the shift
            self.analyze_room_display_shift(room_output, test_num)
            
            # Quit room to return to menu
            print(f"Quitting room {test_num}...")
            self.send_input('q')
            time.sleep(2)
            
            # Wait for menu to appear
            menu_output = self.read_output(3)
            print(f"Back to menu - output length: {len(menu_output)} chars")
            
        return True
    
    def test_ai_game_creation(self):
        """Test AI game creation for shift issues"""
        print("\n=== TESTING AI GAME SHIFT ===")
        
        # Select option 3 (AI game)
        self.send_input('3')
        time.sleep(1)
        
        # Enter name
        name_output = self.read_output(2)
        self.send_input('AITestPlayer\n')
        time.sleep(1)
        
        # Select difficulty
        difficulty_output = self.read_output(2)
        self.send_input('2\n')  # Medium difficulty
        time.sleep(3)
        
        # Capture room display for AI game
        ai_room_output = self.read_output(4)
        self.analyze_room_display_shift(ai_room_output, "AI")
        
        # Quit
        self.send_input('q')
        time.sleep(2)
    
    def compare_shifts(self):
        """Compare the shifts between different room displays"""
        print("\n" + "="*60)
        print("SHIFT COMPARISON ANALYSIS")
        print("="*60)
        
        if len(self.room_displays) < 2:
            print("Not enough room displays to compare")
            return
        
        for i, display in enumerate(self.room_displays):
            print(f"\nRoom Display {display['test_number']}:")
            lines = display['lines']
            
            for line_num, line in enumerate(lines):
                clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line).replace('\r', '')
                if 'BATTLE ARENA DEPLOYED' in clean_line:
                    leading_spaces = len(line) - len(line.lstrip())
                    total_line_length = len(line)
                    print(f"  BATTLE ARENA line: {leading_spaces} leading spaces, total length: {total_line_length}")
                    break
    
    def save_shift_analysis(self):
        """Save detailed analysis to file"""
        with open('/home/bert/Documents/dev/four-cross/shift_analysis.log', 'w') as f:
            f.write("Incremental Shift Analysis Log\n")
            f.write("=" * 50 + "\n\n")
            f.write("Full captured output:\n")
            f.write(self.all_output)
            f.write("\n\nRoom Display Analysis:\n")
            for display in self.room_displays:
                f.write(f"\n--- Room {display['test_number']} ---\n")
                f.write(display['output'])
                f.write("\n" + "-" * 40 + "\n")
        
        print("Detailed analysis saved to: shift_analysis.log")
    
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

def main():
    tester = ShiftSimulationTest()
    
    try:
        # Test multiple room creations
        success = tester.test_multiple_room_creations()
        
        # Test AI game creation
        tester.test_ai_game_creation()
        
        # Compare shifts
        tester.compare_shifts()
        
        # Save analysis
        tester.save_shift_analysis()
        
        print("\n" + "="*60)
        print("SHIFT SIMULATION COMPLETE")
        print("="*60)
        print("Check shift_analysis.log for detailed output")
        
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