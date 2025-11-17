Q.1) Python program that demonstrates the hill climbing algorithm to find the maximum of a
mathematical function.

def objective_function(x):
    return -(x ** 2)
def hill_climbing(initial_position, step_size, max_iterations):
    current_position = initial_position
    for _ in range(max_iterations):
        current_value = objective_function(current_position)
        neighboring_positions = [current_position + step_size, current_position - step_size]
        next_position = max(neighboring_positions, key=objective_function)
        next_value = objective_function(next_position)
        if next_value > current_value:
            current_position = next_position
        else:
            break
    return current_position, objective_function(current_position)
if __name__ == "__main__":
    initial_position = float(input("Enter initial position: "))
    step_size = float(input("Enter step size: "))
    max_iterations = int(input("Enter maximum number of iterations: "))
    max_position, max_value = hill_climbing(initial_position, step_size, max_iterations)
    print(f"Maximum value found at position {max_position} with value {max_value}.")

