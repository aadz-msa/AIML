# Aim:
# To implement A* informed search algorithm.

# Procedure:
# 1. Keep track of path cost and heuristic cost.
# 2. Choose the node with the lowest total cost.
# 3. Continue until the goal is reached.

import heapq

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 1)],
    'F': [],
    'G': []
}

heuristic = {
    'A': 6, 'B': 4, 'C': 5, 'D': 2,
    'E': 1, 'F': 6, 'G': 0
}

start = 'A'
goal = 'G'
open_list = [(heuristic[start], 0, start, [start])]

print("A* Path:")

while open_list:
    f, g, node, path = heapq.heappop(open_list)
    if node == goal:
        print(" -> ".join(path))
        break
    for nxt, cost in graph[node]:
        ng = g + cost
        nf = ng + heuristic[nxt]
        heapq.heappush(open_list, (nf, ng, nxt, path + [nxt]))

# Sample Output:
# A* Path:
# A -> B -> E -> G

# Main Functions Used:
# heapq.heappop(), heapq.heappush()

# Viva Explanation:
# A* selects the path with the lowest estimated total cost.
