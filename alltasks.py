# Task 1 and 2 - DFS and BFS

graph = {
    'A': ['C', 'B', 'D'],
    'B': ['A', 'C', 'E', 'G'],
    'C': ['A', 'B', 'D'],
    'D': ['C', 'A'],
    'E': ['G', 'F', 'B'],
    'F': ['G', 'E'],
    'G': ['F', 'B']
}


# DFS 

visited = []

def dfs(node):

    if node not in visited:

        visited.append(node)

        for neighbor in graph[node]:
            dfs(neighbor)


dfs('A')

print("DFS:")
print(visited)



# BFS 

visited = []
queue = []

visited.append('A')
queue.append('A')

while queue:

    node = queue.pop(0)

    for neighbor in graph[node]:

        if neighbor not in visited:

            visited.append(neighbor)
            queue.append(neighbor)

print("\nBFS:")
print(visited)



# Task 4 - Shortest path
roads = {
    'Edinburgh': {'Stirling': 50, 'Perth': 100},
    'Stirling': {'Perth': 40},
    'Perth': {'Dundee': 60}
}

distance = (
    roads['Edinburgh']['Stirling'] +
    roads['Stirling']['Perth'] +
    roads['Perth']['Dundee']
)

print("\nShortest Path:")
print("Edinburgh -> Stirling -> Perth -> Dundee")

print("Distance:")
print(distance)