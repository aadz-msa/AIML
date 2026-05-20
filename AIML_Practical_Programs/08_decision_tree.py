# Aim:
# To build a decision tree for prediction.

# Procedure:
# 1. Load a small dataset.
# 2. Split data using a simple rule.
# 3. Predict class for a new input.

data = [
    ['hot', 'high', 'no'],
    ['hot', 'normal', 'yes'],
    ['mild', 'high', 'yes'],
    ['cool', 'normal', 'yes']
]

temp = 'hot'
humidity = 'normal'

if temp == 'hot' and humidity == 'normal':
    result = 'yes'
elif temp == 'hot':
    result = 'no'
else:
    result = 'yes'

print("Predicted Output:", result)

# Sample Output:
# Predicted Output:
# yes

# Main Functions Used:
# if, elif, else

# Viva Explanation:
# A decision tree predicts output using rule-based splits.
