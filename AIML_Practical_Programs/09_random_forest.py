# Aim:
# To understand random forest using multiple trees.

# Procedure:
# 1. Take predictions from many small trees.
# 2. Count the votes for each class.
# 3. Select the class with maximum votes.

tree1 = 'yes'
tree2 = 'no'
tree3 = 'yes'
tree4 = 'yes'
tree5 = 'no'

votes = [tree1, tree2, tree3, tree4, tree5]

yes_count = votes.count('yes')
no_count = votes.count('no')

if yes_count > no_count:
    result = 'yes'
else:
    result = 'no'

print("Random Forest Prediction:", result)

# Sample Output:
# Random Forest Prediction:
# yes

# Main Functions Used:
# count(), list, if condition

# Viva Explanation:
# Random forest combines many decision trees and uses voting.
