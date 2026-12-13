from collections import deque


def read_tiles(label):
    while True:
        tiles = []
        for row in range(1, 4):
            while True:
                entry = input(
                    f"Enter {label} tiles, row {row} (three numbers, use 0 for blank): "
                )
                try:
                    row_tiles = list(map(int, entry.split()))
                except ValueError:
                    print("Please enter exactly three numbers from 0 to 8.")
                    continue

                if len(row_tiles) == 3 and all(0 <= tile <= 8 for tile in row_tiles):
                    tiles.extend(row_tiles)
                    break
                print("Please enter exactly three numbers from 0 to 8.")

        if set(tiles) == set(range(9)):
            return tuple(tiles)

        print("Enter each number from 0 to 8 exactly once.")


def solve(start, goal):
    queue = deque([(start, [])])
    visited = {start}
    moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path

        blank = state.index(0)
        row, col = divmod(blank, 3)

        for dr, dc, name in moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                other = new_row * 3 + new_col
                next_state = list(state)
                next_state[blank], next_state[other] = next_state[other], next_state[blank]
                next_state = tuple(next_state)
                if next_state not in visited:
                    visited.add(next_state)
                    queue.append((next_state, path + [name]))

    return None


start = read_tiles("starting")
goal = read_tiles("goal")

solution = solve(start, goal)
if solution is None:
    print("No solution exists")
else:
    print("Moves:", solution)
    print("Number of moves:", len(solution))
