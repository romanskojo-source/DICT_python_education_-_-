def print_grid(grid):
    print("---------")
    for row in grid:
        print(f"| {' '.join(row)} |")
    print("---------")


def has_won(grid, player):
    lines = [
        [grid[r][0], grid[r][1], grid[r][2]] for r in range(3)
    ] + [
        [grid[0][c], grid[1][c], grid[2][c]] for c in range(3)
    ] + [
        [grid[0][0], grid[1][1], grid[2][2]],
        [grid[0][2], grid[1][1], grid[2][0]],
    ]
    return any(all(cell == player for cell in line) for line in lines)


grid = [[" " for _ in range(3)] for _ in range(3)]
print_grid(grid)
player = "X"

while True:
    coords = input("Enter the coordinates: ").split()
    if len(coords) != 2:
        print("You should enter numbers!")
        continue
    try:
        r, c = int(coords[0]), int(coords[1])
    except ValueError:
        print("You should enter numbers!")
        continue
    if not (1 <= r <= 3 and 1 <= c <= 3):
        print("Coordinates should be from 1 to 3!")
        continue
    if grid[r - 1][c - 1] != " ":
        print("This cell is occupied! Choose another one!")
        continue

    grid[r - 1][c - 1] = player
    print_grid(grid)

    if has_won(grid, player):
        print(f"{player} wins")
        break
    if all(cell != " " for row in grid for cell in row):
        print("Draw")
        break

    player = "O" if player == "X" else "X"