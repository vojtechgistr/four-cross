#!/usr/bin/env python3

import os
import sys

# Test 1: Simple prints
print("=== TEST 1: Simple prints ===")
os.system('clear')
print("Line 1")
print("Line 2")
print("Line 3")
print("Line 4")

input("Press Enter to continue...")

# Test 2: Same as room creation
print("=== TEST 2: Room creation simulation ===")
os.system('clear')
print("CONNECT 4 - ONLINE MULTIPLAYER")
print("Play with friends in real-time!")
print()
print("* ROOM CREATED! *")
print("Room ID: TEST123")
print()
print("Share this ID with friends!")
print("~ Waiting for opponent to join...")
print("Press 'q' to quit")

input("Press Enter to continue...")

# Test 3: Check for invisible characters
print("=== TEST 3: Character analysis ===")
line1 = "CONNECT 4 - ONLINE MULTIPLAYER"
line2 = "Play with friends in real-time!"

print(f"Line1 length: {len(line1)}")
print(f"Line1 repr: {repr(line1)}")
print(f"Line1 bytes: {line1.encode()}")
print()
print(f"Line2 length: {len(line2)}")  
print(f"Line2 repr: {repr(line2)}")
print(f"Line2 bytes: {line2.encode()}")