#!/usr/bin/env python3

import subprocess
import time
import sys
import os
import signal
import pty
import select
import re

class ShiftFixTest:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.all_output = ""
        
    def start_client(self):
        self.master_fd, slave_fd = pty.openpty()
        
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        
        print("Testing incremental shift fix...")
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
        
        return self.read_output(3)
    
    def extract_room_display_sample(self, output):
        """Extract key lines from room display for analysis"""
        lines = output.split('\n')
        key_lines = {}
        
        for i, line in enumerate(lines):
            clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line).replace('\r', '')
            
            if '*** BATTLE ARENA DEPLOYED ***' in clean_line:
                key_lines['battle_arena'] = {
                    'line_num': i,
                    'raw': line,
                    'clean': clean_line,
                    'leading_spaces': len(line) - len(line.lstrip())
                }
            elif 'Secret Code:' in clean_line:
                key_lines['secret_code'] = {
                    'line_num': i,
                    'raw': line,
                    'clean': clean_line,
                    'leading_spaces': len(line) - len(line.lstrip())
                }
            elif '|  You are:' in clean_line:
                key_lines['you_are'] = {
                    'line_num': i,
                    'raw': line,
                    'clean': clean_line,
                    'leading_spaces': len(line) - len(line.lstrip())
                }
        
        return key_lines
    
    def test_shift_fix(self):
        """Test that the shift fix works by creating multiple rooms"""
        print("=== TESTING SHIFT FIX ===\n")
        
        self.start_client()
        time.sleep(1)
        
        self.get_past_initial_prompts()
        
        room_samples = []
        
        # Test 3 room creations
        for test_num in range(1, 4):
            print(f"\\nTesting Room Creation #{test_num}")
            
            # Create room
            self.send_input('1')
            time.sleep(1)
            
            name_output = self.read_output(2)
            self.send_input(f'FixTest{test_num}\\n')
            time.sleep(3)
            
            # Capture room display
            room_output = self.read_output(4)
            key_lines = self.extract_room_display_sample(room_output)
            room_samples.append({
                'test_num': test_num,
                'key_lines': key_lines
            })
            
            print(f"Room {test_num} - Battle Arena leading spaces: {key_lines.get('battle_arena', {}).get('leading_spaces', 'NOT FOUND')}")
            print(f"Room {test_num} - Secret Code leading spaces: {key_lines.get('secret_code', {}).get('leading_spaces', 'NOT FOUND')}")
            
            # Quit room
            self.send_input('q')
            time.sleep(2)
            
            menu_output = self.read_output(2)
        
        # Test AI game creation
        print(f"\\nTesting AI Game Creation")
        self.send_input('3')
        time.sleep(1)
        
        self.send_input('FixTestAI\\n')
        time.sleep(1)
        
        self.send_input('2\\n')  # Medium difficulty
        time.sleep(3)
        
        ai_room_output = self.read_output(4)
        ai_key_lines = self.extract_room_display_sample(ai_room_output)
        room_samples.append({
            'test_num': 'AI',
            'key_lines': ai_key_lines
        })
        
        print(f"AI Game - Battle Arena leading spaces: {ai_key_lines.get('battle_arena', {}).get('leading_spaces', 'NOT FOUND')}")
        print(f"AI Game - Secret Code leading spaces: {ai_key_lines.get('secret_code', {}).get('leading_spaces', 'NOT FOUND')}")
        
        # Quit AI game
        self.send_input('q')
        time.sleep(2)
        
        return room_samples
    
    def analyze_shift_results(self, room_samples):
        """Analyze if there's any incremental shift"""
        print("\\n" + "="*60)
        print("SHIFT FIX ANALYSIS")
        print("="*60)
        
        if len(room_samples) < 2:
            print("Not enough samples to analyze")
            return False
        
        battle_arena_spaces = []
        secret_code_spaces = []
        
        for sample in room_samples:
            test_num = sample['test_num']
            key_lines = sample['key_lines']
            
            ba_spaces = key_lines.get('battle_arena', {}).get('leading_spaces', -1)
            sc_spaces = key_lines.get('secret_code', {}).get('leading_spaces', -1)
            
            battle_arena_spaces.append((test_num, ba_spaces))
            secret_code_spaces.append((test_num, sc_spaces))
            
            print(f"\\nRoom/Game {test_num}:")
            print(f"  Battle Arena leading spaces: {ba_spaces}")
            print(f"  Secret Code leading spaces: {sc_spaces}")
        
        # Check for consistency
        ba_values = [spaces for _, spaces in battle_arena_spaces if spaces != -1]
        sc_values = [spaces for _, spaces in secret_code_spaces if spaces != -1]
        
        ba_consistent = len(set(ba_values)) <= 1 if ba_values else True
        sc_consistent = len(set(sc_values)) <= 1 if sc_values else True
        
        print(f"\\nCONSISTENCY CHECK:")
        print(f"  Battle Arena spacing consistent: {'✅ YES' if ba_consistent else '❌ NO'}")
        print(f"  Secret Code spacing consistent: {'✅ YES' if sc_consistent else '❌ NO'}")
        
        if ba_consistent and sc_consistent:
            print(f"\\n🎉 SHIFT FIX SUCCESS: No incremental shift detected!")
            return True
        else:
            print(f"\\n❌ SHIFT STILL EXISTS: Incremental shift detected!")
            return False
    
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
    tester = ShiftFixTest()
    
    try:
        room_samples = tester.test_shift_fix()
        success = tester.analyze_shift_results(room_samples)
        
        print("\\n" + "="*60)
        if success:
            print("✅ SHIFT FIX VERIFICATION: PASSED")
            print("The incremental shift issue has been resolved!")
        else:
            print("❌ SHIFT FIX VERIFICATION: FAILED")
            print("The incremental shift issue still exists.")
        print("="*60)
        
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\\nTest interrupted by user")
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