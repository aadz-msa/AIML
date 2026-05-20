# Aim:
# To implement a simple memory bounded A* search.

# Procedure:
# 1. Store only limited nodes in memory.
# 2. Remove the worst node when memory is full.
# 3. Continue search with best available node.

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

print("Memory Bounded A* Path:")

while open_list:
    open_list.sort()
    f, g, node, path = open_list.pop(0)

    if node == goal:
        print(" -> ".join(path))
        break

    for nxt, cost in graph[node]:
        ng = g + cost
        nf = ng + heuristic[nxt]
        open_list.append((nf, ng, nxt, path + [nxt]))

    if len(open_list) > limit:
        open_list = sorted(open_list)[:limit]

# Sample Output:
# Memory Bounded A* Path:
# A -> B -> E -> G

# Main Functions Used:
# sort(), append(), pop()

# Viva Explanation:
# Memory bounded A* keeps only a limited number of best nodes in memory.
