def is_adjacent(a, b):
    row1, col1 = a
    row2, col2 = b
    return abs(row1 - row2) + abs(col1 - col2) == 1


def can_move(path, cell, level):
    grid_size = level["grid_size"]
    numbers = level["numbers"]
    row, col = cell

    # Target cell must be inside the grid
    if not (0 <= row < grid_size and 0 <= col < grid_size):
        return False

    # Empty path must start on number 1
    if len(path) == 0:
        return numbers.get(cell) == 1

    # Must move to a neighbor that is not already on the path
    if not is_adjacent(path[-1], cell) or cell in path:
        return False

    # Find the last number reached so far
    last_number = 0
    for pos in path:
        if pos in numbers:
            last_number = numbers[pos]

    max_number = max(numbers.values())

    # Cannot move further after reaching the final number
    if last_number == max_number:
        return False

    # If the target cell has a number, it must be the exact next one
    if cell in numbers and numbers[cell] != last_number + 1:
        return False

    return True


def is_solved(path, level):
    grid_size = level["grid_size"]
    numbers = level["numbers"]
    total_cells = grid_size * grid_size

    # Every cell in the grid must be visited exactly once
    if len(path) != total_cells or len(set(path)) != total_cells:
        return False

    # Every cell in the path must be inside the grid
    for row, col in path:
        if not (0 <= row < grid_size and 0 <= col < grid_size):
            return False

    # Consecutive steps must be orthogonally adjacent
    for i in range(len(path) - 1):
        if not is_adjacent(path[i], path[i + 1]):
            return False

    # Path must start at 1 and end at the highest number
    max_number = max(numbers.values())
    if numbers.get(path[0]) != 1 or numbers.get(path[-1]) != max_number:
        return False

    # Numbers must appear in order: 1, 2, ..., k
    visited_numbers = []
    for pos in path:
        if pos in numbers:
            visited_numbers.append(numbers[pos])

    return visited_numbers == list(range(1, max_number + 1))


def find_start_cell(level):
    for cell, value in level["numbers"].items():
        if value == 1:
            return cell
    return None


def apply_move(path, cell, level):
    # Moving back onto the previous cell undoes the last step
    if len(path) >= 2 and cell == path[-2]:
        path.pop()
        return True

    if can_move(path, cell, level):
        path.append(cell)
        return True

    return False