import copy
import random
from typing import Optional, List, Tuple
from enum import Enum

class Player(Enum):
    RED = 1
    YELLOW = 2

class GameResult(Enum):
    ONGOING = "ongoing"
    RED_WINS = "red_wins"
    YELLOW_WINS = "yellow_wins"
    DRAW = "draw"

class Connect4Game:
    def __init__(self):
        self.rows = 6
        self.cols = 7
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.current_player = Player.RED
        self.game_result = GameResult.ONGOING
        self.move_count = 0
        self.winning_positions: List[Tuple[int, int]] = []
    
    def make_move(self, col: int) -> bool:
        if not self.is_valid_move(col):
            return False
        
        placed_row = None
        for row in range(self.rows - 1, -1, -1):
            if self.board[row][col] == 0:
                self.board[row][col] = self.current_player.value
                self.move_count += 1
                placed_row = row
                break
        
        if self.check_win(col, placed_row):
            self.game_result = GameResult.RED_WINS if self.current_player == Player.RED else GameResult.YELLOW_WINS
        elif self.move_count == self.rows * self.cols:
            self.game_result = GameResult.DRAW
        else:
            self.current_player = Player.YELLOW if self.current_player == Player.RED else Player.RED
        
        return True
    
    def is_valid_move(self, col: int) -> bool:
        if col < 0 or col >= self.cols:
            return False
        return self.board[0][col] == 0
    
    def get_valid_moves(self) -> List[int]:
        return [col for col in range(self.cols) if self.is_valid_move(col)]
    
    def check_win(self, last_col: int, last_row: Optional[int] = None) -> bool:
        if last_row is None:
            for row in range(self.rows - 1, -1, -1):
                if self.board[row][last_col] == self.current_player.value:
                    last_row = row
                    break
        
        if last_row is None:
            return False
        
        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (1, -1)
        ]
        
        for dr, dc in directions:
            positions = [(last_row, last_col)]
            for direction in [1, -1]:
                r, c = last_row + direction * dr, last_col + direction * dc
                while (0 <= r < self.rows and 0 <= c < self.cols and 
                       self.board[r][c] == self.current_player.value):
                    if direction == 1:
                        positions.append((r, c))
                    else:
                        positions.insert(0, (r, c))
                    r += direction * dr
                    c += direction * dc
            
            if len(positions) >= 4:
                idx = positions.index((last_row, last_col))
                start = max(0, min(idx, len(positions) - 4))
                if idx > start + 3:
                    start = idx - 3
                self.winning_positions = positions[start:start+4]
                return True
        
        return False
    
    def get_board_state(self) -> List[List[int]]:
        return copy.deepcopy(self.board)
    
    def get_winning_positions(self) -> List[Tuple[int, int]]:
        return copy.deepcopy(self.winning_positions)
    
    def is_game_over(self) -> bool:
        return self.game_result != GameResult.ONGOING
    
    def get_winner(self) -> Optional[Player]:
        if self.game_result == GameResult.RED_WINS:
            return Player.RED
        elif self.game_result == GameResult.YELLOW_WINS:
            return Player.YELLOW
        return None
    
    def reset(self):
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.current_player = Player.RED
        self.game_result = GameResult.ONGOING
        self.move_count = 0
        self.winning_positions = []

class Connect4AI:
    def __init__(self, difficulty_depth: int = 4):
        self.depth = difficulty_depth
    
    def get_best_move(self, game: Connect4Game, player: Player) -> int:
        valid_moves = game.get_valid_moves()
        if not valid_moves:
            return 0
        
        best_score = float('-inf')
        best_move = valid_moves[0]
        
        for col in valid_moves:
            game_copy = copy.deepcopy(game)
            game_copy.make_move(col)
            
            score = self.minimax(game_copy, self.depth - 1, float('-inf'), float('inf'), False, player)
            
            if score > best_score:
                best_score = score
                best_move = col
        
        return best_move
    
    def minimax(self, game: Connect4Game, depth: int, alpha: float, beta: float, 
                maximizing: bool, ai_player: Player) -> float:
        if depth == 0 or game.is_game_over():
            return self.evaluate_board(game, ai_player)
        
        valid_moves = game.get_valid_moves()
        
        if maximizing:
            max_eval = float('-inf')
            for col in valid_moves:
                game_copy = copy.deepcopy(game)
                game_copy.make_move(col)
                eval_score = self.minimax(game_copy, depth - 1, alpha, beta, False, ai_player)
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = float('inf')
            for col in valid_moves:
                game_copy = copy.deepcopy(game)
                game_copy.make_move(col)
                eval_score = self.minimax(game_copy, depth - 1, alpha, beta, True, ai_player)
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval
    
    def evaluate_board(self, game: Connect4Game, ai_player: Player) -> float:
        if game.is_game_over():
            winner = game.get_winner()
            if winner == ai_player:
                return 1000
            elif winner is not None:
                return -1000
            else:
                return 0
        
        score = 0
        board = game.get_board_state()
        
        score += self.evaluate_center(board, ai_player)
        score += self.evaluate_windows(board, ai_player)
        
        return score
    
    def evaluate_center(self, board: List[List[int]], ai_player: Player) -> float:
        center_col = len(board[0]) // 2
        center_count = sum(1 for row in board if row[center_col] == ai_player.value)
        return center_count * 3
    
    def evaluate_windows(self, board: List[List[int]], ai_player: Player) -> float:
        score = 0
        
        directions = [
            (0, 1),   # horizontal
            (1, 0),   # vertical  
            (1, 1),   # diagonal /
            (1, -1)   # diagonal \
        ]
        
        for dr, dc in directions:
            for r in range(len(board)):
                for c in range(len(board[0])):
                    window = []
                    for i in range(4):
                        nr, nc = r + i * dr, c + i * dc
                        if 0 <= nr < len(board) and 0 <= nc < len(board[0]):
                            window.append(board[nr][nc])
                        else:
                            break
                    
                    if len(window) == 4:
                        score += self.score_window(window, ai_player)
        
        return score
    
    def score_window(self, window: List[int], ai_player: Player) -> float:
        score = 0
        ai_val = ai_player.value
        opp_val = Player.YELLOW.value if ai_player == Player.RED else Player.RED.value
        
        ai_count = window.count(ai_val)
        opp_count = window.count(opp_val)
        empty_count = window.count(0)
        
        if ai_count == 4:
            score += 100
        elif ai_count == 3 and empty_count == 1:
            score += 10
        elif ai_count == 2 and empty_count == 2:
            score += 2
        
        if opp_count == 3 and empty_count == 1:
            score -= 80
        
        return score