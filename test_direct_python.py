#!/usr/bin/env python3

import asyncio
import sys
import os
sys.path.insert(0, '/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def test_room_creation_directly():
    """Test room creation flow directly"""
    print("=== DIRECT PYTHON CLIENT TEST ===")
    print("Testing the fixed room creation display...")
    
    # Create client instance
    client = Connect4Client()
    
    # Simulate the exact room_created message handling
    fake_data = {
        "type": "room_created",
        "room_id": "TEST123",
        "player_id": "player1",
        "color": "red"
    }
    
    print("\n1. Testing room_created message handler directly...")
    
    # Test the message handler that was fixed
    await client.handle_server_message(fake_data)
    
    print("\n✅ Room display completed!")
    print("✅ If the above room display is perfectly aligned,")
    print("✅ then the scattering issue has been fixed!")
    
    return True

async def test_multiple_displays():
    """Test multiple room displays to check for progressive scattering"""
    print("\n=== MULTIPLE DISPLAYS TEST ===")
    print("Testing for progressive scattering across multiple displays...")
    
    client = Connect4Client()
    
    for i in range(3):
        print(f"\n--- Display {i+1} ---")
        
        fake_data = {
            "type": "room_created", 
            "room_id": f"ROOM{i+1:03d}",
            "player_id": f"player{i+1}",
            "color": "red" if i % 2 == 0 else "yellow"
        }
        
        await client.handle_server_message(fake_data)
        
        # Small delay between displays
        await asyncio.sleep(0.5)
    
    print("\n✅ Multiple display test completed!")
    print("✅ If all room displays above are consistently aligned,")
    print("✅ then the progressive scattering issue has been fixed!")

async def main():
    await test_room_creation_directly()
    await test_multiple_displays()
    print("\n=== ALL TESTS COMPLETE ===")
    print("The output method consistency fix should resolve the scattering issue.")

if __name__ == "__main__":
    asyncio.run(main())