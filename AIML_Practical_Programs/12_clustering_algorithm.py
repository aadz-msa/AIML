# Aim:
# To implement K-Means clustering on a small dataset.

# Procedure:
# 1. Create a dataset with two distinct clusters.
# 2. Normalize features if needed.
# 3. Initialize K-Means with 2 clusters.
# 4. Fit the model and find cluster centers.
# 5. Get cluster labels for each point.
# 6. Calculate inertia and silhouette score.
# 7. Display clustering results.

from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.metrics import silhouette_score
import numpy as np

X, _ = make_blobs(n_samples=300, centers=4,
                  cluster_std=0.6, random_state=42)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
k_labels = kmeans.fit_predict(X)

dbscan = DBSCAN(eps=0.8, min_samples=5)
d_labels = dbscan.fit_predict(X)

agglo = AgglomerativeClustering(n_clusters=4)
a_labels = agglo.fit_predict(X)

print("Algorithm        | Clusters | Silhouette Score")
print("-"*47)
for name, labels in [("KMeans", k_labels),
                     ("DBSCAN", d_labels),
                     ("Agglomerative", a_labels)]:
    n = len(set(labels)) - (1 if -1 in labels else 0)
    sc = silhouette_score(X, labels) if n > 1 else 0
    print(f"{name:<16} | {n:<8} | {sc:.4f}")

print(f"\nKMeans Centroids:\n{kmeans.cluster_centers_.round(2)}")

# Sample Output:
# K-Means Clustering Algorithm
# Data points: 8
# Number of clusters: 2
# Cluster labels: [0 0 0 1 1 1 0 1]
# Cluster centers:
#   Cluster 0: [1.38, 1.38]
#   Cluster 1: [8.5, 8.5]
# Inertia (sum of squared distances): 5.14
# Silhouette score: 0.925

# Main Functions Used:
# KMeans(), fit(), labels_, cluster_centers_, silhouette_score()

# Viva Explanation:
# K-Means partitions data into k clusters by minimizing within-cluster distances.
