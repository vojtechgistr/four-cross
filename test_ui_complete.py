#!/usr/bin/env python3

import subprocess
import time
import threading
import sys
import os
import signal
import pty
import select

class CompleteUITester:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.test_results = []
        self.all_output = ""
    
    def start_client_with_pty(self):
        self.master_fd, slave_fd = pty.openpty()
        
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        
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
        print("=== Getting past initial setup ===")
        
        output = self.read_output(2)
        print("Initial output:", repr(output))
        
        if "Enter server host" in output:
            print("Sending Enter for localhost...")
            self.send_input('\n')
            time.sleep(0.5)
        
        output = self.read_output(2)
        print("After host input:", repr(output))
        
        if "Enter server port" in output:
            print("Sending Enter for port 8765...")
            self.send_input('\n')
            time.sleep(2)
        
        menu_output = self.read_output(3)
        print("Menu should appear now:", repr(menu_output))
        
        return menu_output
    
    def test_main_menu_display(self, menu_output):
        print("\n=== Testing Main Menu Display ===")
        
        print("Menu output received:")
        print(repr(menu_output))
        print("\nFormatted output:")
        print(menu_output)
        
        issues = []
        lines = menu_output.split('\n')
        
        menu_found = False
        banner_found = False
        
        for i, line in enumerate(lines):
            if ('CONNECT' in line) or ('_____' in line and '_' in line):
                banner_found = True
                print(f"Banner found at line {i}: {repr(line)}")
            
            if 'MAIN TERMINAL' in line:
                menu_found = True
                print(f"Menu header at line {i}: {repr(line)}")
                if line.count('|') < 1:
                    issues.append(f"Line {i}: Menu header missing borders")
            
            if 'Spawn New Battle Arena' in line:
                print(f"Menu option 1 at line {i}: {repr(line)}")
                if not '1.' in line:
                    issues.append(f"Line {i}: Menu option 1 formatting issue")
            
            if 'Invalid choice' in line:
                issues.append(f"Line {i}: Invalid choice message appearing in main menu")
        
        if not banner_found:
            issues.append("Game banner not found")
        if not menu_found:
            issues.append("Main menu header not found")
        
        if issues:
            self.test_results.append(("Main Menu Display", "FAILED", issues))
        else:
            self.test_results.append(("Main Menu Display", "PASSED", []))
        
        return menu_output
    
    def test_invalid_input_handling(self):
        print("\n=== Testing Invalid Input Handling ===")
        
        print("Sending invalid choice '9'...")
        self.send_input('9')
        time.sleep(1)
        
        output = self.read_output(3)
        print("Output after invalid choice:")
        print(repr(output))
        print("\nFormatted output:")
        print(output)
        
        issues = []
        if 'Invalid choice' not in output:
            issues.append("No invalid choice error message displayed")
        
        if 'MAIN TERMINAL' not in output:
            issues.append("Menu not redisplayed after invalid choice")
        
        if issues:
            self.test_results.append(("Invalid Input Handling", "FAILED", issues))
        else:
            self.test_results.append(("Invalid Input Handling", "PASSED", []))
        
        return output
    
    def test_help_menu_navigation(self):
        print("\n=== Testing Help Menu Navigation ===")
        
        print("Sending '4' for help menu...")
        self.send_input('4')
        time.sleep(2)
        
        output = self.read_output(4)
        print("Help menu output:")
        print(repr(output))
        print("\nFormatted help:")
        print(output)
        
        issues = []
        lines = output.split('\n')
        
        help_found = False
        border_issues = 0
        
        for i, line in enumerate(lines):
            if 'HACKER' in line and 'MANUAL' in line:
                help_found = True
                print(f"Help header found at line {i}")
            
            if '║' in line:
                if line.count('║') != 2:
                    border_issues += 1
        
        if not help_found:
            issues.append("Help menu header not found")
        
        if border_issues > 2:
            issues.append(f"Help menu has {border_issues} lines with border formatting issues")
        
        print("Pressing space to return to main menu...")
        self.send_input(' ')
        time.sleep(1)
        
        back_output = self.read_output(3)
        print("Back to main menu output:")
        print(repr(back_output))
        
        if 'MAIN TERMINAL' not in back_output:
            issues.append("Did not return to main menu after help")
        
        if issues:
            self.test_results.append(("Help Menu Navigation", "FAILED", issues))
        else:
            self.test_results.append(("Help Menu Navigation", "PASSED", []))
        
        return output
    
    def test_room_creation_flow(self):
        print("\n=== Testing Room Creation Flow ===")
        
        print("Sending '1' for room creation...")
        self.send_input('1')
        time.sleep(1)
        
        output = self.read_output(2)
        print("Room creation prompt:")
        print(repr(output))
        
        if "Enter your name" not in output:
            self.test_results.append(("Room Creation Flow", "FAILED", ["Name prompt not found"]))
            return output
        
        print("Sending test player name...")
        self.send_input('UITestPlayer\n')
        time.sleep(3)
        
        room_output = self.read_output(4)
        print("Room creation display:")
        print(repr(room_output))
        print("\nFormatted room display:")
        print(room_output)
        
        issues = []
        lines = room_output.split('\n')
        
        arena_found = False
        room_id_found = False
        border_issues = 0
        
        for i, line in enumerate(lines):
            if 'BATTLE ARENA DEPLOYED' in line:
                arena_found = True
                print(f"Arena message found at line {i}")
            
            if 'Secret Code:' in line or 'Room ID:' in line:
                room_id_found = True
                print(f"Room ID found at line {i}: {repr(line)}")
            
            if '|' in line and 'CONNECT' not in line:
                if line.count('|') != 2:
                    border_issues += 1
                    print(f"Border issue at line {i}: {repr(line)}")
        
        if not arena_found:
            issues.append("Battle arena deployment message not found")
        
        if not room_id_found:
            issues.append("Room ID not displayed")
        
        if border_issues > 3:
            issues.append(f"Room display has {border_issues} lines with border formatting issues")
        
        print("Sending 'q' to quit room...")
        self.send_input('q')
        time.sleep(2)
        
        quit_output = self.read_output(3)
        print("Quit output:")
        print(repr(quit_output))
        
        if issues:
            self.test_results.append(("Room Creation Flow", "FAILED", issues))
        else:
            self.test_results.append(("Room Creation Flow", "PASSED", []))
        
        return room_output
    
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
    
    def run_complete_test(self):
        try:
            print("Starting comprehensive UI tests...")
            
            if not self.start_client_with_pty():
                print("Failed to start client")
                return False
            
            time.sleep(1)
            
            menu_output = self.get_past_initial_prompts()
            
            self.test_main_menu_display(menu_output)
            self.test_invalid_input_handling()
            self.test_help_menu_navigation()
            self.test_room_creation_flow()
            
            return True
            
        except Exception as e:
            print(f"Test error: {e}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            self.cleanup()
    
    def print_detailed_results(self):
        print("\n" + "="*70)
        print("COMPREHENSIVE UI TEST RESULTS")
        print("="*70)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for _, status, _ in self.test_results if status == "PASSED")
        failed_tests = total_tests - passed_tests
        
        for test_name, status, issues in self.test_results:
            status_symbol = "✓" if status == "PASSED" else "✗"
            print(f"\n{status_symbol} {test_name}: {status}")
            
            if issues:
                for issue in issues:
                    print(f"  - {issue}")
        
        print(f"\n{'='*70}")
        print(f"FINAL SUMMARY: {passed_tests}/{total_tests} tests passed")
        
        if failed_tests > 0:
            print(f"\n⚠️  {failed_tests} test(s) failed - UI formatting issues detected")
            print("\nDetailed output log saved for debugging...")
            
            with open('/home/bert/Documents/dev/four-cross/ui_test_debug.log', 'w') as f:
                f.write("Complete UI Test Debug Log\n")
                f.write("="*50 + "\n\n")
                f.write("All captured output:\n")
                f.write(self.all_output)
                f.write("\n\nTest Results:\n")
                for test_name, status, issues in self.test_results:
                    f.write(f"\n{test_name}: {status}\n")
                    for issue in issues:
                        f.write(f"  - {issue}\n")
            
            return False
        else:
            print("\n✅ All tests passed - UI formatting is working correctly!")
            return True

def main():
    tester = CompleteUITester()
    
    try:
        success = tester.run_complete_test()
        results_ok = tester.print_detailed_results()
        
        if not success or not results_ok:
            print("\nIssues found - check the debug log for details")
            sys.exit(1)
        else:
            print("\nAll UI tests passed successfully!")
            sys.exit(0)
            
    except KeyboardInterrupt:
        print("\nTests interrupted by user")
        tester.cleanup()
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        tester.cleanup()
        sys.exit(1)

if __name__ == "__main__":
    main()