#!/usr/bin/env python3

import os
import sys
import asyncio

# Add the directory to the Python path so we can import the client
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

def test_banner():
    print("=== TESTING COLORFUL BANNER ===")
    client = Connect4Client()
    client.print_banner()
    print()

def test_menu():
    print("=== TESTING COLORFUL MENU ===")
    client = Connect4Client()
    client.clear_screen()
    client.print_banner()
    
    from connect4_client import Colors
    os.system(f'echo "{Colors.BOLD}{Colors.WHITE}GAME MENU:{Colors.END}"')
    os.system(f'echo "1. {Colors.GREEN}Create new room{Colors.END}"')
    os.system(f'echo "2. {Colors.BLUE}Join existing room{Colors.END}"')
    os.system(f'echo "3. {Colors.YELLOW}Play against AI{Colors.END}"')
    os.system(f'echo "4. {Colors.CYAN}Help{Colors.END}"')
    os.system(f'echo "5. {Colors.RED}Quit{Colors.END}"')
    os.system('echo ""')
    print()

def test_game_board():
    print("=== TESTING COLORFUL GAME BOARD ===")
    client = Connect4Client()
    # Add some test pieces in alternating colors
    client.board[5][0] = 1  # Red piece
    client.board[5][1] = 2  # Yellow piece
    client.board[4][0] = 2  # Yellow piece
    client.board[5][3] = 1  # Red piece
    client.board[4][3] = 1  # Red piece
    client.board[3][3] = 2  # Yellow piece
    client.print_board()
    print()

def test_game_info_red():
    print("=== TESTING GAME INFO - RED PLAYER ===")
    client = Connect4Client()
    client.room_id = 'TEST123'
    client.player_color = 'red'
    client.game_active = True
    client.print_game_info()
    print()

def test_game_info_yellow():
    print("=== TESTING GAME INFO - YELLOW PLAYER ===")
    client = Connect4Client()
    client.room_id = 'TEST456'
    client.player_color = 'yellow'
    client.game_active = True
    client.print_game_info()
    print()

def test_controls_red_turn():
    print("=== TESTING CONTROLS - RED PLAYER'S TURN ===")
    client = Connect4Client()
    client.game_active = True
    client.current_player = client.player_id = 'test'
    client.player_color = 'red'
    client.print_controls()
    print()

def test_controls_yellow_turn():
    print("=== TESTING CONTROLS - YELLOW PLAYER'S TURN ===")
    client = Connect4Client()
    client.game_active = True
    client.current_player = client.player_id = 'test'
    client.player_color = 'yellow'
    client.print_controls()
    print()

def test_controls_waiting():
    print("=== TESTING CONTROLS - WAITING ===")
    client = Connect4Client()
    client.game_active = True
    client.current_player = 'other_player'
    client.player_id = 'test'
    client.print_controls()
    print()

async def test_room_creation():
    print("=== TESTING COLORFUL ROOM CREATION ===")
    client = Connect4Client()
    
    # Simulate room created message
    data = {
        "type": "room_created",
        "room_id": "COLORTEST123",
        "player_id": "player1",
        "color": "red"
    }
    await client.handle_server_message(data)
    
    await asyncio.sleep(2)
    
    # Test with yellow player too
    print("\n=== TESTING WITH YELLOW PLAYER ===")
    data = {
        "type": "room_created", 
        "room_id": "COLORTEST456",
        "player_id": "player2",
        "color": "yellow"
    }
    client2 = Connect4Client()
    await client2.handle_server_message(data)
    print()

async def test_game_over_messages():
    print("=== TESTING COLORFUL GAME OVER MESSAGES ===")
    client = Connect4Client()
    client.game_active = True
    client.player_color = 'red'
    
    from connect4_client import Colors
    
    # Test win message
    os.system(f'echo "{Colors.BOLD}{Colors.GREEN}\\n🎉 You won! Congratulations! 🎉{Colors.END}"')
    
    # Test loss message  
    os.system(f'echo "{Colors.BOLD}{Colors.RED}\\n😔 You lost! Better luck next time! 😔{Colors.END}"')
    
    # Test draw message
    os.system(f'echo "{Colors.BOLD}{Colors.BLUE}\\n🤝 Game ended in a draw! 🤝{Colors.END}"')
    
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    print()

def test_full_game_display():
    print("=== TESTING COMPLETE GAME DISPLAY ===")
    client = Connect4Client()
    client.room_id = 'FULLTEST'
    client.player_color = 'red'
    client.game_active = True
    client.current_player = client.player_id = 'test_player'
    
    # Create a game in progress
    client.board[5][0] = 1  # Red
    client.board[5][1] = 2  # Yellow
    client.board[4][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[3][2] = 2  # Yellow
    client.board[5][3] = 1  # Red - winning move
    client.board[4][3] = 1  # Red
    client.board[3][3] = 1  # Red
    client.board[2][3] = 1  # Red - four in a column!
    
    client.display_game()
    print()

async def main():
    print("TESTING COLORFUL CONNECT 4 INTERFACE")
    print("=" * 50)
    
    test_banner()
    test_menu()
    test_game_board()
    test_game_info_red()
    test_game_info_yellow()
    test_controls_red_turn()
    test_controls_yellow_turn()
    test_controls_waiting()
    
    await test_room_creation()
    await test_game_over_messages()
    
    test_full_game_display()
    
    print("=" * 50)
    print("ALL COLORFUL INTERFACE TESTS COMPLETED")
    print("Check above for any scattered or misaligned output!")

if __name__ == "__main__":
    asyncio.run(main())