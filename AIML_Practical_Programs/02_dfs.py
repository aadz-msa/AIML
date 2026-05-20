# Aim:
# To implement Depth First Search algorithm.

# Procedure:
# 1. Create a graph using adjacency list.
# 2. Initialize a visited set to track visited nodes.
# 3. Define a recursive DFS function.
# 4. From a node, mark it as visited.
# 5. Recursively visit each unvisited neighbor.
# 6. Backtrack when no unvisited neighbors exist.
# 7. Print the traversal order.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

visited = set()
order = []

def dfs(node):
    visited.add(node)
    order.append(node)
    print(node, end=" ")
    for nxt in graph[node]:
        if nxt not in visited:
            dfs(nxt)

print("DFS Order:")
dfs('A')
print("\nVisit order:", order)
print("Total nodes visited:", len(visited))

# Sample Output:
# DFS Order:
# A B D E F C
# Visit order: ['A', 'B', 'D', 'E', 'F', 'C']
# Total nodes visited: 6

# Main Functions Used:
# def, recursion, set(), append()

# Viva Explanation:
# DFS explores one path completely using recursion before backtracking.
