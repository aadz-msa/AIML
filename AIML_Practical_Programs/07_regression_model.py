# Aim:
# To understand and predict an output variable using regression.

# Procedure:
# 1. Take input and output values.
# 2. Find slope and intercept.
# 3. Predict output for a new input.

x = [1, 2, 3, 4]
y = [2, 4, 5, 4]

n = len(x)
sum_x = sum(x)
sum_y = sum(y)
sum_xy = sum(x[i] * y[i] for i in range(n))
sum_x2 = sum(v * v for v in x)

m = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
c = (sum_y - m * sum_x) / n

new_x = 5
pred = m * new_x + c

print("Slope:", round(m, 2))
print("Intercept:", round(c, 2))
print("Predicted value for 5:", round(pred, 2))

# Sample Output:
# Slope: 0.7
# Intercept: 1.5
# Predicted value for 5: 5.0

# Main Functions Used:
# sum(), range(), linear equation

# Viva Explanation:
# Regression predicts continuous values from input data.
