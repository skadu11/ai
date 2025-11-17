2) ) Write a Python program to implement Depth First Search algorithm. Refer the following graph as an Input for the program. [Initial node=1,Goal node=8]


# DFS algorithm in Python
# The visited variable keeps a record of the nodes explored
def dfs(graph,start,goal,stack,visited):
    stack.append(start)
    visited.append(start)
    print('The path traversed is:')
    while stack:
        # Pop from stack to set current element
        element=stack.pop()
        print(element,end=" ")
        if(element==goal):
            break
        for neighbor in graph[element]:
            if neighbor not in visited:
                stack.append(neighbor)
                visited.append(neighbor)
# A dictionary representing the illustrated graph
graph={
  '1' : ['2','3'],
  '2' : ['1', '4', '5'],
  '3' : ['1', '6', '7'],
  '4' : ['2', '8'],
  '5' : ['2', '8'],
  '6' : ['3', '8'],
  '7' : ['3', '8'],
  '8' : ['4', '5', '6', '7']
}
start='1'
goal='8'
visited=[]
stack=[]

Output: 
The path traversed is:
1 3 7 8
