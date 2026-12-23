
# DFS - Depth First Search

# Creating a graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# DFS function
def dfs(graph, node, visited):

    if node not in visited:

        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)


# Calling DFS
visited = set()

print("DFS Traversal:")
dfs(graph, 'A', visited)
