import re

class BloomFilter:
    def __init__(self, size, hash_count):
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [0] * size

    def _hashes(self, item):
        # A basic custom hash function to simulate multiple hash outputs
        hashes = []
        item_str = str(item)
        for i in range(self.hash_count):
            combined = item_str + str(i)
            hash_val = 0
            for char in combined:
                hash_val = (hash_val * 31 + ord(char)) % self.size
            hashes.append(hash_val)
        return hashes

    def add(self, item):
        for hash_value in self._hashes(item):
            self.bit_array[hash_value] = 1

    def __contains__(self, item):
        return all(self.bit_array[hash_value] for hash_value in self._hashes(item))

def parse_input(input_str):
    graph = {}
    input_str = input_str.strip()
    parts = re.split(r',\s*(?=\d+:|start:|goal:)', input_str)
    start, goal = None, None

    for part in parts:
        if part.startswith("start: "):
            start = int(part.split(": ")[1])
        elif part.startswith("goal: "):
            goal = int(part.split(": ")[1])
        else:
            node, neighbors = part.split(": ", 1)
            try:
                # Manually parse the list without using ast
                neighbors = neighbors.strip()
                if not (neighbors.startswith('[') and neighbors.endswith(']')):
                    raise ValueError
                neighbors = neighbors[1:-1].strip()
                if neighbors:
                    neighbor_list = [int(x.strip()) for x in neighbors.split(',')]
                else:
                    neighbor_list = []
                graph[int(node)] = neighbor_list
            except:
                raise ValueError(f"Invalid format for neighbors list: {neighbors}")

    return graph, start, goal

def dfs(graph, start, goal):
    visited = BloomFilter(10000, 5)
    stack = [(start, [start])]

    while stack:
        node, path = stack.pop()

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None

if __name__ == "__main__":
    input_str = input().strip()
    try:
        graph, start, goal = parse_input(input_str)
        result = dfs(graph, start, goal)
        print(result if result else "No path found")
    except ValueError as e:
        print(f"Error: {e}")
