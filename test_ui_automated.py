#!/usr/bin/env python3

import subprocess
import time
import threading
import sys
import os
import signal
import pty
import select

class UITester:
    def __init__(self):
        self.process = None
        self.master_fd = None
        self.output_buffer = []
        self.test_results = []
    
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
    
    def read_output(self, timeout=2):
        output = ""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if select.select([self.master_fd], [], [], 0.1)[0]:
                try:
                    data = os.read(self.master_fd, 4096)
                    if data:
                        output += data.decode('utf-8', errors='ignore')
                    else:
                        break
                except OSError:
                    break
            else:
                if output:
                    break
        
        return output
    
    def send_input(self, text):
        if self.master_fd:
            os.write(self.master_fd, text.encode())
    
    def test_main_menu_display(self):
        print("=== Testing Main Menu Display ===")
        
        output = self.read_output(3)
        print("Raw output received:")
        print(repr(output))
        print("\nFormatted output:")
        print(output)
        
        lines = output.split('\n')
        issues = []
        
        for i, line in enumerate(lines):
            if 'MAIN TERMINAL' in line:
                print(f"Line {i}: {repr(line)}")
                if line.count('|') != 2:
                    issues.append(f"Line {i}: Border formatting issue - expected 2 '|' characters")
            
            if 'Spawn New Battle Arena' in line:
                print(f"Line {i}: {repr(line)}")
                if not line.startswith('  |') or not line.endswith('|'):
                    issues.append(f"Line {i}: Menu item alignment issue")
        
        if issues:
            self.test_results.append(("Main Menu Display", "FAILED", issues))
        else:
            self.test_results.append(("Main Menu Display", "PASSED", []))
        
        return output
    
    def test_invalid_input_handling(self):
        print("\n=== Testing Invalid Input Handling ===")
        
        self.send_input('9')
        time.sleep(0.5)
        
        output = self.read_output(2)
        print("Output after sending '9':")
        print(repr(output))
        print("\nFormatted output:")
        print(output)
        
        if 'Invalid choice' in output:
            print("✓ Invalid choice message displayed")
            self.test_results.append(("Invalid Input Handling", "PASSED", []))
        else:
            self.test_results.append(("Invalid Input Handling", "FAILED", ["No invalid choice message found"]))
        
        return output
    
    def test_help_menu(self):
        print("\n=== Testing Help Menu ===")
        
        self.send_input('4')
        time.sleep(1)
        
        output = self.read_output(3)
        print("Help menu output:")
        print(repr(output))
        print("\nFormatted output:")
        print(output)
        
        issues = []
        lines = output.split('\n')
        
        for i, line in enumerate(lines):
            if '║' in line:
                if line.count('║') != 2:
                    issues.append(f"Line {i}: Help menu border issue")
        
        self.send_input(' ')
        time.sleep(0.5)
        
        menu_output = self.read_output(2)
        print("Back to menu output:")
        print(repr(menu_output))
        
        if issues:
            self.test_results.append(("Help Menu", "FAILED", issues))
        else:
            self.test_results.append(("Help Menu", "PASSED", []))
        
        return output
    
    def test_room_creation_start(self):
        print("\n=== Testing Room Creation Start ===")
        
        self.send_input('1')
        time.sleep(0.5)
        
        output = self.read_output(2)
        print("Room creation prompt:")
        print(repr(output))
        print("\nFormatted output:")
        print(output)
        
        self.send_input('TestPlayer\n')
        time.sleep(2)
        
        creation_output = self.read_output(3)
        print("Room creation display:")
        print(repr(creation_output))
        print("\nFormatted output:")
        print(creation_output)
        
        issues = []
        if 'BATTLE ARENA DEPLOYED' in creation_output:
            lines = creation_output.split('\n')
            for i, line in enumerate(lines):
                if '|' in line and 'BATTLE ARENA' not in line:
                    if line.count('|') != 2:
                        issues.append(f"Line {i}: Room display border issue")
        
        self.send_input('q')
        time.sleep(1)
        
        if issues:
            self.test_results.append(("Room Creation Display", "FAILED", issues))
        else:
            self.test_results.append(("Room Creation Display", "PASSED", []))
        
        return creation_output
    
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
    
    def run_all_tests(self):
        try:
            print("Starting automated UI tests...")
            
            if not self.start_client_with_pty():
                print("Failed to start client")
                return False
            
            time.sleep(2)
            
            self.test_main_menu_display()
            self.test_invalid_input_handling()
            self.test_help_menu()
            self.test_room_creation_start()
            
            return True
            
        except Exception as e:
            print(f"Test error: {e}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            self.cleanup()
    
    def print_results(self):
        print("\n" + "="*60)
        print("UI TEST RESULTS SUMMARY")
        print("="*60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for _, status, _ in self.test_results if status == "PASSED")
        failed_tests = total_tests - passed_tests
        
        for test_name, status, issues in self.test_results:
            status_symbol = "✓" if status == "PASSED" else "✗"
            print(f"{status_symbol} {test_name}: {status}")
            
            if issues:
                for issue in issues:
                    print(f"  - {issue}")
        
        print(f"\nSUMMARY: {passed_tests}/{total_tests} tests passed")
        
        if failed_tests > 0:
            print(f"\n{failed_tests} test(s) failed - issues found in UI formatting")
            return False
        else:
            print("\nAll tests passed - UI formatting looks good")
            return True

def main():
    tester = UITester()
    
    try:
        success = tester.run_all_tests()
        results_ok = tester.print_results()
        
        if not success or not results_ok:
            sys.exit(1)
        else:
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