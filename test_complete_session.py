#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def simulate_complete_game_session():
    print("=== SIMULATING COMPLETE COLORFUL GAME SESSION ===")
    client = Connect4Client()
    
    print("\n1. Menu Display:")
    client.show_menu = lambda: None  # Override to avoid input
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
    
    await asyncio.sleep(1)
    
    print("\\n2. Room Creation (RED player):")
    data_red = {
        "type": "room_created",
        "room_id": "ABC123",
        "player_id": "player1",
        "color": "red"
    }
    await client.handle_server_message(data_red)
    
    await asyncio.sleep(2)
    
    print("\\n3. Game Start with Initial Board:")
    client.game_active = True
    client.current_player = client.player_id
    client.display_game()
    
    await asyncio.sleep(1)
    
    print("\\n4. Game in Progress (some moves made):")
    # Simulate a game with several moves
    client.board[5][0] = 1  # Red
    client.board[5][1] = 2  # Yellow
    client.board[4][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[5][3] = 2  # Yellow
    client.display_game()
    
    await asyncio.sleep(1)
    
    print("\\n5. Opponent's Turn (waiting):")
    client.current_player = "other_player"
    client.display_game()
    
    await asyncio.sleep(1)
    
    print("\\n6. Testing YELLOW player perspective:")
    client2 = Connect4Client()
    client2.room_id = "XYZ789"
    client2.player_color = "yellow"  
    client2.game_active = True
    client2.current_player = client2.player_id = "player2"
    
    # Same board from yellow's perspective
    client2.board = client.board.copy()
    client2.display_game()
    
    await asyncio.sleep(1)
    
    print("\\n7. Game Over - Win Scenario:")
    client.board[3][2] = 1  # Red makes 4 in a column
    client.board[2][2] = 1  # Red wins!
    client.display_game()
    
    # Show win message
    os.system(f'echo "{Colors.BOLD}{Colors.GREEN}\\n🎉 You won! Congratulations! 🎉{Colors.END}"')
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(1)
    
    print("\\n8. Game Over - Loss Scenario:")
    os.system(f'echo "{Colors.BOLD}{Colors.RED}\\n😔 You lost! Better luck next time! 😔{Colors.END}"')
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    print("\\n9. Game Over - Draw Scenario:")
    os.system(f'echo "{Colors.BOLD}{Colors.BLUE}\\n🤝 Game ended in a draw! 🤝{Colors.END}"')
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    print("\\n" + "="*50)
    print("COMPLETE SESSION TEST FINISHED")
    print("✅ Check above for:")
    print("   - Colorful pieces (red ● and yellow ●)")
    print("   - Clear player identification")
    print("   - Aligned text (no scattered output)")
    print("   - Proper turn indicators")
    print("   - Beautiful game over messages")

if __name__ == "__main__":
    asyncio.run(simulate_complete_game_session())