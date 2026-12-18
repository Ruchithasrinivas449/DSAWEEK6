from collections import deque


def shortest_path_with_all_keys(grid):
    rows = len(grid)
    cols = len(grid[0])

    start = None
    key_bits = {}

    for row in range(rows):
        for col in range(cols):
            cell = grid[row][col]

            if cell == "@":
                start = (row, col)
            elif cell.islower():
                if cell not in key_bits:
                    key_bits[cell] = 1 << len(key_bits)

    if not key_bits:
        return 0

    all_keys = (1 << len(key_bits)) - 1
    queue = deque([(start[0], start[1], 0, 0)])
    visited = {(start[0], start[1], 0)}

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        row, col, mask, steps = queue.popleft()

        if mask == all_keys:
            return steps

        for dr, dc in directions:
            next_row = row + dr
            next_col = col + dc

            if not (0 <= next_row < rows and 0 <= next_col < cols):
                continue

            cell = grid[next_row][next_col]

            if cell == "#":
                continue

            next_mask = mask

            if cell.isupper():
                needed_key = cell.lower()

                if needed_key in key_bits and not (mask & key_bits[needed_key]):
                    continue

            if cell.islower():
                next_mask |= key_bits[cell]

            state = (next_row, next_col, next_mask)

            if state not in visited:
                visited.add(state)
                queue.append((next_row, next_col, next_mask, steps + 1))

    return -1