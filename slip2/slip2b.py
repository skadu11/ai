SLIP2b

# DFS algorithm in Python
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, start, end):
        if start not in self.graph:
            self.graph[start] = []
        self.graph[start].append(end)

def dfs(graph, current, goal, path=[]):
    path = path + [current]

    if current == goal:
        return path

    if current not in graph:
        return None

    for neighbor in graph[current]:
        if neighbor not in path:
            new_path = dfs(graph, neighbor, goal, path)
            if new_path:
                return new_path

    return None

# Example Usage:
# Create a directed graph and add edges
g = Graph()
g.add_edge('1', '2')
g.add_edge('1', '3')
g.add_edge('2', '4')
g.add_edge('3', '2')
g.add_edge('4', '5')
g.add_edge('4', '6')
g.add_edge('5', '3')
g.add_edge('5', '7')
g.add_edge('7', '6')

# Perform DFS from node '1' to '7'
initial_node = '1'
goal_node = '7'
result_path = dfs(g.graph, initial_node, goal_node)

# Display the result
if result_path:
    print(f"Path from {initial_node} to {goal_node}: {result_path}")
else:
    print(f"No path found from {initial_node} to {goal_node}")

Output:
Path from 1 to 7: ['1', '2', '4', '5', '7']
