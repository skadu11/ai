Q.1) Write a python program using mean end analysis algorithmproblem of transforming a string of
lowercase letters into another string.


def mean_end_analysis(start, goal):
    current_state = list(start)
    goal_state = list(goal)
    steps = 0
    while current_state != goal_state:
        for i in range(len(current_state)):
            if current_state[i] != goal_state[i]:
                print(f"Change character at position {i + 1} from '{current_state[i]}' to '{goal_state[i]}'")
                current_state[i] = goal_state[i]
        steps += 1
    print(f"Transformation completed in {steps} steps.")
if __name__ == "__main__":
    start_string = input("Enter the starting string: ").lower()
    goal_string = input("Enter the goal string: ").lower()
    if len(start_string) != len(goal_string):
        print("Strings must be of the same length.")
    else:
        mean_end_analysis(start_string, goal_string)




        
        
  
