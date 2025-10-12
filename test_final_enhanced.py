#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def show_all_screens():
    print("🎮 CONNECT 4 ENHANCED INTERFACE SHOWCASE")
    print("="*60)
    
    client = Connect4Client()
    
    # 1. Enhanced Menu
    print("\n1️⃣  ENHANCED MENU WITH BEAUTIFUL BORDERS:")
    client.clear_screen()
    client.print_banner()
    
    from connect4_client import Colors
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  +=========================================+"')
    os.system('echo "  |                 MENU                    |"')
    os.system('echo "  +=========================================+"')
    os.system('echo "  |                                         |"')
    os.system('echo "  |   1. Create new room                    |"')
    os.system('echo "  |   2. Join existing room                 |"')
    os.system('echo "  |   3. Play against AI                    |"')
    os.system('echo "  |   4. Help                               |"')
    os.system('echo "  |   5. Quit                               |"')
    os.system('echo "  |                                         |"')
    os.system(f'echo "  +=========================================+{Colors.END}"')
    print()
    
    await asyncio.sleep(2.5)
    
    # 2. Room Creation Box
    print("2️⃣  BEAUTIFUL ROOM CREATION DISPLAY:")
    data = {
        "type": "room_created",
        "room_id": "ABC123",
        "player_id": "player1",
        "color": "red"
    }
    await client.handle_server_message(data)
    
    await asyncio.sleep(2.5)
    
    # 3. Game Board in Action
    print("3️⃣  CLEAN GAME BOARD WITH COLORED PIECES:")
    client.game_active = True
    client.current_player = client.player_id
    
    # Create an exciting game scenario
    client.board[5][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[5][3] = 2  # Yellow
    client.board[4][3] = 1  # Red
    client.board[3][3] = 2  # Yellow
    client.board[5][4] = 1  # Red on track to win
    client.board[4][4] = 1  # Red building
    client.board[3][4] = 1  # Red almost there
    client.board[5][0] = 2  # Yellow trying to block
    
    client.display_game()
    
    await asyncio.sleep(2.5)
    
    # 4. Victory Screen
    print("4️⃣  GORGEOUS WIN SCREEN:")
    client.show_win_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # 5. Loss Screen
    print("5️⃣  ELEGANT LOSS SCREEN:")
    client.show_loss_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # 6. Draw Screen
    print("6️⃣  STYLISH DRAW SCREEN:")
    client.show_draw_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # 7. Yellow Player Perspective
    print("7️⃣  YELLOW PLAYER PERSPECTIVE:")
    client2 = Connect4Client()
    client2.game_active = True
    client2.current_player = client2.player_id = "player2"
    client2.room_id = "XYZ789"
    client2.player_color = "yellow"
    client2.board = [row[:] for row in client.board]  # Copy the same board
    client2.display_game()
    
    # Final Summary
    print("\n" + "="*60)
    print("🎊 ENHANCED CONNECT 4 INTERFACE COMPLETE!")
    print("="*60)
    print("🆕 NEW FEATURES IMPLEMENTED:")
    print(f"  ✅ Beautiful ASCII art borders and boxes")
    print(f"  ✅ Immediate key input (no more Enter key needed!)")
    print(f"  ✅ Gorgeous win/loss/draw screens with colors")
    print(f"  ✅ Enhanced menu with clean layout")
    print(f"  ✅ Perfect alignment - zero scattered output")
    print(f"  ✅ Clear piece identification: {Colors.RED}●{Colors.END} vs {Colors.YELLOW}●{Colors.END}")
    print(f"  ✅ Clean color scheme (cyan, red, yellow, white)")
    print(f"  ✅ Professional game over animations")
    
    print(f"\\n🎯 READY TO PLAY!")
    print("   • Press numbers 1-7 to drop pieces (instant response)")
    print("   • Press 'q' to quit (instant response)")
    print("   • All menus respond immediately to key presses")
    print("   • Beautiful visual feedback for every game event")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(show_all_screens())