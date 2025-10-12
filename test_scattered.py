#!/usr/bin/env python3

import asyncio
import os
import sys

class ScatteredOutputTest:
    def __init__(self):
        pass
    
    async def simulate_message_handler(self, data):
        # Simulate the exact code from handle_server_message
        message_type = data.get("type")
        
        if message_type == "room_created":
            room_id = data.get("room_id")
            
            # This is the exact code causing issues
            os.system('reset')
            
            os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
            os.system('echo "Play with friends in real-time!"')
            os.system('echo ""')
            os.system('echo "* ROOM CREATED! *"')
            os.system(f'echo "Room ID: {room_id}"')
            os.system('echo ""')
            os.system('echo "Share this ID with friends!"')
            os.system('echo "~ Waiting for opponent to join..."')
            os.system('echo "Press \'q\' to quit"')
    
    async def simulate_input_handler(self):
        # Simulate the input handler that might be interfering
        for i in range(10):
            await asyncio.sleep(0.1)
            # Simulate some background processing
    
    async def simulate_websocket_listener(self):
        # Simulate getting a message from server after a delay
        await asyncio.sleep(1)
        
        # Simulate room created message
        data = {
            "type": "room_created",
            "room_id": "TEST123",
            "player_id": "player1",
            "color": "red"
        }
        await self.simulate_message_handler(data)
    
    async def test_concurrent_execution(self):
        # Show initial waiting message
        waiting_script = '''#!/bin/bash
clear
echo "CONNECT 4 - ONLINE MULTIPLAYER"
echo "Play with friends in real-time!"
echo ""
echo "Creating room..."
echo "Please wait..."
'''
        with open('/tmp/waiting_concurrent.sh', 'w') as f:
            f.write(waiting_script)
        os.system('chmod +x /tmp/waiting_concurrent.sh')
        os.system('/tmp/waiting_concurrent.sh')
        
        # Start concurrent tasks like the real client does
        listen_task = asyncio.create_task(self.simulate_websocket_listener())
        input_task = asyncio.create_task(self.simulate_input_handler())
        
        await asyncio.gather(listen_task, input_task, return_exceptions=True)

async def test_python_print_vs_system():
    print("\n=== TESTING PYTHON PRINT VS OS.SYSTEM MIXED ===")
    
    # Mix Python print with os.system like real code might
    print("Python: Before system calls")
    sys.stdout.flush()
    
    os.system('echo "System: Line 1"')
    
    print("Python: Between system calls")
    sys.stdout.flush()
    
    os.system('echo "System: Line 2"')
    os.system('echo "System: Line 3"')
    
    print("Python: After system calls")

async def main():
    test = ScatteredOutputTest()
    
    print("=== TESTING SCATTERED OUTPUT REPRODUCTION ===")
    await test.test_concurrent_execution()
    
    await asyncio.sleep(2)
    await test_python_print_vs_system()

if __name__ == "__main__":
    asyncio.run(main())