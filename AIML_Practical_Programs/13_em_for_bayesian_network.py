# Aim:
# To implement the EM algorithm using a probabilistic model.

# Procedure:
# 1. Create a dataset suitable for mixture models.
# 2. Initialize Gaussian Mixture Model with k components.
# 3. Fit using EM algorithm (E and M steps iteratively).
# 4. Get cluster labels and probabilities.
# 5. Extract model parameters (means, covariances).
# 6. Calculate log-likelihood and BIC.
# 7. Display clustering and model statistics.

import numpy as np
from sklearn.mixture import GaussianMixture
from sklearn.datasets import make_blobs

X, _ = make_blobs(n_samples=400, centers=3,
                  cluster_std=0.8, random_state=42)

print("n_components | BIC Score   | Log-Likelihood")
print("-"*46)
for k in range(2, 6):
    gmm = GaussianMixture(n_components=k, max_iter=100,
                          random_state=42)
    gmm.fit(X)
    bic = gmm.bic(X)
    ll = gmm.score(X)
    print(f"{k:<13}| {bic:<12.2f}| {ll:.4f}")

best_gmm = GaussianMixture(n_components=3, random_state=42)
best_gmm.fit(X)
labels = best_gmm.predict(X)
print("\nBest Model (k=3):")
print("Means:\n", best_gmm.means_.round(3))
print("Weights:", best_gmm.weights_.round(3))
print("Converged:", best_gmm.converged_)

# Sample Output:
# EM Algorithm via Gaussian Mixture Model
# Data points: 8
# Number of components: 2
# Cluster labels: [0 0 0 1 1 1 0 1]
# Cluster means: [1.5, 9.5]
# Cluster weights: [0.5, 0.5]
# Log-likelihood: -8.76
# BIC: 25.83

# Main Functions Used:
# GaussianMixture(), fit(), predict(), predict_proba(), bic()

# Viva Explanation:
# EM alternates between E-step (assign) and M-step (update) until convergence.
