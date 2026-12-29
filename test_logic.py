from logic import apply_move, can_move, is_adjacent, is_solved

SAMPLE_LEVEL = {
    "name": "Test 3x3",
    "grid_size": 3,
    "numbers": {(0, 0): 1, (1, 1): 2, (2, 2): 3},
}


def test_is_adjacent():
    assert is_adjacent((0, 0), (0, 1))
    assert is_adjacent((1, 1), (0, 1))
    assert not is_adjacent((0, 0), (1, 1))
    assert not is_adjacent((0, 0), (0, 2))


def test_can_move():
    # Must start on 1
    assert can_move([], (0, 0), SAMPLE_LEVEL)
    assert not can_move([], (0, 1), SAMPLE_LEVEL)

    # Bounds, diagonal, and revisit checks
    assert not can_move([(0, 0)], (-1, 0), SAMPLE_LEVEL)
    assert not can_move([(0, 0)], (1, 1), SAMPLE_LEVEL)
    assert not can_move([(0, 0), (0, 1)], (0, 0), SAMPLE_LEVEL)

    # Number sequence checks
    skip_path = [(0, 0), (1, 0), (2, 0), (2, 1)]
    assert not can_move(skip_path, (2, 2), SAMPLE_LEVEL)

    valid_path = [(0, 0), (0, 1), (0, 2), (1, 2)]
    assert can_move(valid_path, (1, 1), SAMPLE_LEVEL)


def test_is_solved():
    # Incomplete path
    assert not is_solved([(0, 0), (0, 1)], SAMPLE_LEVEL)

    # Reached final number without filling every cell
    early_finish = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)]
    assert not is_solved(early_finish, SAMPLE_LEVEL)

    # Full grid, but numbers visited out of order and wrong end cell
    wrong_order = [
        (0, 0), (1, 0), (2, 0),
        (2, 1), (2, 2), (1, 2),
        (1, 1), (0, 1), (0, 2),
    ]
    assert not is_solved(wrong_order, SAMPLE_LEVEL)

    # Valid complete solution
    full_solution = [
        (0, 0), (0, 1), (0, 2),
        (1, 2), (1, 1), (1, 0),
        (2, 0), (2, 1), (2, 2),
    ]
    assert is_solved(full_solution, SAMPLE_LEVEL)


def test_undo_and_apply():
    path = [(0, 0), (0, 1), (0, 2)]
    assert apply_move(path, (0, 1), SAMPLE_LEVEL)
    assert path == [(0, 0), (0, 1)]

    assert apply_move(path, (0, 0), SAMPLE_LEVEL)
    assert path == [(0, 0)]


if __name__ == "__main__":
    test_is_adjacent()
    test_can_move()
    test_is_solved()
    test_undo_and_apply()
    print("All logic tests passed!")