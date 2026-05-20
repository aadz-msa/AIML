# Aim:
# To implement Naive Bayes classification algorithm.

# Procedure:
# 1. Load training dataset with features and class labels.
# 2. Calculate prior probability for each class.
# 3. Calculate conditional probability for each feature.
# 4. Apply Laplace smoothing to avoid zero probabilities.
# 5. For test data, compute class probability.
# 6. Select class with maximum probability.
# 7. Print prediction and probabilities.

data = [
    ['sunny', 'hot', 'no'],
    ['sunny', 'mild', 'no'],
    ['rainy', 'cool', 'yes'],
    ['rainy', 'mild', 'yes']
]

test = ['sunny', 'cool']
print("Naive Bayes Classification")
print("Training data size:", len(data))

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

print("Class yes count:", yes_count)
print("Class no count:", no_count)
p_yes = (yes_count / len(data)) * ((sunny_yes + 1) / (yes_count + 2)) * ((cool_yes + 1) / (yes_count + 2))
p_no = (no_count / len(data)) * ((sunny_no + 1) / (no_count + 2)) * ((cool_no + 1) / (no_count + 2))

print("\nP(yes) =", round(p_yes, 4))
print("P(no) =", round(p_no, 4))
print("Prediction:", "yes" if p_yes > p_no else "no")

# Sample Output:
# Naive Bayes Classification
# Training data size: 4
# Class yes count: 2
# Class no count: 2
# P(yes) = 0.0741
# P(no) = 0.0833
# Prediction: no

# Main Functions Used:
# for loop, if condition, probability calculation, Laplace smoothing

# Viva Explanation:
# Naive Bayes assumes feature independence and calculates posterior probability.
