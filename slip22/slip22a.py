Q.1) Write a Program to Implement Alpha-Beta Pruning using Python.

import math
def alpha_beta_pruning(state, depth, alpha, beta, maximizing_player):
    if depth == 0 or is_terminal(state):
        return evaluate(state)
    if maximizing_player:
        value = float('-inf')
        for child in generate_children(state):
            value = max(value, alpha_beta_pruning(child, depth - 1, alpha, beta, False))
            alpha = max(alpha, value)
            if beta <= alpha:
                break  # Beta cutoff
        return value
    else:
        value = float('inf')
        for child in generate_children(state):
            value = min(value, alpha_beta_pruning(child, depth - 1, alpha, beta, True))
            beta = min(beta, value)
            if beta <= alpha:
                break  # Alpha cutoff
        return value
def is_terminal(state):
    return True
def evaluate(state):
    return 0
def generate_children(state):
    return []
if __name__ == "__main__":
    initial_state = {}  # Replace with your initial state
    depth = 3  # Set the desired depth of the search tree
    result = alpha_beta_pruning(initial_state, depth, float('-inf'), float('inf'), True)
    print(f"Alpha-Beta Pruning Result: {result}")


