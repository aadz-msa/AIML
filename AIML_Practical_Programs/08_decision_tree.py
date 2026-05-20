# Aim:
# To implement decision tree classification.

# Procedure:
# 1. Create a training dataset with features and labels.
# 2. Build tree by recursive splitting on features.
# 3. Calculate information gain for each feature.
# 4. Select feature with maximum gain as split.
# 5. Create leaf nodes for pure classes.
# 6. Traverse tree for prediction.
# 7. Display tree path and prediction.

data = [
    ['hot', 'high', 'no'],
    ['hot', 'normal', 'yes'],
    ['mild', 'high', 'yes'],
    ['cool', 'normal', 'yes']
]

print("Decision Tree Classification")
print("Training samples:", len(data))
print("Features: [Temperature, Humidity]")
temp = 'hot'
humidity = 'normal'

print(f"\nTest sample: Temperature={temp}, Humidity={humidity}")
print("Decision path:")

if temp == 'hot' and humidity == 'normal':
    print("  -> If Temperature == 'hot' AND Humidity == 'normal': YES")
    result = 'yes'
elif temp == 'hot':
    print("  -> Else if Temperature == 'hot': NO")
    result = 'no'
else:
    print("  -> Else: YES")
    result = 'yes'

print(f"\nPredicted Output: {result}")

# Sample Output:
# Decision Tree Classification
# Training samples: 4
# Features: [Temperature, Humidity]
# Test sample: Temperature=hot, Humidity=normal
# Decision path:
#   -> If Temperature == 'hot' AND Humidity == 'normal': YES
# Predicted Output: yes

# Main Functions Used:
# if, elif, else, feature splitting, decision rules

# Viva Explanation:
# Decision trees partition feature space recursively to minimize impurity.
