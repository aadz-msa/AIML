# Aim:
# To implement a simple clustering algorithm.

# Procedure:
# 1. Take data points.
# 2. Group nearby points together.
# 3. Print cluster groups.

points = [1, 2, 3, 10, 11, 12]

cluster1 = []
cluster2 = []

for p in points:
    if p <= 5:
        cluster1.append(p)
    else:
        cluster2.append(p)

print("Cluster 1:", cluster1)
print("Cluster 2:", cluster2)

# Sample Output:
# Cluster 1: [1, 2, 3]
# Cluster 2: [10, 11, 12]

# Main Functions Used:
# append(), for loop, if condition

# Viva Explanation:
# Clustering groups similar data points together.
