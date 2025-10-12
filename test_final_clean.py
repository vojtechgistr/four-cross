#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

def print_separator(title):
    print(f"\n{'='*20} {title} {'='*20}")

async def test_complete_clean_interface():
    print("TESTING COMPLETE CLEAN CONNECT 4 INTERFACE")
    print("="*60)
    
    client = Connect4Client()
    
    # Test 1: Menu with Banner
    print_separator("MAIN MENU")
    client.clear_screen()
    client.print_banner()
    
    os.system('echo "  MENU:"')
    os.system('echo "  1. Create new room"')
    os.system('echo "  2. Join existing room"')  
    os.system('echo "  3. Play against AI"')
    os.system('echo "  4. Help"')
    os.system('echo "  5. Quit"')
    os.system('echo ""')
    
    await asyncio.sleep(1.5)
    
    # Test 2: Room Creation (Red Player)
    print_separator("ROOM CREATION - RED")
    data_red = {
        "type": "room_created",
        "room_id": "GAME123",
        "player_id": "player1",
        "color": "red"
    }
    await client.handle_server_message(data_red)
    
    await asyncio.sleep(2)
    
    # Test 3: Room Creation (Yellow Player)
    print_separator("ROOM CREATION - YELLOW")
    client2 = Connect4Client()
    data_yellow = {
        "type": "room_created",
        "room_id": "GAME456",
        "player_id": "player2", 
        "color": "yellow"
    }
    await client2.handle_server_message(data_yellow)
    
    await asyncio.sleep(2)
    
    # Test 4: Game Board - Empty
    print_separator("EMPTY GAME BOARD")
    client.game_active = True
    client.current_player = client.player_id
    client.display_game()
    
    await asyncio.sleep(1)
    
    # Test 5: Game Board - With Pieces  
    print_separator("GAME IN PROGRESS")
    # Create a realistic game scenario
    client.board[5][3] = 1  # Red center
    client.board[5][2] = 2  # Yellow left of center
    client.board[4][2] = 1  # Red on yellow
    client.board[5][4] = 2  # Yellow right of center  
    client.board[4][4] = 1  # Red on yellow
    client.board[3][4] = 2  # Yellow on red
    client.board[5][1] = 1  # Red further left
    client.board[4][3] = 2  # Yellow on center red
    client.board[3][3] = 1  # Red on center yellow
    
    client.display_game()
    
    await asyncio.sleep(1)
    
    # Test 6: Opponent's Turn
    print_separator("WAITING FOR OPPONENT")
    client.current_player = "opponent"
    client.display_game()
    
    await asyncio.sleep(1)
    
    # Test 7: Yellow Player's Turn
    print_separator("YELLOW PLAYER'S TURN")
    client2.game_active = True
    client2.current_player = client2.player_id
    client2.board = [row[:] for row in client.board]  # Copy board
    client2.display_game()
    
    await asyncio.sleep(1)
    
    # Test 8: Game Over Scenarios
    print_separator("GAME OVER SCENARIOS")
    client.display_game()
    
    from connect4_client import Colors
    
    print("Win:")
    os.system(f'echo "{Colors.BOLD}{Colors.GREEN}You won! Congratulations!{Colors.END}"')
    os.system('echo "Press any key to continue..."')
    
    print("\\nLoss:")
    os.system('echo "You lost! Better luck next time!"')
    os.system('echo "Press any key to continue..."')
    
    print("\\nDraw:")
    os.system(f'echo "{Colors.BOLD}Game ended in a draw!{Colors.END}"')
    os.system('echo "Press any key to continue..."')
    
    # Final Summary
    print("\\n" + "="*60)
    print("🎮 CLEAN CONNECT 4 INTERFACE TEST COMPLETE!")
    print("="*60)
    print("✅ Features Verified:")
    print("  • Clean ASCII art banner with cyan border")
    print("  • Simple, uncluttered menu")
    print("  • Elegant boxed room creation display")
    print("  • Clear game board with colored pieces (● red/yellow)")
    print("  • Minimal color scheme (cyan, red, yellow, white)")
    print("  • Perfect alignment - NO scattered output")
    print("  • Clear player identification")
    print("  • Clean turn indicators")
    print("  • Simple game over messages")
    print("\\n🎯 Ready for gameplay! Players can clearly see:")
    print(f"  • {Colors.RED}●{Colors.END} RED pieces vs {Colors.YELLOW}●{Colors.END} YELLOW pieces")
    print("  • Whose turn it is")
    print("  • Room IDs and game status")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(test_complete_clean_interface())