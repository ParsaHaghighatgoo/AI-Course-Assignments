def parse_input(input_str):
    """Parses the input graph from a single-line string format."""
    graph = {}
    start, goal = None, None

    # Split by ', ' to separate node definitions
    parts = input_str.split(', ')

    for part in parts:
        if "start:" in part:
            start = int(part.split(":")[1].strip())
        elif "goal:" in part:
            goal = int(part.split(":")[1].strip())
        else:
            node, neighbors = part.split(":")
            node = int(node.strip())
            # Remove brackets and split by comma
            neighbors = [int(x) for x in neighbors.strip(" []").split(',')] if neighbors.strip(" []") else []
            graph[node] = neighbors

    return graph, start, goal

def bidirectional_bfs(graph, start, goal):
    """Performs bidirectional BFS to find the shortest path. Returns None if no path exists."""
    if start == goal:
        return [start]

    # Two frontiers for BFS from start and goal
    front_start = [start]
    front_goal = [goal]

    # Parent maps to reconstruct paths
    parent_start = {start: None}
    parent_goal = {goal: None}

    # Visited sets
    visited_start = {start}
    visited_goal = {goal}

    while front_start and front_goal:
        # Expand from the start side
        meeting_node = expand_layer(graph, front_start, parent_start, visited_start, visited_goal)
        if meeting_node:
            return construct_path(parent_start, parent_goal, meeting_node)

        # Expand from the goal side
        meeting_node = expand_layer(graph, front_goal, parent_goal, visited_goal, visited_start)
        if meeting_node:
            return construct_path(parent_start, parent_goal, meeting_node)

    return None  # No path found

def expand_layer(graph, frontier, parent_this, visited_this, visited_other):
    """Expands the current frontier by one level and checks for a meeting point."""
    new_frontier = []
    for node in frontier:
        for neighbor in graph.get(node, []):
            if neighbor not in visited_this:
                visited_this.add(neighbor)
                parent_this[neighbor] = node
                new_frontier.append(neighbor)

                # If we find the intersection, return the meeting node
                if neighbor in visited_other:
                    return neighbor
    frontier.clear()
    frontier.extend(new_frontier)
    return None

def construct_path(parent_start, parent_goal, meeting_node):
    """Reconstructs the shortest path from start to goal."""
    path_start = []
    node = meeting_node
    while node is not None:
        path_start.append(node)
        node = parent_start[node]

    path_goal = []
    node = parent_goal[meeting_node]
    while node is not None:
        path_goal.append(node)
        node = parent_goal[node]

    return path_start[::-1] + path_goal

if __name__ == "__main__":
    input_str = input().strip()  # Read input as a single line
    graph, start, goal = parse_input(input_str)
    path = bidirectional_bfs(graph, start, goal)
    print(path if path else None)
