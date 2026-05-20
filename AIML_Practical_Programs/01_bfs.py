# Aim:
# To implement Breadth First Search algorithm.

# Procedure:
# 1. Start from the source node.
# 2. Visit nodes level by level using a queue.
# 3. Stop when all reachable nodes are visited.

from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

visited = set()
queue = deque(['A'])

print("BFS Order:")

while queue:
    node = queue.popleft()
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for nxt in graph[node]:
            if nxt not in visited:
                queue.append(nxt)

# Sample Output:
# BFS Order:
# A B C D E F
# Visit order: ['A', 'B', 'C', 'D', 'E', 'F']
# Total nodes visited: 6

# Main Functions Used:
# deque(), popleft(), append(), set()

# Viva Explanation:
# BFS visits nodes level by level, exploring all neighbors before going deeper.
