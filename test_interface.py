#!/usr/bin/env python3

import os
import sys

def test_banner():
    print("=== TESTING BANNER ===")
    from connect4_client import Connect4Client
    client = Connect4Client()
    client.print_banner()
    print()

def test_game_board():
    print("=== TESTING GAME BOARD ===")
    from connect4_client import Connect4Client
    client = Connect4Client()
    # Add some test pieces
    client.board[5][0] = 1  # Red piece
    client.board[5][1] = 2  # Yellow piece
    client.board[4][0] = 2  # Yellow piece
    client.board[5][3] = 1  # Red piece
    client.print_board()
    print()

def test_room_creation():
    print("=== TESTING ROOM CREATION SIMULATION ===")
    # Simulate the system echo approach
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
    print()

def test_game_info():
    print("=== TESTING GAME INFO ===")
    from connect4_client import Connect4Client
    client = Connect4Client()
    client.room_id = 'TEST123'
    client.player_color = 'red'
    client.game_active = True
    client.print_game_info()
    print()

def test_controls():
    print("=== TESTING CONTROLS ===")
    from connect4_client import Connect4Client
    client = Connect4Client()
    client.game_active = True
    client.current_player = client.player_id = 'test'
    client.print_controls()
    print()

if __name__ == "__main__":
    print("TESTING CONNECT 4 INTERFACE")
    print("=" * 40)
    
    test_banner()
    test_game_board()
    test_room_creation()
    test_game_info()
    test_controls()
    
    print("=" * 40)
    print("ALL TESTS COMPLETED")