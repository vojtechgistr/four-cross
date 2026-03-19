import asyncio
import websockets
import json
import sys
import os
import termios
import tty
from typing import Optional, Dict, Any
import threading
import signal
import subprocess
import time
import socket
import shutil
import urllib.request
import urllib.error

class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'
    BG_RED = '\033[101m'
    BG_YELLOW = '\033[103m'
    BG_WHITE = '\033[107m'
    BG_BLUE = '\033[104m'

class Connect4Client:
    def __init__(self, server_host: str = "localhost", server_port: int = 8765):
        self.server_host = server_host
        self.server_port = server_port
        self.websocket: Optional[websockets.WebSocketClientProtocol] = None
        self.player_id: Optional[str] = None
        self.room_id: Optional[str] = None
        self.player_color: Optional[str] = None
        self.game_state: Dict[str, Any] = {}
        self.players: Dict[str, Dict[str, str]] = {}
        self.board: list = [[0 for _ in range(7)] for _ in range(6)]
        self.current_player: Optional[str] = None
        self.game_active = False
        self.running = True
        self.displaying_room = False
        self.winning_positions: list[tuple[int, int]] = []
        
        # Don't mess with terminal settings - causes display issues
        try:
            self.old_settings = termios.tcgetattr(sys.stdin)
        except:
            self.old_settings = None
        signal.signal(signal.SIGINT, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        self.cleanup_terminal()
        self.running = False
        sys.exit(0)
    
    def cleanup_terminal(self):
        try:
            if self.old_settings is not None:
                termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.old_settings)
        except:
            pass
    
    
    def is_server_running(self) -> bool:
        """Check if server is running on the specified port"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(1)
                result = sock.connect_ex((self.server_host, self.server_port))
                return result == 0
        except:
            return False
    
    def get_lan_ip(self) -> Optional[str]:
        """Best-effort LAN IP discovery."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return None
    
    def get_public_host(self, timeout: float = 1.5) -> Optional[str]:
        """Determine public hostname/IP; respects C4_PUBLIC_HOST env var."""
        env = os.environ.get("C4_PUBLIC_HOST")
        if env:
            return env.strip()
        try:
            return urllib.request.urlopen("https://api.ipify.org", timeout=timeout).read().decode().strip()
        except:
            try:
                return urllib.request.urlopen("https://ifconfig.me/ip", timeout=timeout).read().decode().strip()
            except:
                return None
    
    def _format_ws_uri(self, host: str, port: int) -> str:
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        return f"ws://{host}:{port}"
    
    def _box_line(self, text: str) -> str:
        max_len = 40 - 6  # content width minus left padding used in box
        if len(text) > max_len:
            text = text[:max_len]
        padding = 40 - len(text) - 6
        padding_spaces = " " * padding if padding > 0 else ""
        return f"  |      {text}{padding_spaces} |"
    
    def start_server_if_needed(self) -> bool:
        """Start server if it's not already running"""
        if self.is_server_running():
            return True
        
        # Starting server silently
        
        try:
            # Get the current directory (where the script is located)
            script_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Start server in background
            server_cmd = [
                "bash", "-c", 
                f"cd {script_dir} && source connect4_env/bin/activate && python3 connect4_server.py > server_auto.log 2>&1 &"
            ]
            
            subprocess.run(server_cmd, check=True)
            
            # Wait for server to start
            # Wait for server to start silently
            for i in range(10):  # Wait up to 10 seconds
                time.sleep(1)
                if self.is_server_running():
                    return True
            
            # Failed to start server
            return False
            
        except Exception as e:
            os.system(f'echo "\nError starting server: {e}"')
            return False
    
    def clear_screen(self):
        # Use consistent clearing method
        os.system('clear')
    
    def get_char(self) -> str:
        try:
            if sys.stdin.isatty():
                fd = sys.stdin.fileno()
                old_attrs = termios.tcgetattr(fd)
                try:
                    tty.setcbreak(fd)
                    ch = os.read(fd, 1)
                    return ch.decode(errors='ignore') if ch else ''
                finally:
                    termios.tcsetattr(fd, termios.TCSADRAIN, old_attrs)
            else:
                line = sys.stdin.readline()
                return line[:1]
        except:
            try:
                line = sys.stdin.readline()
                return line[:1]
            except:
                return ''
    
    def get_immediate_input(self, prompt: str) -> str:
        """Get immediate single character input for menu choices"""
        os.system(f'echo -n "{prompt}"')
        char = self.get_char()
        os.system('echo ""')  # Add newline
        return char
    
    def print_banner(self):
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "   _____ _____ _   _ _   _ _____ _____ _____   _  _  "')
        os.system('echo "  /  __ \\  _  | \\ | | \\ | |  ___/  __ \\_   _| | || | "')
        os.system('echo "  | /  \\/ | | |  \\| |  \\| | |__ | /  \\/ | |   | || |_"')
        os.system('echo "  | |   | | | | . \\` | . \\` |  __|| |     | |   |__   _|"')
        os.system(r'echo "  | \__/\ \_/ / |\  | |\  | |___| \__/\_| |_    | | "')
        os.system(r'echo "   \____/ \___/\_| \_/\_| \_/\____/ \____/\___/    |_| "')
        os.system(f'echo "{Colors.END}"')
        os.system(f'echo "{Colors.GREEN}"')
        os.system('echo "        .:*~*:._.:*~*:._.:*~*:._.:*~*:."')
        os.system('echo "     [ Multiplayer Mayhem Since 1974! ]"')
        os.system('echo "        \\`*~*\\`.*~*\\`.*~*\\`.*~*\\`.*~*\\`"')
        os.system(f'echo "{Colors.END}"')
        os.system('echo ""')
    
    def print_board(self):
        os.system('echo ""')
        os.system('echo "  1   2   3   4   5   6   7"')
        os.system('echo "+-------------------------------+"')
        
        win_set = set(tuple(pos) for pos in self.winning_positions)
        for row in range(6):
            line = "|"
            for col in range(7):
                cell = self.board[row][col]
                is_win = (row, col) in win_set
                if cell == 1:
                    if is_win:
                        piece = f" {Colors.BG_WHITE}{Colors.BOLD}{Colors.RED}●{Colors.END} "
                    else:
                        piece = f" {Colors.RED}●{Colors.END} "
                elif cell == 2:
                    if is_win:
                        piece = f" {Colors.BG_WHITE}{Colors.BOLD}{Colors.YELLOW}●{Colors.END} "
                    else:
                        piece = f" {Colors.YELLOW}●{Colors.END} "
                else:
                    piece = " · "
                line += f"{piece}|"
            
            os.system(f'echo "{line}"')
            if row < 5:
                os.system('echo "|---+---+---+---+---+---+---|"')
        
        os.system('echo "+-------------------------------+"')
    
    def print_game_info(self):
        if not self.game_active:
            return
        
        os.system('echo ""')
        os.system(f'echo "Room ID: {Colors.CYAN}{self.room_id}{Colors.END}"')
        
        if self.player_color == 'red':
            color_symbol = f"{Colors.RED}●{Colors.END}"
        else:
            color_symbol = f"{Colors.YELLOW}●{Colors.END}"
        
        os.system(f'echo "You are: {color_symbol} {self.player_color.upper()}"')
    
    def print_controls(self):
        os.system('echo ""')
        if self.game_active and self.current_player == self.player_id:
            if self.player_color == 'red':
                color_symbol = f"{Colors.RED}●{Colors.END}"
            else:
                color_symbol = f"{Colors.YELLOW}●{Colors.END}"
            
            os.system(f'echo "{Colors.BOLD}> YOUR MOVE, HOTSHOT!{Colors.END}"')
            os.system(f'echo "Drop {color_symbol} bombs with keys 1-7"')
            os.system('echo "(No pressure, just your reputation on the line)"')
        elif self.game_active:
            os.system('echo "Waiting for opponent to stop thinking..."')
            os.system('echo "(Maybe they\'re googling Connect 4 strategies?)"')
        else:
            os.system('echo "Waiting for another player to join this epic battle..."')
        
        os.system('echo "Press \'q\' to rage quit"')
    
    def show_win_screen(self):
        os.system('echo ""')
        os.system(f'echo "{Colors.GREEN}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |                                         |"')
        os.system('echo "  |        ** ELITE HACKER DETECTED **     |"')
        os.system('echo "  |                                         |"')
        os.system('echo "  |    You\'ve pwned the matrix! Four in    |"')
        os.system('echo "  |    a row like a true 1337 master!      |"')
        os.system('echo "  |                                         |"')
        os.system('echo "  |     [ Achievement Unlocked: Winner ]   |"')
        os.system('echo "  |                                         |"')
        os.system('echo "  |   All your base are belong to you!     |"')
        os.system('echo "  |                                         |"')
        os.system(f'echo "  ========================================= {Colors.END}"')
        os.system('echo ""')
    
    def show_loss_screen(self):
        os.system('echo ""')
        os.system(f'echo "{Colors.RED}"')
        os.system('echo "  .========================================"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |        !! SYSTEM FAILURE !!           |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |    You got rekt harder than a Y2K     |"')
        os.system('echo "  |    computer! Your opponent = Neo,      |"')
        os.system('echo "  |    you = Agent Smith\'s coffee boy.     |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |   [ Press F to pay respects... ]       |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |  Git gud, and try { again(); }         |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ======================================== {Colors.END}"')
        os.system('echo ""')
    
    def show_draw_screen(self):
        os.system('echo ""')
        os.system(f'echo "{Colors.BLUE}"')
        os.system('echo "  .=========================================="')
        os.system('echo "  |                                        |"')
        os.system('echo "  |       *** STALEMATE DETECTED ***      |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |  You both played like chess grandmas-  |"')
        os.system('echo "  |  ters! So balanced, even Thanos is     |"')
        os.system('echo "  |  jealous. Nobody won, nobody lost.     |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |  [ Insert another coin to continue? ]  |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |    The only winning move is not to     |"')
        os.system('echo "  |    play... wait, that\'s tic-tac-toe.   |"')
        os.system('echo "  |                                        |"')
        os.system(f'echo "  ========================================= {Colors.END}"')
        os.system('echo ""')
    
    def display_game(self):
        self.clear_screen()
        self.print_banner()
        self.print_board()
        self.print_game_info()
        self.print_controls()
    
    async def connect_to_server(self) -> bool:
        # Ensure server is running locally if host looks like localhost
        if self.server_host in ("localhost", "127.0.0.1", "::1") and not self.is_server_running():
            # Attempt to auto-start the server in background
            if not self.start_server_if_needed():
                os.system('echo "Failed to start server automatically."')
                return False
        try:
            uri = f"ws://{self.server_host}:{self.server_port}"
            self.websocket = await websockets.connect(uri)
            return True
        except Exception as e:
            os.system(f'echo "Failed to connect to server: {e}"')
            return False
    
    async def send_message(self, message: dict):
        if self.websocket:
            await self.websocket.send(json.dumps(message))
    
    async def listen_for_messages(self):
        try:
            async for message in self.websocket:
                data = json.loads(message)
                await self.handle_server_message(data)
        except websockets.exceptions.ConnectionClosed:
            os.system('echo "\nConnection to server lost"')
            self.running = False
        except Exception as e:
            os.system(f'echo "\nError: {e}"')
            self.running = False
    
    async def handle_server_message(self, data: dict):
        message_type = data.get("type")
        
        if message_type == "room_created":
            self.room_id = data.get("room_id")
            self.player_id = data.get("player_id")
            self.player_color = data.get("color")
            
            # Clear screen for room display
            self.clear_screen()
            
            # Small delay to ensure clean display
            import time
            time.sleep(0.1)
            
            # Room creation display - EXACT same pattern as working main menu
            os.system(f'echo "{Colors.CYAN}"')
            os.system('echo ""')
            os.system('echo "  .=========================================="')
            os.system('echo "  |        *** BATTLE ARENA DEPLOYED ***    |"')
            os.system('echo "  |         (Now with 73% more fun!)        |"')
            os.system('echo "  +==========================================+"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |        >>> ROOM SPAWNED! <<<            |"')
            
            # Format room ID line - need exactly 40 chars inside ||
            room_id_text = f"Secret Code: {self.room_id}"
            room_id_padding = 40 - len(room_id_text) - 6  # 6 for "      " prefix
            padding_spaces = " " * room_id_padding if room_id_padding > 0 else ""
            os.system(f'echo "  |      {room_id_text}{padding_spaces} |"')
            os.system('echo "  |                                          |"')
            
            # Connection info lines
            lan_host = self.get_lan_ip() or self.server_host
            public_host = self.get_public_host()
            lan_uri = self._format_ws_uri(lan_host, self.server_port)
            pub_uri = self._format_ws_uri(public_host, self.server_port) if public_host else "Unavailable"
            os.system(f'echo "{self._box_line(f"Local: {lan_uri}")}"')
            os.system(f'echo "{self._box_line(f"Public: {pub_uri}")}"')
            os.system('echo "  |                                          |"')
            
            # Format player line
            if self.player_color == 'red':
                os.system('echo "  |  You are: RED (Hot like fire!)         |"')
            else:
                os.system('echo "  |  You are: YELLOW (Bright like sun!)    |"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |  Slide this code to your friends like   |"')
            os.system('echo "  |  you\'re dealing cards in Vegas!         |"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |   Waiting for brave soul to challenge   |"')
            os.system('echo "  |   your Connect 4 supremacy...            |"')
            os.system('echo "  |                                          |"')
            os.system('echo "  |        Press \'q\' to abandon ship         |"')
            os.system('echo "  |                                          |"')
            os.system(f'echo "  ========================================== {Colors.END}"')
            os.system('echo ""')
            
        elif message_type == "room_joined":
            self.room_id = data.get("room_id")
            self.player_id = data.get("player_id")
            self.player_color = data.get("color")
            os.system('echo "\nJoined room successfully!"')
            
        elif message_type == "game_start":
            self.players = data.get("players", {})
            self.current_player = data.get("current_player")
            self.board = data.get("board", self.board)
            self.winning_positions = []
            self.game_active = True
            self.display_game()
            
        elif message_type == "move_made":
            self.board = data.get("board", self.board)
            self.current_player = data.get("current_player")
            
            if data.get("game_over"):
                winner = data.get("winner")
                self.winning_positions = data.get("winning_positions", []) if winner != "draw" else []
                self.display_game()
                if winner == "draw":
                    self.show_draw_screen()
                elif winner == self.player_color:
                    self.show_win_screen()
                else:
                    self.show_loss_screen()
                
                # Wait for key press
                os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
                self.get_char()
                self.game_active = False
            else:
                self.display_game()
                
        elif message_type == "ai_added":
            ai_player = data.get("ai_player", {})
            os.system(f'echo "\nAI Player \'{ai_player.get("name")}\' added to the game!"')
            
        elif message_type == "error":
            error_msg = data.get("message", "Unknown error")
            os.system(f'echo "\nError: {error_msg}"')
    
    async def handle_input(self):
        while self.running:
            try:
                char = await asyncio.get_event_loop().run_in_executor(None, self.get_char)
                
                if char.lower() == 'q':
                    # Immediate feedback for quit action
                    os.system(f'echo "\n{Colors.RED}>>> Abandoning ship! Returning to main menu...{Colors.END}"')
                    
                    # If in an active game, quit the game but return to menu
                    # If just waiting, return to menu
                    if self.websocket:
                        await self.websocket.close()
                    self.game_active = False
                    self.room_id = None
                    self.player_id = None
                    self.player_color = None
                    self.players = {}
                    
                    # Small delay to show the message
                    await asyncio.sleep(1)
                    break
                
                if self.game_active and self.current_player == self.player_id:
                    if char.isdigit() and '1' <= char <= '7':
                        column = int(char) - 1
                        await self.send_message({
                            "type": "make_move",
                            "column": column
                        })
                
            except Exception as e:
                break
    
    def show_menu(self):
        self.clear_screen()
        self.print_banner()
        
        # Retro menu with personality - use os.system for consistency
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo "  .----------------------------------------."')
        os.system('echo "  |    [ MAIN TERMINAL - SELECT OPTION ]   |"')
        os.system('echo "  +========================================+"')
        os.system('echo "  |                                        |"')
        os.system('echo "  |  1. Spawn New Battle Arena             |"')
        os.system('echo "  |  2. Hack Into Friend\'s Game            |"')
        os.system('echo "  |  3. Challenge the Machine Overlord     |"')
        os.system('echo "  |  4. Access Ancient Wisdom Files        |"')
        os.system('echo "  |  5. Escape to DOS                      |"')
        os.system('echo "  |                                        |"')
        os.system('echo "  | [ Press key - No ENTER needed, n00b ] |"')
        os.system(f'echo "  ---------------------------------------- {Colors.END}"')
        os.system('echo ""')
        
        return self.get_immediate_input(f"  {Colors.BOLD}> Choose (1-5): {Colors.END}")
    
    def show_help(self):
        self.clear_screen()
        
        # Epic retro help screen
        os.system(f'echo "{Colors.CYAN}"')
        os.system('echo ""')
        os.system('echo "   ╔════════════════════════════════════════════════╗"')
        os.system('echo "   ║        🎯 CONNECT 4: HACKER\'S MANUAL 🎯        ║"')
        os.system('echo "   ╠════════════════════════════════════════════════╣"')
        os.system(f'echo "   ║  {Colors.YELLOW}MISSION OBJECTIVE:{Colors.CYAN}                         ║"')
        os.system('echo "   ║  > Deploy 4 pieces in strategic formation     ║"')
        os.system('echo "   ║  > Horizontal, Vertical, or Diagonal arrays   ║"')
        os.system('echo "   ║  > Pwn your opponent before they pwn you!     ║"')
        os.system('echo "   ║                                                ║"')
        os.system(f'echo "   ║  {Colors.GREEN}COMBAT MODES:{Colors.CYAN}                              ║"')
        os.system('echo "   ║  ⚡ SPAWN ARENA: Create epic battlefield       ║"')
        os.system('echo "   ║  🔗 HACK IN: Infiltrate friend\'s game         ║"')
        os.system('echo "   ║  🤖 VS MACHINE: Train against AI overlords     ║"')
        os.system('echo "   ║                                                ║"')
        os.system(f'echo "   ║  {Colors.RED}CONTROL MATRIX:{Colors.CYAN}                            ║"')
        os.system('echo "   ║  [1-7] → Launch piece into column warfare     ║"')
        os.system('echo "   ║  [ Q ] → Emergency eject from battlefield     ║"')
        os.system('echo "   ║  No ENTER key needed - we\'re not savages!     ║"')
        os.system('echo "   ║                                                ║"')
        os.system(f'echo "   ║  {Colors.YELLOW}NETWORK WARFARE:{Colors.CYAN}                           ║"')
        os.system('echo "   ║  📡 Share Room ID like trading crypto keys    ║"')
        os.system('echo "   ║  🌐 Real-time battles across the matrix      ║"')
        os.system('echo "   ║  🎭 Challenge friends... or frenemies         ║"')
        os.system('echo "   ║                                                ║"')
        os.system(f'echo "   ║  {Colors.BOLD}PRO TIPS FROM THE UNDERGROUND:{Colors.END}{Colors.CYAN}            ║"')
        os.system('echo "   ║  • Center columns = Maximum tactical options  ║"')
        os.system('echo "   ║  • Block opponent diagonals like a firewall  ║"')
        os.system('echo "   ║  • Think 3 moves ahead, not 1 (n00b mistake) ║"')
        os.system('echo "   ║  • AI learns from your moves - stay frosty!  ║"')
        os.system('echo "   ║                                                ║"')
        os.system(f'echo "   ║  {Colors.RED}⚠️  WARNING: Highly addictive! ⚠️{Colors.CYAN}              ║"')
        os.system('echo "   ║  Side effects: Loss of sleep, urgent need    ║"')
        os.system('echo "   ║  to challenge everyone, spontaneous \'GG\'s    ║"')
        os.system('echo "   ║                                                ║"')
        os.system('echo "   ╚════════════════════════════════════════════════╝"')
        os.system(f'echo "{Colors.END}"')
        os.system('echo ""')
        os.system(f'echo "   {Colors.BOLD}{Colors.WHITE}Press any key to return to the mainframe...{Colors.END}"')
        
        self.get_char()
    
    async def create_room_flow(self):
        player_name = input("\nEnter your name: ") or "Player"
        
        if not await self.connect_to_server():
            input("Press Enter to continue...")
            return
        
        await self.send_message({
            "type": "create_room",
            "player_name": player_name
        })
        
        os.system('echo ""')
        os.system('echo "CONNECT 4 - ONLINE MULTIPLAYER"')
        os.system('echo "Play with friends in real-time!"')
        os.system('echo ""')
        os.system('echo "Creating room..."')
        os.system('echo "Please wait..."')
        
        await self.game_loop()
    
    async def join_room_flow(self):
        room_id = input("\nEnter Room ID: ")
        player_name = input("Enter your name: ") or "Player"
        
        if not await self.connect_to_server():
            input("Press Enter to continue...")
            return
        
        await self.send_message({
            "type": "join_room",
            "room_id": room_id,
            "player_name": player_name
        })
        
        await self.game_loop()
    
    async def ai_game_flow(self):
        player_name = input("\nEnter your name: ") or "Player"
        
        os.system('echo ""')
        os.system('echo "Choose AI difficulty:"')
        os.system('echo "1. Easy (depth 2)"')
        os.system('echo "2. Medium (depth 4)"')
        os.system('echo "3. Hard (depth 6)"')
        choice = self.get_immediate_input("Choice (1-3): ")
        difficulty_map = {'1': 2, '2': 4, '3': 6}
        difficulty = difficulty_map.get(choice, 4)
        
        await self.local_ai_game(player_name, difficulty)
    
    async def local_ai_game(self, player_name: str, difficulty: int):
        from connect4_game import Connect4Game, Connect4AI, Player
        
        game = Connect4Game()
        ai = Connect4AI(difficulty)
        
        self.player_color = "red"
        self.game_active = True
        self.board = game.get_board_state()
        self.current_player = "human"
        self.winning_positions = []
        
        while not game.is_game_over():
            self.display_game()
            
            if self.current_player == "human":
                try:
                    char = await asyncio.get_event_loop().run_in_executor(None, self.get_char)
                    
                    if char.lower() == 'q':
                        os.system(f'echo "\n{Colors.RED}>>> Abandoning ship! Returning to main menu...{Colors.END}"')
                        await asyncio.sleep(1)
                        break
                    
                    if char.isdigit() and '1' <= char <= '7':
                        column = int(char) - 1
                        if game.make_move(column):
                            self.board = game.get_board_state()
                            if not game.is_game_over():
                                self.current_player = "ai"
                except:
                    break
            else:
                await asyncio.sleep(1)
                ai_col = ai.get_best_move(game, Player.YELLOW)
                if game.make_move(ai_col):
                    self.board = game.get_board_state()
                    if not game.is_game_over():
                        self.current_player = "human"
        
        if game.is_game_over():
            winner = game.get_winner()
            if winner:
                self.winning_positions = game.get_winning_positions()
            self.display_game()
            
            if winner is None:
                self.show_draw_screen()
            elif winner.name.lower() == "red":
                self.show_win_screen()
            else:
                self.show_loss_screen()
            
            os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
            self.get_char()
        
        self.game_active = False
    
    async def game_loop(self):
        try:
            listen_task = asyncio.create_task(self.listen_for_messages())
            input_task = asyncio.create_task(self.handle_input())
            
            await asyncio.gather(listen_task, input_task, return_exceptions=True)
        except Exception as e:
            os.system(f'echo "Game loop error: {e}"')
        finally:
            if self.websocket:
                await self.websocket.close()
    
    async def run(self):
        while self.running:
            choice = self.show_menu()
            
            try:
                if choice == '1':
                    await self.create_room_flow()
                elif choice == '2':
                    await self.join_room_flow()
                elif choice == '3':
                    await self.ai_game_flow()
                elif choice == '4':
                    self.show_help()
                elif choice == '5' or choice.lower() == 'q':
                    break
                else:
                    os.system('echo "Invalid choice. Please try again."')
                    await asyncio.sleep(1)
            except Exception as e:
                os.system(f'echo "Error: {e}"')
                input("Press Enter to continue...")
        
        self.cleanup_terminal()

def main():
    os.system('echo "Welcome to Connect 4 Online!"')
    
    default_host = os.environ.get("C4_HOST", "localhost").strip()
    default_port_str = os.environ.get("C4_PORT", "8765").strip()
    try:
        default_port = int(default_port_str)
    except ValueError:
        default_port = 8765
    
    host = input(f"Enter server host (press Enter for {default_host}): ").strip()
    if not host:
        host = default_host
    
    port_input = input(f"Enter server port (press Enter for {default_port}): ").strip()
    try:
        port = int(port_input) if port_input else default_port
    except ValueError:
        port = default_port
    
    client = Connect4Client(host, port)
    try:
        asyncio.run(client.run())
    except KeyboardInterrupt:
        client.cleanup_terminal()
        os.system('echo "\nGoodbye!"')

if __name__ == "__main__":
    main()