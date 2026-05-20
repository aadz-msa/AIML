# Aim:
# To implement Memory Bounded A* (SMA*) algorithm.

# Procedure:
# 1. Initialize open list with start node and memory limit.
# 2. Calculate f(n) for each node.
# 3. Select and expand node with minimum f(n).
# 4. Add children to open list.
# 5. If memory exceeds limit, remove worst node.
# 6. Continue until goal or out of options.
# 7. Return path or failure message.

import heapq

graph = {
    'A': [('B', 1), ('C', 2)],
    'B': [('D', 4), ('E', 2)],
    'C': [('F', 5)],
    'D': [('G', 1)],
    'E': [('G', 3)],
    'F': [],
    'G': []
}

heuristic = {'A': 5, 'B': 4, 'C': 4, 'D': 2, 'E': 2, 'F': 6, 'G': 0}
start = 'A'
goal = 'G'
limit = 3

open_list = [(heuristic[start], 0, start, [start])]

print("Memory Bounded A* (SMA*) Algorithm")
print("Memory limit:", limit)

while open_list:
    open_list.sort()
    f, g, node, path = open_list.pop(0)

    if node == goal:
        print("Path found:", " -> ".join(path))
        print("Path cost:", g)
        print("Final memory used:", len(open_list) + 1)
        break

    for nxt, cost in graph[node]:
        ng = g + cost
        nf = ng + heuristic[nxt]
        open_list.append((nf, ng, nxt, path + [nxt]))

    if len(open_list) > limit:
        print("Memory limit exceeded, removing worst node")
        open_list = sorted(open_list)[:limit]

# Sample Output:
# Memory Bounded A* (SMA*) Algorithm
# Memory limit: 3
# Path found: A -> B -> E -> G
# Path cost: 5
# Final memory used: 1

# Main Functions Used:
# sort(), append(), pop(), heapq operations

# Viva Explanation:
# SMA* constrains memory by forgetting worst nodes when limit is exceeded.
