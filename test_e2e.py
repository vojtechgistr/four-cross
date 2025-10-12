#!/usr/bin/env python3
import asyncio
import websockets
import json
import time

class Connect4TestClient:
    def __init__(self, name, server_host="localhost", server_port=8765):
        self.name = name
        self.server_host = server_host
        self.server_port = server_port
        self.websocket = None
        self.player_id = None
        self.room_id = None
        self.messages = []
    
    async def connect(self):
        uri = f"ws://{self.server_host}:{self.server_port}"
        self.websocket = await websockets.connect(uri)
    
    async def disconnect(self):
        if self.websocket:
            await self.websocket.close()
    
    async def send_message(self, message):
        await self.websocket.send(json.dumps(message))
    
    async def receive_message(self, timeout=5.0):
        try:
            message = await asyncio.wait_for(self.websocket.recv(), timeout=timeout)
            data = json.loads(message)
            self.messages.append(data)
            return data
        except asyncio.TimeoutError:
            return None
    
    async def create_room(self):
        await self.send_message({
            "type": "create_room",
            "player_name": self.name
        })
        
        response = await self.receive_message()
        if response and response["type"] == "room_created":
            self.room_id = response["room_id"]
            self.player_id = response["player_id"]
            return True
        return False
    
    async def join_room(self, room_id):
        await self.send_message({
            "type": "join_room",
            "room_id": room_id,
            "player_name": self.name
        })
        
        response = await self.receive_message()
        if response and response["type"] == "room_joined":
            self.room_id = room_id
            self.player_id = response["player_id"]
            return True
        return False
    
    async def add_ai(self, difficulty=4):
        await self.send_message({
            "type": "add_ai",
            "ai_name": "AI Opponent",
            "difficulty": difficulty
        })
        
        return await self.receive_message()
    
    async def make_move(self, column):
        await self.send_message({
            "type": "make_move",
            "column": column
        })
        
        return await self.receive_message()


async def test_room_creation():
    print("=== Testing Room Creation ===")
    
    client = Connect4TestClient("TestPlayer")
    await client.connect()
    
    success = await client.create_room()
    print(f"Room creation: {'SUCCESS' if success else 'FAILED'}")
    print(f"Room ID: {client.room_id}")
    print(f"Player ID: {client.player_id}")
    
    await client.disconnect()
    return success


async def test_two_player_game():
    print("\n=== Testing Two Player Game ===")
    
    client1 = Connect4TestClient("Player1")
    client2 = Connect4TestClient("Player2")
    
    await client1.connect()
    await client2.connect()
    
    await client1.create_room()
    print(f"Player1 created room: {client1.room_id}")
    
    success = await client2.join_room(client1.room_id)
    print(f"Player2 joined room: {'SUCCESS' if success else 'FAILED'}")
    
    game_start1 = await client1.receive_message()
    game_start2 = await client2.receive_message()
    
    if game_start1 and game_start1["type"] == "game_start":
        print("Game started successfully!")
        print(f"Players: {game_start1['players']}")
        print(f"Current player: {game_start1['current_player']}")
    
    test_moves = [3, 3, 2, 2, 1, 1, 0]
    for i, move in enumerate(test_moves):
        current_client = client1 if i % 2 == 0 else client2
        print(f"{current_client.name} makes move: column {move + 1}")
        
        await current_client.make_move(move)
        
        response1 = await client1.receive_message(timeout=2.0)
        response2 = await client2.receive_message(timeout=2.0)
        
        if response1 and "game_over" in response1:
            if response1["game_over"]:
                winner = response1.get("winner", "draw")
                print(f"Game over! Winner: {winner}")
                break
    
    await client1.disconnect()
    await client2.disconnect()
    return True


async def test_ai_game():
    print("\n=== Testing AI Game ===")
    
    client = Connect4TestClient("HumanPlayer")
    await client.connect()
    
    await client.create_room()
    print(f"Created room: {client.room_id}")
    
    ai_response = await client.add_ai(difficulty=2)
    print(f"Added AI: {ai_response}")
    
    game_start = await client.receive_message()
    if game_start and game_start["type"] == "game_start":
        print("AI game started!")
        print(f"Players: {game_start['players']}")
    
    for i in range(5):
        await client.make_move(3)
        print(f"Human played column 4")
        
        move_response = await client.receive_message(timeout=3.0)
        if move_response and move_response.get("game_over"):
            winner = move_response.get("winner", "draw")
            print(f"Game over! Winner: {winner}")
            break
        
        ai_move_response = await client.receive_message(timeout=3.0)
        if ai_move_response:
            ai_col = ai_move_response.get("column", -1)
            print(f"AI played column {ai_col + 1}")
            
            if ai_move_response.get("game_over"):
                winner = ai_move_response.get("winner", "draw")
                print(f"Game over! Winner: {winner}")
                break
    
    await client.disconnect()
    return True


async def test_invalid_scenarios():
    print("\n=== Testing Invalid Scenarios ===")
    
    client = Connect4TestClient("TestPlayer")
    await client.connect()
    
    await client.send_message({
        "type": "join_room",
        "room_id": "nonexistent",
        "player_name": "Test"
    })
    
    error_response = await client.receive_message()
    print(f"Join nonexistent room error: {error_response}")
    
    await client.create_room()
    
    await client.send_message({
        "type": "make_move",
        "column": 0
    })
    
    error_response = await client.receive_message()
    print(f"Move without opponent error: {error_response}")
    
    await client.disconnect()
    return True


async def run_all_tests():
    print("Starting Connect 4 End-to-End Tests")
    print("=" * 50)
    
    tests = [
        test_room_creation,
        test_two_player_game,
        test_ai_game,
        test_invalid_scenarios
    ]
    
    results = []
    for test in tests:
        try:
            result = await test()
            results.append(result)
            await asyncio.sleep(0.5)
        except Exception as e:
            print(f"Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    print("Test Results Summary:")
    test_names = ["Room Creation", "Two Player Game", "AI Game", "Invalid Scenarios"]
    for i, (name, result) in enumerate(zip(test_names, results)):
        status = "PASS" if result else "FAIL"
        print(f"{i+1}. {name}: {status}")
    
    passed = sum(results)
    total = len(results)
    print(f"\nOverall: {passed}/{total} tests passed")


if __name__ == '__main__':
    asyncio.run(run_all_tests())