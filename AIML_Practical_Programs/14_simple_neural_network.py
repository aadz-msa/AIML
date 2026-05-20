# Aim:
# To develop a simple neural network model.

# Procedure:
# 1. Take input and output values.
# 2. Multiply by weights.
# 3. Apply activation and print result.

x = 1
w = 0.8
b = 0.2

z = x * w + b

if z > 0.5:
    y = 1
else:
    y = 0

print("Neural Network Output:", y)

# Sample Output:
# Neural Network Output:
# 1

# Main Functions Used:
# multiplication, if condition, variables

# Viva Explanation:
# A neural network learns patterns using weights and activation.
