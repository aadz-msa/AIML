# Aim:
# To implement A* informed search algorithm.

# Procedure:
# 1. Create a graph with node costs and heuristic values.
# 2. Initialize open list with start node and heuristic value.
# 3. Calculate f(n) = g(n) + h(n) for each node.
# 4. Pop node with minimum f(n) from open list.
# 5. Check if goal is reached.
# 6. If not, add unvisited neighbors to open list.
# 7. Repeat until goal is found.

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
closed = set()

print("A* Search Algorithm")
print("Start:", start, "Goal:", goal)

while open_list:
    f, g, node, path = heapq.heappop(open_list)
    
    if node in closed:
        continue
    closed.add(node)
    
    if node == goal:
        print("Path found:", " -> ".join(path))
        print("Path cost:", g)
        break
    
    for nxt, cost in graph[node]:
        if nxt not in closed:
            ng = g + cost
            nf = ng + heuristic[nxt]
            heapq.heappush(open_list, (nf, ng, nxt, path + [nxt]))

# Sample Output:
# A* Search Algorithm
# Start: A Goal: G
# Path found: A -> B -> E -> G
# Path cost: 2

# Main Functions Used:
# heapq.heappop(), heapq.heappush(), set()

# Viva Explanation:
# A* uses heuristics to guide search toward goal with lowest cost path.
