#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def test_clean_interface():
    print("=== TESTING CLEAN ASCII INTERFACE ===")
    client = Connect4Client()
    
    # Test banner
    print("1. Banner:")
    client.print_banner()
    
    # Test menu
    print("2. Menu:")
    client.clear_screen()
    client.print_banner()
    
    os.system('echo "  MENU:"')
    os.system('echo "  1. Create new room"')
    os.system('echo "  2. Join existing room"')
    os.system('echo "  3. Play against AI"')
    os.system('echo "  4. Help"')
    os.system('echo "  5. Quit"')
    os.system('echo ""')
    
    await asyncio.sleep(1)
    
    # Test room creation
    print("3. Room Creation (RED player):")
    data_red = {
        "type": "room_created",
        "room_id": "ABC123",
        "player_id": "player1",
        "color": "red"
    }
    await client.handle_server_message(data_red)
    
    await asyncio.sleep(2)
    
    # Test room creation for YELLOW player
    print("4. Room Creation (YELLOW player):")
    client2 = Connect4Client()
    data_yellow = {
        "type": "room_created",
        "room_id": "XYZ789",
        "player_id": "player2",
        "color": "yellow"
    }
    await client2.handle_server_message(data_yellow)
    
    await asyncio.sleep(2)
    
    # Test game board
    print("5. Game Board with pieces:")
    client.game_active = True
    client.current_player = client.player_id
    
    # Add some test pieces
    client.board[5][0] = 1  # Red
    client.board[5][1] = 2  # Yellow
    client.board[4][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[5][3] = 2  # Yellow
    
    client.display_game()
    
    await asyncio.sleep(1)
    
    # Test waiting state
    print("6. Waiting for opponent:")
    client.current_player = "other_player"
    client.display_game()
    
    await asyncio.sleep(1)
    
    # Test game over messages
    print("7. Game Over Messages:")
    client.display_game()
    
    from connect4_client import Colors
    os.system(f'echo "{Colors.BOLD}{Colors.GREEN}\\nYou won! Congratulations!{Colors.END}"')
    os.system('echo "Press any key to continue..."')
    
    print("\\n8. Loss Message:")
    os.system('echo "\\nYou lost! Better luck next time!"')
    os.system('echo "Press any key to continue..."')
    
    print("\\n9. Draw Message:")
    os.system(f'echo "{Colors.BOLD}\\nGame ended in a draw!{Colors.END}"')
    os.system('echo "Press any key to continue..."')
    
    print("\\n" + "="*50)
    print("CLEAN INTERFACE TEST COMPLETED")
    print("✅ Check for:")
    print("   - Clean ASCII border box")
    print("   - Simple color scheme (only red/yellow pieces, cyan accents)")
    print("   - No scattered output")
    print("   - Clear piece identification")
    print("   - Minimal but elegant design")

if __name__ == "__main__":
    asyncio.run(test_clean_interface())