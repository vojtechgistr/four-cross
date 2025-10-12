#!/usr/bin/env python3

import asyncio
import os
import time

async def simulate_room_creation_flow():
    print("=== SIMULATING ROOM CREATION FLOW ===")
    
    # Step 1: Show initial waiting message (like create_room_flow does)
    waiting_script = '''#!/bin/bash
clear
echo "CONNECT 4 - ONLINE MULTIPLAYER"
echo "Play with friends in real-time!"
echo ""
echo "Creating room..."
echo "Please wait..."
'''
    with open('/tmp/waiting_test.sh', 'w') as f:
        f.write(waiting_script)
    os.system('chmod +x /tmp/waiting_test.sh')
    os.system('/tmp/waiting_test.sh')
    
    # Step 2: Simulate async delay (server processing time)
    await asyncio.sleep(2)
    
    # Step 3: Show room created message (like handle_server_message does)
    print("\n=== This is where the scattered output should appear ===")
    
    # Reset terminal and show room created
    os.system('reset')
    os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
    os.system('echo "Play with friends in real-time!"')
    os.system('echo ""')
    os.system('echo "* ROOM CREATED! *"')
    os.system('echo "Room ID: TEST123"')
    os.system('echo ""')
    os.system('echo "Share this ID with friends!"')
    os.system('echo "~ Waiting for opponent to join..."')
    os.system('echo "Press \'q\' to quit"')

async def simulate_concurrent_output():
    print("\n=== SIMULATING CONCURRENT ASYNC OUTPUT ===")
    
    async def task1():
        for i in range(3):
            os.system('echo "Task 1 output"')
            await asyncio.sleep(0.1)
    
    async def task2():
        await asyncio.sleep(0.05)
        for i in range(3):
            os.system('echo "Task 2 output"')  
            await asyncio.sleep(0.1)
    
    await asyncio.gather(task1(), task2())

async def test_simple_sequential():
    print("\n=== TESTING SIMPLE SEQUENTIAL OUTPUT ===")
    
    os.system('clear')
    os.system('echo "Line 1"')
    os.system('echo "Line 2"')
    os.system('echo "Line 3"')
    
    await asyncio.sleep(1)
    
    os.system('reset')
    os.system('echo "After reset - Line 1"')
    os.system('echo "After reset - Line 2"')
    os.system('echo "After reset - Line 3"')

if __name__ == "__main__":
    asyncio.run(simulate_room_creation_flow())
    time.sleep(2)
    
    asyncio.run(simulate_concurrent_output())
    time.sleep(2)
    
    asyncio.run(test_simple_sequential())