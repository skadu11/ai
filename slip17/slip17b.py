Q.2) Write a Python program to implement A* algorithm. Refer the following graph as an Input for
the program.[ Start vertex is A and Goal Vertex is G].

import heapq
class Graph:
    def __init__(self):
        self.graph = {}
    def add_edge(self, start, end, cost):
        if start not in self.graph:
            self.graph[start] = []
        self.graph[start].append((end, cost))
    def astar(self, start, goal):
        open_set = [(0, start, [])]
        closed_set = set()
        while open_set:
            current_cost, current_node, current_path = heapq.heappop(open_set)
            if current_node == goal:
                return current_path + [current_node]
            if current_node in closed_set:
                continue
            closed_set.add(current_node)
            for neighbor, cost in self.graph.get(current_node, []):
                if neighbor not in closed_set:
                    heapq.heappush(open_set, (current_cost + cost + heuristic(neighbor, goal), neighbor, current_path + [current_node]))
        return None
def heuristic(node, goal):
    coordinates = {
        'A': (0, 0),
        'B': (1, 2),
        'C': (2
