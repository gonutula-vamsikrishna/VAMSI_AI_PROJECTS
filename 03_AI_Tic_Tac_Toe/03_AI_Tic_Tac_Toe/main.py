WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(board):
    for a,b,c in WIN_LINES:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return "D" if " " not in board else None

def minimax(board, is_ai):
    result = winner(board)
    if result == "O": return 1
    if result == "X": return -1
    if result == "D": return 0
    scores = []
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "O" if is_ai else "X"
            scores.append((minimax(board, not is_ai), i))
            board[i] = " "
    return (max if is_ai else min)(scores)[0]

def best_move(board):
    choices = []
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "O"
            choices.append((minimax(board, False), i))
            board[i] = " "
    return max(choices)[1]

def show(board):
    print("\n " + " | ".join(board[0:3]))
    print("---+---+---")
    print(" " + " | ".join(board[3:6]))
    print("---+---+---")
    print(" " + " | ".join(board[6:9]))

if __name__ == "__main__":
    b = [" "] * 9
    print("You are X. AI is O. Choose positions 1 to 9.")
    while not winner(b):
        show(b)
        try: move = int(input("Your move: ")) - 1
        except ValueError: continue
        if move not in range(9) or b[move] != " ":
            print("Invalid or occupied position."); continue
        b[move] = "X"
        if winner(b): break
        b[best_move(b)] = "O"
    show(b)
    print("Result:", {"X":"You win", "O":"AI wins", "D":"Draw"}[winner(b)])
