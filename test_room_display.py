#!/usr/bin/env python3

import sys

def clear_screen():
    sys.stdout.write('\033c')
    sys.stdout.flush()

def show_room_created(room_id):
    clear_screen()
    
    sys.stdout.write("CONNECT 4 - ONLINE MULTIPLAYER\n")
    sys.stdout.write("Play with friends in real-time!\n")
    sys.stdout.write("\n")
    sys.stdout.write("* ROOM CREATED! *\n")
    sys.stdout.write("Room ID: " + str(room_id) + "\n")
    sys.stdout.write("\n")
    sys.stdout.write("Share this ID with friends!\n")
    sys.stdout.write("~ Waiting for opponent to join...\n")
    sys.stdout.write("Press 'q' to quit\n")
    sys.stdout.flush()

if __name__ == "__main__":
    show_room_created("TEST123")