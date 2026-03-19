# Connect 4 Online

A multiplayer Connect 4 game that you can play with friends across the internet! Features include human vs human gameplay, AI opponents, and real-time online multiplayer.

## Features

- 🚀 **Auto-Start Server**: Automatically starts server when creating rooms - no manual setup!
- 🌍 **Online Multiplayer**: Play with friends anywhere in the world
- 🤖 **AI Opponent**: Your friend can use AI assistance to play against you
- 🎨 **Colorful Terminal UI**: Beautiful colored interface with clear game board
- 🏠 **Room-based Games**: Create or join game rooms with unique IDs
- ⚡ **Real-time Gameplay**: Instant move synchronization
- 🎮 **Multiple Game Modes**: Human vs Human, Human vs AI, AI assistance

## Installation

### 🚀 Super Easy Way (Recommended - Auto-Installer)

**No manual setup required!** The game automatically installs everything you need:

**Linux/Mac:**
```bash
./play.sh
```

**Windows:**
```batch
play.bat
```

The installer will:
- ✅ Detect your operating system
- ✅ Install Python 3.7+ (if missing)
- ✅ Install pip (if missing) 
- ✅ Create a virtual environment
- ✅ Install all required dependencies
- ✅ Launch the game automatically

**Supported Platforms:**
- 🐧 Linux (Ubuntu, Debian, CentOS, Fedora, Arch)
- 🍎 macOS (with Homebrew auto-install)
- 🪟 Windows (requires manual Python install)

### 📋 Manual Installation (Advanced Users)

If you prefer manual setup:
1. Make sure you have Python 3.7+ installed
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

### 🚀 Launch the Game

1. Just run the launcher:
   - **Linux/Mac:** `./play.sh`
   - **Windows:** `play.bat`
2. Press Enter (or choose option 2) for client mode
3. Choose "Create a new game room" - **server starts automatically!**
4. Share the Room ID with your friend
5. Your friend runs the launcher, chooses "Join existing room", enters your Room ID

### 📋 Manual Way (Advanced Users)

#### For the Host (Server)
1. Start the game server:
```bash
./play.sh
# Choose option 1
```

2. In another terminal, start the client:
```bash
./play.sh 
# Choose option 2, then "Create room"
```

#### For the Friend (Client)
1. Start the client:
```bash
./play.sh
```
2. Choose option 2 to join an existing room
3. Enter the Room ID shared by your friend

## Game Modes

### 1. Human vs Human
- One player creates a room and shares the Room ID
- The other player joins using the Room ID
- Play takes turns in real-time

### 2. Human vs AI
- Choose "Play against AI" from the menu
- Select AI difficulty (Easy/Medium/Hard)
- Play against the computer opponent

### 3. AI-Assisted Play
- One player creates a room
- The other player joins and can add an AI to play for them
- Perfect for when your friend needs help competing!

## How to Play

### Objective
Connect four of your pieces in a row (horizontally, vertically, or diagonally).

### Controls
- Use keys `1-7` to drop pieces in columns
- Press `q` to quit at any time

### Game Flow
1. Red player goes first
2. Players alternate turns
3. First to connect 4 pieces wins
4. If the board fills up without a winner, it's a draw

## Network Setup

### Playing Locally
Both players on the same network can use `localhost` as the server host.

### Playing Across the Internet
The host needs to:
1. Forward port 8765 on their router
2. Share their public IP address with the friend
3. The friend enters the public IP as the server host

### Alternative: Cloud Hosting
Deploy the server on a cloud service (AWS, DigitalOcean, etc.) and both players connect to the cloud server.

## File Structure

- `connect4_game.py` - Core game logic and AI implementation
- `connect4_server.py` - WebSocket server for multiplayer functionality  
- `connect4_client.py` - Terminal client with UI and networking
- `play.sh` - Auto-installer & launcher for Linux/Mac
- `play.bat` - Auto-installer & launcher for Windows
- `requirements.txt` - Python dependencies
- `README.md` - This file

## AI Difficulty Levels

- **Easy (Depth 2)**: Makes basic moves, easy to beat
- **Medium (Depth 4)**: Looks ahead 4 moves, challenging for most players
- **Hard (Depth 6)**: Looks ahead 6 moves, very difficult to beat

## Troubleshooting

### Connection Issues
- Make sure the server is running before starting clients
- Check firewall settings if playing across networks
- Verify the correct IP address and port

### Terminal Display Issues
- Make sure your terminal supports ANSI color codes
- Use a modern terminal emulator for best experience
- On Windows, use Windows Terminal or WSL

### Game State Issues
- If a game gets stuck, quit and rejoin
- Server automatically cleans up disconnected players
- Room IDs are unique and temporary

## Technical Details

### Architecture
- **Server**: Async WebSocket server using Python `websockets`
- **Client**: Async terminal client with real-time input handling
- **Protocol**: JSON messages over WebSocket connections
- **AI**: Minimax algorithm with alpha-beta pruning

### Message Types
- `create_room`: Create a new game room
- `join_room`: Join an existing room
- `add_ai`: Add AI player to room
- `make_move`: Make a game move
- `move_made`: Broadcast move to all players
- `game_start`: Signal game beginning
- `error`: Error messages

## Contributing

Feel free to enhance the game with additional features:
- Spectator mode
- Game replay system
- Tournament brackets
- Enhanced AI strategies
- Mobile client support

Enjoy playing Connect 4 with friends around the world! 🎮🌍