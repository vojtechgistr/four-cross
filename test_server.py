#!/usr/bin/env python3
import asyncio
import websockets
import json
import unittest
import threading
import time
from connect4_server import Connect4Server, GameRoom
from connect4_game import Connect4Game, Player

class TestGameRoom(unittest.TestCase):
    
    def setUp(self):
        self.room = GameRoom("test-room")
    
    def test_room_initialization(self):
        self.assertEqual(self.room.room_id, "test-room")
        self.assertIsInstance(self.room.game, Connect4Game)
        self.assertEqual(len(self.room.players), 0)
        self.assertFalse(self.room.is_ready())
    
    def test_add_player(self):
        result = self.room.add_player("player1", None, "Alice")
        self.assertTrue(result)
        self.assertEqual(len(self.room.players), 1)
        self.assertEqual(self.room.player_names["player1"], "Alice")
        self.assertEqual(self.room.player_colors["player1"], Player.RED)
        self.assertFalse(self.room.is_ready())
    
    def test_add_two_players(self):
        self.room.add_player("player1", None, "Alice")
        result = self.room.add_player("player2", None, "Bob")
        
        self.assertTrue(result)
        self.assertEqual(len(self.room.players), 2)
        self.assertEqual(self.room.player_colors["player1"], Player.RED)
        self.assertEqual(self.room.player_colors["player2"], Player.YELLOW)
        self.assertTrue(self.room.is_ready())
    
    def test_add_third_player_fails(self):
        self.room.add_player("player1", None, "Alice")
        self.room.add_player("player2", None, "Bob")
        result = self.room.add_player("player3", None, "Charlie")
        
        self.assertFalse(result)
        self.assertEqual(len(self.room.players), 2)
    
    def test_add_ai_player(self):
        self.room.add_player("player1", None, "Alice")
        result = self.room.add_ai_player("ai1", "AI Bot", 4)
        
        self.assertTrue(result)
        self.assertIsNotNone(self.room.ai_player)
        self.assertEqual(self.room.ai_player_id, "ai1")
        self.assertTrue(self.room.is_ready())
    
    def test_get_current_player_id(self):
        self.room.add_player("player1", None, "Alice")
        self.room.add_player("player2", None, "Bob")
        
        current_id = self.room.get_current_player_id()
        self.assertEqual(current_id, "player1")
    
    def test_remove_player(self):
        self.room.add_player("player1", None, "Alice")
        self.room.add_player("player2", None, "Bob")
        
        self.room.remove_player("player1")
        self.assertEqual(len(self.room.players), 1)
        self.assertNotIn("player1", self.room.player_names)
        self.assertNotIn("player1", self.room.player_colors)


class TestConnect4Server(unittest.TestCase):
    
    def setUp(self):
        self.server = Connect4Server()
    
    def test_create_room(self):
        room_id = self.server.create_room()
        self.assertIsNotNone(room_id)
        self.assertIn(room_id, self.server.rooms)
        
        room = self.server.get_room(room_id)
        self.assertIsNotNone(room)
        self.assertEqual(room.room_id, room_id)
    
    def test_get_nonexistent_room(self):
        room = self.server.get_room("nonexistent")
        self.assertIsNone(room)


class TestServerIntegration(unittest.TestCase):
    
    def setUp(self):
        self.server = None
        self.server_task = None
    
    def tearDown(self):
        if self.server_task:
            self.server_task.cancel()
    
    async def start_test_server(self):
        self.server = Connect4Server("localhost", 8766)
        await self.server.start_server()
    
    async def test_client_connection(self):
        server_task = asyncio.create_task(self.start_test_server())
        await asyncio.sleep(0.1)
        
        try:
            uri = "ws://localhost:8766"
            async with websockets.connect(uri) as websocket:
                message = {
                    "type": "create_room",
                    "player_name": "Test Player"
                }
                
                await websocket.send(json.dumps(message))
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                
                data = json.loads(response)
                self.assertEqual(data["type"], "room_created")
                self.assertIn("room_id", data)
                self.assertIn("player_id", data)
                self.assertEqual(data["color"], "red")
        finally:
            server_task.cancel()
    
    async def test_two_players_game_start(self):
        server_task = asyncio.create_task(self.start_test_server())
        await asyncio.sleep(0.1)
        
        try:
            uri = "ws://localhost:8766"
            
            async with websockets.connect(uri) as ws1:
                create_msg = {
                    "type": "create_room", 
                    "player_name": "Player1"
                }
                await ws1.send(json.dumps(create_msg))
                response1 = await ws1.recv()
                room_data = json.loads(response1)
                room_id = room_data["room_id"]
                
                async with websockets.connect(uri) as ws2:
                    join_msg = {
                        "type": "join_room",
                        "room_id": room_id,
                        "player_name": "Player2"
                    }
                    await ws2.send(json.dumps(join_msg))
                    
                    response2 = await ws2.recv()
                    join_data = json.loads(response2)
                    self.assertEqual(join_data["type"], "room_joined")
                    
                    game_start = await ws2.recv()
                    start_data = json.loads(game_start)
                    self.assertEqual(start_data["type"], "game_start")
                    self.assertIn("players", start_data)
                    self.assertIn("board", start_data)
                    
        finally:
            server_task.cancel()


def run_async_test(test_method):
    def wrapper(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(test_method(self))
        finally:
            loop.close()
    return wrapper


TestServerIntegration.test_client_connection = run_async_test(TestServerIntegration.test_client_connection)
TestServerIntegration.test_two_players_game_start = run_async_test(TestServerIntegration.test_two_players_game_start)


if __name__ == '__main__':
    unittest.main(verbosity=2)