import re

class NodeRecord:
    def __init__(self, node, depth, parent):
        self.node = node
        self.depth = depth
        self.parent = parent

class Graph:
    def __init__(self):
        self.graph = {}
        self.max_depth_limit = 10**6

    def add_edge(self, node, neighbors):
        self.graph[node] = sorted(neighbors)

    def iddfs(self, start, goal):
        if start == goal:
            return [start]

        depth_limit = 1
        previous_explored_set = set()

        while depth_limit <= self.max_depth_limit:
            visited = set()
            found, path, explored_nodes = self.dfs_limited(start, goal, depth_limit, visited, previous_explored_set)

            if found:
                return path

            if explored_nodes == 0:
                return "None"

            exploration_ratio = explored_nodes / (depth_limit * 10 + 1)
            growth_factor = 1 + exploration_ratio
            new_depth_limit = max(depth_limit + 1, int(depth_limit * growth_factor))
            depth_limit = min(new_depth_limit, depth_limit + 5)

            if depth_limit % 10 == 0:
                previous_explored_set.clear()

            previous_explored_set.update(visited)

        return "None"

    def dfs_limited(self, start_node, goal, limit, visited, previous_explored_set):
        stack = [NodeRecord(start_node, 0, None)]
        explored_count = 0

        while stack:
            record = stack.pop()
            if record.node in visited:
                continue
            visited.add(record.node)
            explored_count += 1

            if record.node == goal:
                path = []
                while record is not None:
                    path.append(record.node)
                    record = record.parent
                return True, list(reversed(path)), explored_count

            if record.depth < limit:
                for neighbor in reversed(sorted(self.graph.get(record.node, []))):
                    if neighbor not in visited:
                        stack.append(NodeRecord(neighbor, record.depth + 1, record))

        return False, [], explored_count


def parse_input(graph_str):
    try:
        pattern = r"(\w+):\s*(\[.*?\]|\d+)"
        matches = re.findall(pattern, graph_str)

        graph = Graph()
        start, goal = None, None

        for key, value in matches:
            if key == "start":
                start = int(value)
            elif key == "goal":
                goal = int(value)
            else:
                neighbors_str = value.strip()
                if neighbors_str.startswith("[") and neighbors_str.endswith("]"):
                    neighbors = [int(x.strip()) for x in neighbors_str[1:-1].split(",") if x.strip()]
                    graph.add_edge(int(key), neighbors)
                else:
                    raise ValueError(f"Invalid adjacency list format: {value}")

        if start is None or goal is None:
            raise ValueError("Start or goal not specified correctly.")
        return graph, start, goal
    except Exception as e:
        raise ValueError(f"Error parsing input: {e}")


def main():
    try:
        input_str = input().strip()
        graph, start, goal = parse_input(input_str)
        solution_path = graph.iddfs(start, goal)
        print(str(solution_path))
    except ValueError as e:
        print(f"Input Error: {e}")

if __name__ == "__main__":
    main()
