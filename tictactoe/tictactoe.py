def print_board(grid):
    print("---------")
    for row in grid:
        print(f"| {' '.join(row)} |")
    print("---------")


def check_winner(grid):
    lines = [
        grid[0], grid[1], grid[2],
        [grid[0][0], grid[1][0], grid[2][0]],
        [grid[0][1], grid[1][1], grid[2][1]],
        [grid[0][2], grid[1][2], grid[2][2]],
        [grid[0][0], grid[1][1], grid[2][2]],
        [grid[0][2], grid[1][1], grid[2][0]],
    ]
    if ["X", "X", "X"] in lines:
        return "X wins"
    if ["O", "O", "O"] in lines:
        return "O wins"
    if any(cell == " " for row in grid for cell in row):
        return None
    return "Draw"


board = [[" " for _ in range(3)] for _ in range(3)]
current_player = "X"
print_board(board)

while True:
    coords = input("Enter the coordinates: ").split()
    if len(coords) != 2 or not all(part.isdigit() for part in coords):
        print("You should enter numbers!")
        continue

    row, col = int(coords[0]), int(coords[1])
    if not (1 <= row <= 3 and 1 <= col <= 3):
        print("Coordinates should be from 1 to 3!")
        continue

    if board[row - 1][col - 1] != " ":
        print("This cell is occupied! Choose another one!")
        continue

    board[row - 1][col - 1] = current_player
    print_board(board)

    result = check_winner(board)
    if result is not None:
        print(result)
        break

    current_player = "O" if current_player == "X" else "X"