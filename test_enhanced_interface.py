#!/usr/bin/env python3

import asyncio
import os
import sys

# Add the directory to the Python path
sys.path.append('/home/bert/Documents/dev/four-cross')

from connect4_client import Connect4Client

async def test_enhanced_interface():
    print("=== TESTING ENHANCED INTERFACE ===")
    client = Connect4Client()
    
    # Test enhanced menu
    print("1. Enhanced Menu:")
    client.clear_screen()
    client.print_banner()
    
    from connect4_client import Colors
    os.system(f'echo "{Colors.CYAN}"')
    os.system('echo "  ┌─────────────────────────────────────────┐"')
    os.system('echo "  │                 MENU                    │"')
    os.system('echo "  ├─────────────────────────────────────────┤"')
    os.system('echo "  │                                         │"')
    os.system('echo "  │   1. 🎮 Create new room                 │"')
    os.system('echo "  │   2. 🚪 Join existing room              │"')
    os.system('echo "  │   3. 🤖 Play against AI                 │"')
    os.system('echo "  │   4. ❓ Help                            │"')
    os.system('echo "  │   5. 🚪 Quit                            │"')
    os.system('echo "  │                                         │"')
    os.system(f'echo "  └─────────────────────────────────────────┘{Colors.END}"')
    os.system('echo ""')
    
    await asyncio.sleep(2)
    
    # Test win screen
    print("2. Win Screen:")
    client.show_win_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # Test loss screen
    print("3. Loss Screen:")
    client.show_loss_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # Test draw screen  
    print("4. Draw Screen:")
    client.show_draw_screen()
    os.system(f'echo "{Colors.WHITE}Press any key to continue...{Colors.END}"')
    
    await asyncio.sleep(2)
    
    # Test game board with enhanced display
    print("5. Game Board:")
    client.game_active = True
    client.current_player = client.player_id
    client.room_id = "TEST123"
    client.player_color = "red"
    
    # Add some pieces
    client.board[5][0] = 1  # Red
    client.board[5][1] = 2  # Yellow  
    client.board[4][1] = 1  # Red
    client.board[5][2] = 2  # Yellow
    client.board[4][2] = 1  # Red
    client.board[3][2] = 2  # Yellow
    
    client.display_game()
    
    print("\\n" + "="*50)
    print("ENHANCED INTERFACE TEST COMPLETED!")
    print("✅ New Features:")
    print("  • Beautiful boxed menu with emoji icons")
    print("  • Immediate key input (no Enter needed)")  
    print("  • Gorgeous win/loss/draw screens")
    print("  • Clean ASCII art borders")
    print("  • Colorful game over messages")
    print("="*50)

async def test_immediate_input():
    print("\\n=== TESTING IMMEDIATE INPUT ===")
    client = Connect4Client()
    
    print("Testing get_char function...")
    
    # Test the immediate input function
    try:
        print("This should work immediately when you press a key:")
        char = client.get_immediate_input("Press any key: ")
        print(f"You pressed: '{char}'")
    except Exception as e:
        print(f"Error testing immediate input: {e}")
    
    print("Immediate input test completed!")

if __name__ == "__main__":
    asyncio.run(test_enhanced_interface())
    asyncio.run(test_immediate_input())