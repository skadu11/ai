Write a Python program to implement A* algorithm. Refer the following graph as an Input for the program. 

import heapq

class Node:
    def __init__(self, name, g=0, h=0):
        self.name = name  # Node name (identifier)
        self.g = g        # Cost from start node
        self.h = h        # Heuristic cost to goal node
        self.f = g + h    # Total cost

    def __lt__(self, other):
        return self.f < other.f

def heuristic(node, goal):
    # Example heuristic function (Manhattan distance)
    return abs(goal[0] - node[0]) + abs(goal[1] - node[1])

def a_star(graph, start, goal):
    open_list = []
    closed_list = set()

    start_node = Node(start, g=0, h=heuristic(start, goal))
    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)

        # If we reach the goal node, return the path
        if current_node.name == goal:
            return current_node.g

        closed_list.add(current_node.name)

        for neighbor, cost in graph[current_node.name].items():
            if neighbor in closed_list:
                continue

            g = current_node.g + cost
            h = heuristic(neighbor, goal)
            neighbor_node = Node(neighbor, g=g, h=h)

            # Check if neighbor is already in the open list
            if any(node.name == neighbor and node.g <= g for node in open_list):
                continue

            heapq.heappush(open_list, neighbor_node)

    return None  # Return None if no path is found

def main():
    # Define the graph as an adjacency list
    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'D': 2, 'E': 5},
        'C': {'A': 4, 'E': 3},
        'D': {'B': 2, 'G': 5},
        'E': {'B': 5, 'C': 3, 'G': 1},
        'G': {'D': 5, 'E': 1}
    }

    start = 'A'
    goal = 'G'

    result = a_star(graph, start, goal)

    if result is not None:
        print(f"The shortest path from {start} to {goal} has a cost of {result}.")
    else:
        print(f"No path found from {start} to {goal}.")

if __name__ == "__main__":
    main()

