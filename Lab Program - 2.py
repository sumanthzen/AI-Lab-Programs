
# 8 Puzzle using DFS and IDS

initial = (1, 2, 3,
           0, 4, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# ---------------------------------------------------------
# GENERATE POSSIBLE NEXT STATES
# ---------------------------------------------------------

def get_neighbors(state):

    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbors = []

    for dr, dc in moves:

        r = row + dr
        c = col + dc

        if 0 <= r < 3 and 0 <= c < 3:

            pos = r * 3 + c

            board = list(state)

            board[zero], board[pos] = board[pos], board[zero]

            neighbors.append(tuple(board))

    return neighbors


# ---------------------------------------------------------
# MANHATTAN DISTANCE
# Used to prioritize promising states in DFS
# ---------------------------------------------------------

def manhattan_distance(state):

    distance = 0

    for i in range(9):

        tile = state[i]

        if tile != 0:

            goal_position = goal.index(tile)

            row1, col1 = divmod(i, 3)
            row2, col2 = divmod(goal_position, 3)

            distance += abs(row1 - row2) + abs(col1 - col2)

    return distance


# ---------------------------------------------------------
# DISPLAY PUZZLE
# ---------------------------------------------------------

def display(state):

    for i in range(0, 9, 3):

        print(state[i:i+3])

    print()


# ---------------------------------------------------------
# DFS - DEPTH FIRST SEARCH
# ---------------------------------------------------------

def dfs(initial, goal):

    stack = [initial]

    visited = {initial}

    parent = {initial: None}

    while stack:

        state = stack.pop()

        if state == goal:

            path = []

            while state is not None:

                path.append(state)

                state = parent[state]

            return path[::-1]

        # Sort successors by Manhattan distance
        neighbors = get_neighbors(state)

        neighbors.sort(key=manhattan_distance)

        # Reverse insertion because stack follows LIFO
        for next_state in reversed(neighbors):

            if next_state not in visited:

                visited.add(next_state)

                parent[next_state] = state

                stack.append(next_state)

    return None


# ---------------------------------------------------------
# DEPTH LIMITED DFS
# Used by IDS
# ---------------------------------------------------------

def depth_limited_dfs(state, goal, depth, path):

    if state == goal:

        return path

    if depth == 0:

        return None

    for next_state in get_neighbors(state):

        if next_state not in path:

            result = depth_limited_dfs(
                next_state,
                goal,
                depth - 1,
                path + [next_state]
            )

            if result is not None:

                return result

    return None


# ---------------------------------------------------------
# IDS - ITERATIVE DEEPENING SEARCH
# ---------------------------------------------------------

def ids(initial, goal):

    depth = 0

    while True:

        print("Searching at depth:", depth)

        result = depth_limited_dfs(
            initial,
            goal,
            depth,
            [initial]
        )

        if result is not None:

            return result

        depth += 1


# ---------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------

# ---------------- DFS EXECUTION ----------------

print("\n========== DFS ==========")

solution = dfs(initial, goal)

if solution:

    print("Goal Found!")

    print("Number of moves:", len(solution) - 1)

    for step, state in enumerate(solution):

        print("Step", step)

        display(state)

else:

    print("No solution found")


# ---------------- IDS EXECUTION ----------------

print("\n========== IDS ==========")

solution = ids(initial, goal)

if solution:

    print("\nGoal Found!")

    print("Number of moves:", len(solution) - 1)

    for step, state in enumerate(solution):

        print("Step", step)

        display(state)

else:

    print("No solution found")


