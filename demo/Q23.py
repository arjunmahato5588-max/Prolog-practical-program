"""Practical 23: Tic-Tac-Toe game-playing agent using Minimax."""

HUMAN, AI, EMPTY = "X", "O", " "
WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(board):
    for a,b,c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def minimax(board, maximizing):
    result = winner(board)
    if result == AI: return 1
    if result == HUMAN: return -1
    if EMPTY not in board: return 0
    scores = []
    for i, cell in enumerate(board):
        if cell == EMPTY:
            board[i] = AI if maximizing else HUMAN
            scores.append(minimax(board, not maximizing))
            board[i] = EMPTY
    return max(scores) if maximizing else min(scores)

def best_move(board):
    best_score, move = -2, None
    for i, cell in enumerate(board):
        if cell == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score: best_score, move = score, i
    return move

def display(board):
    for r in range(3):
        print(" | ".join(board[r*3:r*3+3]))
        if r < 2: print("--+---+--")

def main():
    board = [EMPTY] * 9
    print("You are X; computer is O. Choose positions 1-9.")
    while True:
        display(board)
        try:
            pos = int(input("Your move (1-9): ")) - 1
            if pos not in range(9) or board[pos] != EMPTY:
                print("That position is unavailable."); continue
        except ValueError:
            print("Enter a number from 1 to 9."); continue
        board[pos] = HUMAN
        if winner(board) or EMPTY not in board: break
        move = best_move(board)
        board[move] = AI
        print(f"Computer chooses {move+1}.")
        if winner(board) or EMPTY not in board: break
    display(board)
    result = winner(board)
    print("You win!" if result == HUMAN else "Computer wins!" if result == AI else "Draw.")
if __name__ == "__main__":
    main()
