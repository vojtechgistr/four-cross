# Connect 4 Online

A terminal-based multiplayer Connect 4 game with online play, AI opponents, and automatic public tunneling for internet-wide matches.

## Running

```bash
./play.sh
```

This handles everything: Python setup, virtual environment, dependencies, and launching the game. Supported on Linux, macOS, and Windows (via `play.bat`).

## Game Modes

### 1. Spawn New Battle Arena (Host a Game)

Creates a room and starts a public tunnel (via Cloudflare or bore) so anyone on the internet can join. The room screen displays:

- **Local address** for players on the same network
- **Public address** (e.g. `wss://xyz.trycloudflare.com`) for remote players

Share the public address and room code with the other player.

### 2. Hack Into Friend's Game (Join a Game)

Connects to a server and shows available rooms waiting for a second player. Pick one from the list, or enter a room code manually.

To join a remote game, enter the host's tunnel URL (e.g. `xyz.trycloudflare.com`) when prompted for the server host.

### 3. Challenge the Machine Overlord (vs AI)

Play locally against an AI opponent. Three difficulty levels:

- **Easy** (depth 2)
- **Medium** (depth 4)
- **Hard** (depth 6)

## Controls

- `1`-`7` -- drop a piece into the corresponding column
- `q` -- quit to menu

## How It Works

### Networking

The host's machine runs a WebSocket server on port 8765. On Linux, creating a room automatically sets up a public tunnel:

1. **Cloudflare Tunnel** (preferred) -- free, no signup, provides a `wss://` URL via `trycloudflare.com`
2. **bore** (fallback) -- lightweight TCP tunnel via `bore.pub`

Tunnel binaries are downloaded once to `~/.local/bin/` and cached for future use. The tunnel process is cleaned up when the game exits.

If both fail, the game falls back to LAN-only mode (players must be on the same network).

### Architecture

- `connect4_game.py` -- game logic and AI (minimax with alpha-beta pruning)
- `connect4_server.py` -- async WebSocket server, room management
- `connect4_client.py` -- terminal UI, networking, tunnel management
- `play.sh` / `play.bat` -- auto-installer and launcher

### Protocol

JSON over WebSocket. Message types: `create_room`, `join_room`, `list_rooms`, `make_move`, `move_made`, `game_start`, `error`.
