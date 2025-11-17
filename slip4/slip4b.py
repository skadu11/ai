#BFS using python
from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, node1, node2):
        # Add edges for an undirected graph
        if node1 not in self.graph:
            self.graph[node1] = []
        if node2 not in self.graph:
            self.graph[node2] = []
        self.graph[node1].append(node2)
        self.graph[node2].append(node1)

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        current, path = queue.popleft()

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))

    return None

# Example Usage:
# Create an undirected graph and add edges
g = Graph()
g.add_edge('1', '2')
g.add_edge('1', '3')
g.add_edge('2', '4')
g.add_edge('2', '5')
g.add_edge('3', '6')
g.add_edge('3', '7')
g.add_edge('4', '8')
g.add_edge('5', '8')
g.add_edge('6', '8')
g.add_edge('7', '8')

# Perform BFS from node '1' to '8'
initial_node = '1'
goal_node = '8'
result_path = bfs(g.graph, initial_node, goal_node)

# Display the result
if result_path:
    print(f"Path from {initial_node} to {goal_node}: {result_path}")
else:
    print(f"No path found from {initial_node} to {goal_node}")

Output:

Path from 1 to 8: ['1', '2', '4', '8']
