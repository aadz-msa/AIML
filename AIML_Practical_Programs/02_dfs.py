# Aim:
# To implement Depth First Search algorithm.

# Procedure:
# 1. Start from the source node.
# 2. Visit one path completely before backtracking.
# 3. Use recursion or stack to traverse nodes.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

visited = set()

def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for nxt in graph[node]:
            dfs(nxt)

print("DFS Order:")
dfs('A')

# Sample Output:
# DFS Order:
# A B D E F C

# Main Functions Used:
# def, recursion, set()

# Viva Explanation:
# DFS explores a branch fully before moving to the next branch.
