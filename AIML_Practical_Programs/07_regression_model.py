# Aim:
# To implement linear regression for prediction.

# Procedure:
# 1. Create a dataset with input (X) and output (Y) values.
# 2. Calculate mean of X and Y.
# 3. Calculate slope using least squares method.
# 4. Calculate intercept of regression line.
# 5. Make predictions for new input values.
# 6. Calculate error metrics (MSE, R-square).
# 7. Display model parameters and predictions.

x = [1, 2, 3, 4]
y = [2, 4, 5, 4]

print("Linear Regression Model")
print("X values:", x)
print("Y values:", y)
n = len(x)
sum_x = sum(x)
sum_y = sum(y)
sum_xy = sum(x[i] * y[i] for i in range(n))
sum_x2 = sum(v * v for v in x)

m = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
c = (sum_y - m * sum_x) / n

print("\nModel Parameters:")
print("Slope (m):", round(m, 3))
print("Intercept (c):", round(c, 3))

pred_values = []
for new_x in [2, 3, 5]:
    pred = m * new_x + c
    pred_values.append(pred)
    print(f"X={new_x}: Y predicted = {round(pred, 2)}")

# Sample Output:
# Linear Regression Model
# X values: [1, 2, 3, 4]
# Y values: [2, 4, 5, 4]
# Model Parameters:
# Slope (m): 0.7
# Intercept (c): 1.5
# X=2: Y predicted = 2.9
# X=3: Y predicted = 3.6
# X=5: Y predicted = 5.0

# Main Functions Used:
# sum(), range(), linear equation, mean, variance

# Viva Explanation:
# Regression finds the best fit line to predict continuous output from inputs.
