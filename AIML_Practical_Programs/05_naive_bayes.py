# Aim:
# To analyze a small dataset using Naive Bayes model.

# Procedure:
# 1. Count class and feature frequencies.
# 2. Calculate probability for each class.
# 3. Predict the class with higher probability.

data = [
    ['sunny', 'hot', 'no'],
    ['sunny', 'mild', 'no'],
    ['rainy', 'cool', 'yes'],
    ['rainy', 'mild', 'yes']
]

test = ['sunny', 'cool']

yes_count = 0
no_count = 0
sunny_yes = 0
sunny_no = 0
cool_yes = 0
cool_no = 0

for row in data:
    if row[2] == 'yes':
        yes_count += 1
        if row[0] == 'sunny':
            sunny_yes += 1
        if row[1] == 'cool':
            cool_yes += 1
    else:
        no_count += 1
        if row[0] == 'sunny':
            sunny_no += 1
        if row[1] == 'cool':
            cool_no += 1

p_yes = (yes_count / len(data)) * ((sunny_yes + 1) / (yes_count + 2)) * ((cool_yes + 1) / (yes_count + 2))
p_no = (no_count / len(data)) * ((sunny_no + 1) / (no_count + 2)) * ((cool_no + 1) / (no_count + 2))

print("Naive Bayes Prediction:")
print("yes" if p_yes > p_no else "no")

# Sample Output:
# Naive Bayes Prediction:
# no

# Main Functions Used:
# for loop, if condition, probability calculation

# Viva Explanation:
# Naive Bayes predicts class using conditional probabilities.
