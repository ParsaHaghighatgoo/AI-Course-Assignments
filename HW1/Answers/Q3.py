import re

class DynamicUCS:
    def __init__(self, graph, edges, start, goal):
        self.graph = graph
        self.edges = edges  # {(u, v): [cost, version]}
        self.start = start
        self.goal = goal

    def ucs(self):
        pq = [(0, self.start, [])]  # (cost, node, path)
        cost_so_far = {self.start: 0}
        last_seen_versions = {}  # {node: {(u, v): version}}

        while pq:
            pq.sort()  # simple priority queue
            cost, node, path = pq.pop(0)
            path = path + [node]

            if node == self.goal:
                return path, cost

            for neighbor in self.graph.get(node, []):
                edge = (node, neighbor)
                reverse_edge = (neighbor, node)
                edge_cost, version = self.edges.get(edge, [float('inf'), 0])

                new_cost = cost + edge_cost

                # Determine if edge has changed since last visit
                seen_versions = last_seen_versions.get(neighbor, {})
                edge_version_old = seen_versions.get(edge, -1)
                reverse_edge_version_old = seen_versions.get(reverse_edge, -1)

                edge_updated = version > edge_version_old
                reverse_updated = self.edges.get(reverse_edge, [None, -1])[1] > reverse_edge_version_old

                should_revisit = edge_updated or reverse_updated

                if (neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]) or should_revisit:
                    cost_so_far[neighbor] = new_cost

                    # Track versions of edges leading to this neighbor
                    if neighbor not in last_seen_versions:
                        last_seen_versions[neighbor] = {}

                    last_seen_versions[neighbor][edge] = version
                    last_seen_versions[neighbor][reverse_edge] = self.edges.get(reverse_edge, [None, 0])[1]

                    pq.append((new_cost, neighbor, path))

        return [], float('inf')
    

    # class DynamicUCS:
    # def __init__(self, graph, edges, start, goal):
    #     self.graph = graph
    #     self.edges = edges  # {(u, v): cost}
    #     self.start = start
    #     self.goal = goal

    # def ucs(self):
    #     pq = [(0, self.start, [])]  # (cost, node, path)
    #     visited = set()
    #     cost_so_far = {self.start: 0}

    #     while pq:
    #         pq.sort()  # Sort based on cost (ascending)
    #         cost, node, path = pq.pop(0)  # Get the element with the lowest cost

    #         if node in visited:
    #             continue
    #         visited.add(node)
    #         path = path + [node]

    #         if node == self.goal:
    #             return path, cost  # Return the optimal path and total cost

    #         for neighbor in self.graph.get(node, []):
    #             edge = (node, neighbor)
    #             edge_cost = self.edges.get(edge, float('inf'))  # Get updated cost

    #             new_cost = cost + edge_cost
    #             if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
    #                 cost_so_far[neighbor] = new_cost
    #                 pq.append((new_cost, neighbor, path))

    #     return [], float('inf')  # No path found


def parse_input(input_str):
    node_pattern = r'(\d+): \[([^\]]*)\]'
    edge_pattern = r'\((\d+) (\d+) (\d+)\)'
    start_goal_pattern = r'start: (\d+), goal: (\d+)'

    graph = {}
    edges = {}

    # Parse nodes
    for node_match in re.finditer(node_pattern, input_str):
        node = int(node_match.group(1))
        neighbors = list(map(int, node_match.group(2).split())) if node_match.group(2) else []
        graph[node] = neighbors

    # Parse edges with initial version 0
    for edge_match in re.finditer(edge_pattern, input_str):
        u, v, cost = map(int, edge_match.groups())
        edges[(u, v)] = [cost, 0]
        edges[(v, u)] = [cost, 0]  # Undirected graph

    # Parse start and goal
    start_goal_match = re.search(start_goal_pattern, input_str)
    start, goal = map(int, start_goal_match.groups())

    return graph, edges, start, goal

# Optional: Function to simulate dynamic edge update
def update_edge(edges, u, v, new_cost):
    if (u, v) in edges:
        edges[(u, v)][0] = new_cost
        edges[(u, v)][1] += 1
    if (v, u) in edges:
        edges[(v, u)][0] = new_cost
        edges[(v, u)][1] += 1

if __name__ == "__main__":
    input_str = input().strip()
    graph, edges, start, goal = parse_input(input_str)

    # Example of dynamic update before the search
    # update_edge(edges, 2, 3, 1)

    ucs_solver = DynamicUCS(graph, edges, start, goal)
    path, cost = ucs_solver.ucs()

    print(path)
    print(cost)
