#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def show_retro_humor_interface():
    print("🎮 CONNECT 4 RETRO HUMOR INTERFACE SHOWCASE")
    print("="*60)
    
    client = Connect4Client()
    
    # 1. Show the epic ASCII art banner
    print("\n1️⃣  RETRO ASCII ART BANNER:")
    client.clear_screen()
    client.print_banner()
    
    await asyncio.sleep(3)
    
    # 2. Show the humorous retro menu
    print("2️⃣  GEEKY RETRO MENU:")
    client.clear_screen()
    client.print_banner()
    
    from connect4_client import Colors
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
    os.system(f'echo "  \`----------------------------------------\'{Colors.END}"')
    print()
    
    await asyncio.sleep(3)
    
    # 3. Show funny room creation
    print("3️⃣  HUMOROUS ROOM CREATION:")
    data = {
        "type": "room_created",
        "room_id": "L33T420",
        "player_id": "player1", 
        "color": "red"
    }
    await client.handle_server_message(data)
    
    await asyncio.sleep(3)
    
    # 4. Show game with funny controls
    print("4️⃣  FUNNY GAME CONTROLS:")
    client.game_active = True
    client.current_player = client.player_id
    
    # Add some pieces for visual interest
    client.board[5][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[5][3] = 2  # Yellow
    
    client.display_game()
    
    await asyncio.sleep(3)
    
    # 5. Show waiting state humor
    print("5️⃣  WAITING STATE HUMOR:")
    client.current_player = "other_player"
    client.display_game()
    
    await asyncio.sleep(3)
    
    # 6. Show hilarious win screen
    print("6️⃣  EPIC WIN SCREEN:")
    client.show_win_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # 7. Show funny loss screen
    print("7️⃣  HUMOROUS LOSS SCREEN:")
    client.show_loss_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # 8. Show witty draw screen
    print("8️⃣  WITTY DRAW SCREEN:")
    client.show_draw_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # Final summary
    print("\\n" + "="*60)
    print("🎊 RETRO HUMOR INTERFACE COMPLETE!")
    print("="*60)
    print("🆕 NEW RETRO/HUMOR FEATURES:")
    print("  🎨 Epic ASCII art banner with retro vibes")
    print("  😂 Hilarious menu options ('Hack Into Friend\'s Game')")
    print("  🤓 Geeky references (1337, Matrix, Y2K, Git, etc.)")
    print("  🎮 Old-school gaming language ('pwned', 'rekt', 'n00b')")
    print("  💬 Funny waiting messages and personality")
    print("  🏆 Epic win screen ('Elite Hacker Detected')")
    print("  💀 Humorous loss screen ('Press F to pay respects')")
    print("  🤝 Witty draw screen (Thanos joke)")
    print("  ⚡ Immediate input with personality")
    print("  📺 Terminal/BBS nostalgia vibes")
    
    print("\\n🎯 YOUR CONNECT 4 NOW HAS:")
    print("   • Cool ASCII art title")
    print("   • Retro computer terminal aesthetic") 
    print("   • Geeky humor throughout")
    print("   • Old-school gaming references")
    print("   • Personality in every message")
    print("   • No boring corporate speak!")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(show_retro_humor_interface())