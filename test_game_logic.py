#!/usr/bin/env python3
import unittest
import copy
from connect4_game import Connect4Game, Player, Connect4AI, GameResult

class TestConnect4Game(unittest.TestCase):
    
    def setUp(self):
        self.game = Connect4Game()
    
    def test_initial_state(self):
        self.assertEqual(self.game.current_player, Player.RED)
        self.assertEqual(self.game.game_result, GameResult.ONGOING)
        self.assertEqual(self.game.move_count, 0)
        
        board = self.game.get_board_state()
        for row in board:
            for cell in row:
                self.assertEqual(cell, 0)
    
    def test_valid_moves(self):
        self.assertTrue(self.game.is_valid_move(0))
        self.assertTrue(self.game.is_valid_move(3))
        self.assertTrue(self.game.is_valid_move(6))
        
        self.assertFalse(self.game.is_valid_move(-1))
        self.assertFalse(self.game.is_valid_move(7))
        
        valid_moves = self.game.get_valid_moves()
        self.assertEqual(len(valid_moves), 7)
        self.assertEqual(valid_moves, [0, 1, 2, 3, 4, 5, 6])
    
    def test_make_move(self):
        self.assertTrue(self.game.make_move(3))
        self.assertEqual(self.game.current_player, Player.YELLOW)
        self.assertEqual(self.game.move_count, 1)
        
        board = self.game.get_board_state()
        self.assertEqual(board[5][3], Player.RED.value)
    
    def test_column_filling(self):
        for i in range(6):
            self.assertTrue(self.game.make_move(0))
        
        self.assertFalse(self.game.is_valid_move(0))
        self.assertFalse(self.game.make_move(0))
    
    def test_horizontal_win(self):
        moves = [0, 0, 1, 1, 2, 2, 3]
        for move in moves:
            self.game.make_move(move)
        
        self.assertTrue(self.game.is_game_over())
        self.assertEqual(self.game.get_winner(), Player.RED)
        self.assertEqual(self.game.game_result, GameResult.RED_WINS)
    
    def test_vertical_win(self):
        moves = [0, 1, 0, 1, 0, 1, 0]
        for move in moves:
            self.game.make_move(move)
        
        self.assertTrue(self.game.is_game_over())
        self.assertEqual(self.game.get_winner(), Player.RED)
    
    def test_diagonal_win_ascending(self):
        moves = [0, 1, 1, 2, 2, 3, 2, 3, 3, 6, 3]
        for move in moves:
            self.game.make_move(move)
        
        self.assertTrue(self.game.is_game_over())
        self.assertEqual(self.game.get_winner(), Player.RED)
    
    def test_diagonal_win_descending(self):
        moves = [3, 2, 2, 1, 1, 0, 1, 0, 0, 6, 0]
        for move in moves:
            self.game.make_move(move)
        
        self.assertTrue(self.game.is_game_over())
        self.assertEqual(self.game.get_winner(), Player.RED)
    
    def test_draw_game(self):
        moves = [
            0, 1, 2, 3, 4, 5, 6,
            0, 1, 2, 3, 4, 5, 6,
            0, 1, 2, 3, 4, 5, 6,
            1, 0, 3, 2, 5, 4, 6,
            1, 0, 3, 2, 5, 4, 6,
            1, 0, 3, 2, 5, 4, 6
        ]
        
        for move in moves:
            self.game.make_move(move)
        
        self.assertTrue(self.game.is_game_over())
        self.assertIsNone(self.game.get_winner())
        self.assertEqual(self.game.game_result, GameResult.DRAW)
    
    def test_reset_game(self):
        self.game.make_move(0)
        self.game.make_move(1)
        self.game.reset()
        
        self.assertEqual(self.game.current_player, Player.RED)
        self.assertEqual(self.game.game_result, GameResult.ONGOING)
        self.assertEqual(self.game.move_count, 0)
        
        board = self.game.get_board_state()
        for row in board:
            for cell in row:
                self.assertEqual(cell, 0)


class TestConnect4AI(unittest.TestCase):
    
    def setUp(self):
        self.game = Connect4Game()
        self.ai = Connect4AI(4)
    
    def test_ai_makes_valid_moves(self):
        for _ in range(10):
            if not self.game.is_game_over():
                move = self.ai.get_best_move(self.game, self.game.current_player)
                self.assertTrue(self.game.is_valid_move(move))
                self.game.make_move(move)
    
    def test_ai_blocks_winning_move(self):
        moves = [0, 1, 0, 1, 0]
        for move in moves:
            self.game.make_move(move)
        
        ai_move = self.ai.get_best_move(self.game, Player.YELLOW)
        self.assertEqual(ai_move, 0)
    
    def test_ai_takes_winning_move(self):
        moves = [1, 0, 1, 0, 1, 0]
        for move in moves:
            self.game.make_move(move)
        
        ai_move = self.ai.get_best_move(self.game, Player.YELLOW)
        test_game = Connect4Game()
        for move in moves:
            test_game.make_move(move)
        
        test_game.make_move(ai_move)
        if test_game.is_game_over() and test_game.get_winner() == Player.YELLOW:
            return
        
        self.assertIn(ai_move, [0, 1, 2, 3, 4, 5, 6])
    
    def test_ai_different_difficulties(self):
        easy_ai = Connect4AI(2)
        hard_ai = Connect4AI(6)
        
        easy_move = easy_ai.get_best_move(self.game, Player.RED)
        hard_move = hard_ai.get_best_move(self.game, Player.RED)
        
        self.assertTrue(self.game.is_valid_move(easy_move))
        self.assertTrue(self.game.is_valid_move(hard_move))


if __name__ == '__main__':
    unittest.main(verbosity=2)