import asyncio
import websockets
import json
import uuid
import logging
from typing import Dict, Set, Optional, Any
from connect4_game import Connect4Game, Player, Connect4AI

# Disable logging for cleaner output
logging.basicConfig(level=logging.CRITICAL)
logging.getLogger('websockets').setLevel(logging.CRITICAL)
logger = logging.getLogger(__name__)

class GameRoom:
    def __init__(self, room_id: str):
        self.room_id = room_id
        self.game = Connect4Game()
        self.players: Dict[str, Any] = {}
        self.player_names: Dict[str, str] = {}
        self.player_colors: Dict[str, Player] = {}
        self.ai_player: Optional[Connect4AI] = None
        self.ai_player_id: Optional[str] = None
        self.spectators: Set[Any] = set()
    
    def add_player(self, player_id: str, websocket: Any, name: str) -> bool:
        if len(self.players) >= 2:
            return False
        
        self.players[player_id] = websocket
        self.player_names[player_id] = name
        
        if len(self.players) == 1:
            self.player_colors[player_id] = Player.RED
        else:
            self.player_colors[player_id] = Player.YELLOW
        
        return True
    
    def add_ai_player(self, player_id: str, name: str, difficulty: int = 4) -> bool:
        if len(self.players) >= 2:
            return False
        
        self.ai_player = Connect4AI(difficulty)
        self.ai_player_id = player_id
        self.player_names[player_id] = name
        
        if len(self.players) == 0:
            self.player_colors[player_id] = Player.RED
        else:
            self.player_colors[player_id] = Player.YELLOW
        
        return True
    
    def remove_player(self, player_id: str):
        if player_id in self.players:
            del self.players[player_id]
            del self.player_names[player_id]
            if player_id in self.player_colors:
                del self.player_colors[player_id]
        
        if player_id == self.ai_player_id:
            self.ai_player = None
            self.ai_player_id = None
    
    def get_current_player_id(self) -> Optional[str]:
        current_color = self.game.current_player
        for player_id, color in self.player_colors.items():
            if color == current_color:
                return player_id
        return None
    
    def is_ready(self) -> bool:
        total_players = len(self.players) + (1 if self.ai_player else 0)
        return total_players == 2
    
    async def broadcast_to_players(self, message: dict):
        if self.players:
            await asyncio.gather(
                *[websocket.send(json.dumps(message)) for websocket in self.players.values()],
                return_exceptions=True
            )
    
    async def send_to_player(self, player_id: str, message: dict):
        if player_id in self.players:
            await self.players[player_id].send(json.dumps(message))

class Connect4Server:
    def __init__(self, host: str = "0.0.0.0", port: int = 8765):
        self.host = host
        self.port = port
        self.rooms: Dict[str, GameRoom] = {}
        self.player_rooms: Dict[str, str] = {}
    
    def create_room(self) -> str:
        room_id = str(uuid.uuid4())[:8]
        self.rooms[room_id] = GameRoom(room_id)
        # logger.info(f"Created room: {room_id}")
        return room_id
    
    def get_room(self, room_id: str) -> Optional[GameRoom]:
        return self.rooms.get(room_id)
    
    async def handle_client(self, websocket: Any, *args):
        player_id = str(uuid.uuid4())
        # logger.info(f"New client connected: {player_id}")
        
        try:
            async for message in websocket:
                try:
                    data = json.loads(message)
                    await self.handle_message(player_id, websocket, data)
                except json.JSONDecodeError:
                    await websocket.send(json.dumps({
                        "type": "error",
                        "message": "Invalid JSON format"
                    }))
                except Exception as e:
                    import traceback
                    # logger.error(f"Error handling message: {e}")
                    # logger.error(f"Traceback: {traceback.format_exc()}")
                    await websocket.send(json.dumps({
                        "type": "error", 
                        "message": "Internal server error"
                    }))
        except websockets.exceptions.ConnectionClosed:
            # logger.info(f"Client disconnected: {player_id}")
            pass
        finally:
            await self.cleanup_player(player_id)
    
    async def handle_message(self, player_id: str, websocket: Any, data: dict):
        message_type = data.get("type")
        
        if message_type == "create_room":
            room_id = self.create_room()
            player_name = data.get("player_name", "Player")
            
            room = self.get_room(room_id)
            room.add_player(player_id, websocket, player_name)
            self.player_rooms[player_id] = room_id
            
            await websocket.send(json.dumps({
                "type": "room_created",
                "room_id": room_id,
                "player_id": player_id,
                "color": room.player_colors[player_id].name.lower()
            }))
        
        elif message_type == "list_rooms":
            waiting_rooms = []
            for rid, room in self.rooms.items():
                player_count = len(room.players) + (1 if room.ai_player else 0)
                if player_count < 2:
                    host_name = next(iter(room.player_names.values()), "Unknown")
                    waiting_rooms.append({
                        "room_id": rid,
                        "host": host_name,
                    })
            await websocket.send(json.dumps({
                "type": "room_list",
                "rooms": waiting_rooms
            }))
        
        elif message_type == "join_room":
            room_id = data.get("room_id")
            player_name = data.get("player_name", "Player")
            
            room = self.get_room(room_id)
            if not room:
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Room not found"
                }))
                return
            
            if not room.add_player(player_id, websocket, player_name):
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Room is full"
                }))
                return
            
            self.player_rooms[player_id] = room_id
            
            await websocket.send(json.dumps({
                "type": "room_joined",
                "room_id": room_id,
                "player_id": player_id,
                "color": room.player_colors[player_id].name.lower()
            }))
            
            if room.is_ready():
                await room.broadcast_to_players({
                    "type": "game_start",
                    "players": {pid: {"name": name, "color": room.player_colors[pid].name.lower()} 
                              for pid, name in room.player_names.items()},
                    "current_player": room.get_current_player_id(),
                    "board": room.game.get_board_state()
                })
        
        elif message_type == "add_ai":
            room_id = self.player_rooms.get(player_id)
            if not room_id:
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Not in a room"
                }))
                return
            
            room = self.get_room(room_id)
            ai_name = data.get("ai_name", "AI Player")
            difficulty = data.get("difficulty", 4)
            
            ai_id = f"ai_{uuid.uuid4()}"
            if not room.add_ai_player(ai_id, ai_name, difficulty):
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Cannot add AI player"
                }))
                return
            
            await room.broadcast_to_players({
                "type": "ai_added",
                "ai_player": {
                    "id": ai_id,
                    "name": ai_name,
                    "color": room.player_colors[ai_id].name.lower()
                }
            })
            
            if room.is_ready():
                await room.broadcast_to_players({
                    "type": "game_start",
                    "players": {pid: {"name": name, "color": room.player_colors[pid].name.lower()} 
                              for pid, name in room.player_names.items()},
                    "current_player": room.get_current_player_id(),
                    "board": room.game.get_board_state()
                })
        
        elif message_type == "make_move":
            room_id = self.player_rooms.get(player_id)
            if not room_id:
                return
            
            room = self.get_room(room_id)
            if not room or room.game.is_game_over():
                return
            
            current_player_id = room.get_current_player_id()
            if current_player_id != player_id:
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Not your turn"
                }))
                return
            
            col = data.get("column")
            if not room.game.make_move(col):
                await websocket.send(json.dumps({
                    "type": "error",
                    "message": "Invalid move"
                }))
                return
            
            move_data = {
                "type": "move_made",
                "player_id": player_id,
                "column": col,
                "board": room.game.get_board_state(),
                "current_player": room.get_current_player_id(),
                "game_over": room.game.is_game_over()
            }
            
            if room.game.is_game_over():
                winner = room.game.get_winner()
                move_data["winner"] = winner.name.lower() if winner else "draw"
                if winner is not None:
                    move_data["winning_positions"] = room.game.get_winning_positions()
            
            await room.broadcast_to_players(move_data)
            
            if not room.game.is_game_over() and room.get_current_player_id() == room.ai_player_id:
                await self.make_ai_move(room)
    
    async def make_ai_move(self, room: GameRoom):
        await asyncio.sleep(1)
        
        if room.game.is_game_over() or not room.ai_player:
            return
        
        ai_color = room.player_colors[room.ai_player_id]
        best_col = room.ai_player.get_best_move(room.game, ai_color)
        
        if room.game.make_move(best_col):
            move_data = {
                "type": "move_made",
                "player_id": room.ai_player_id,
                "column": best_col,
                "board": room.game.get_board_state(),
                "current_player": room.get_current_player_id(),
                "game_over": room.game.is_game_over()
            }
            
            if room.game.is_game_over():
                winner = room.game.get_winner()
                move_data["winner"] = winner.name.lower() if winner else "draw"
                if winner is not None:
                    move_data["winning_positions"] = room.game.get_winning_positions()
            
            await room.broadcast_to_players(move_data)
    
    async def cleanup_player(self, player_id: str):
        room_id = self.player_rooms.get(player_id)
        if room_id:
            room = self.get_room(room_id)
            if room:
                room.remove_player(player_id)
                
                if len(room.players) == 0 and not room.ai_player:
                    del self.rooms[room_id]
                    # logger.info(f"Removed empty room: {room_id}")
            
            del self.player_rooms[player_id]
    
    async def start_server(self):
        # logger.info(f"Starting Connect 4 server on {self.host}:{self.port}")
        async with websockets.serve(self.handle_client, self.host, self.port):
            await asyncio.Future()

def main():
    server = Connect4Server()
    try:
        asyncio.run(server.start_server())
    except KeyboardInterrupt:
        # logger.info("Server shutting down...")
        pass

if __name__ == "__main__":
    main()