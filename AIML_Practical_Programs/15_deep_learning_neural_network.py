# Aim:
# To develop a deep learning neural network.

# Procedure:
# 1. Create multiple layers.
# 2. Pass input through each layer.
# 3. Print the final output.

import numpy as np

x = np.array([1, 2])

w1 = np.array([[0.5, 0.2], [0.3, 0.4]])
w2 = np.array([[0.6], [0.7]])

h = np.dot(x, w1)
out = np.dot(h, w2)

print("Deep Learning Output:", round(float(out), 2))

# Sample Output:
# Deep Learning Output:
# 2.38

# Main Functions Used:
# numpy array, np.dot(), print()

# Viva Explanation:
# Deep learning uses multiple layers to learn complex patterns.
