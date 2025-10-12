#!/usr/bin/env python3

import asyncio
import sys
import os

# Add the directory to the Python path so we can import the client
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def test_room_creation():
    client = Connect4Client()
    
    # Test the exact flow that was causing scattered output
    
    # Step 1: Show waiting message (like create_room_flow)
    waiting_script = '''#!/bin/bash
clear
echo "CONNECT 4 - ONLINE MULTIPLAYER"
echo "Play with friends in real-time!"
echo ""
echo "Creating room..."
echo "Please wait..."
'''
    with open('/tmp/test_waiting.sh', 'w') as f:
        f.write(waiting_script)
    os.system('chmod +x /tmp/test_waiting.sh')
    os.system('/tmp/test_waiting.sh')
    
    # Step 2: Simulate server delay
    await asyncio.sleep(2)
    
    # Step 3: Simulate room_created message handler (the problem area)
    data = {
        "type": "room_created",
        "room_id": "TEST123",
        "player_id": "player1", 
        "color": "red"
    }
    
    print("\n=== About to test the message handler ===")
    await client.handle_server_message(data)
    print("=== Message handler completed ===")

if __name__ == "__main__":
    asyncio.run(test_room_creation())