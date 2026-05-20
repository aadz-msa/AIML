# Aim:
# To implement an ensemble voting model.

# Procedure:
# 1. Take predictions from different models.
# 2. Count the votes.
# 3. Choose the final output by majority vote.

pred1 = 'cat'
pred2 = 'dog'
pred3 = 'cat'

votes = [pred1, pred2, pred3]

cat_count = votes.count('cat')
dog_count = votes.count('dog')

if cat_count > dog_count:
    final = 'cat'
else:
    final = 'dog'

print("Final Prediction:", final)

# Sample Output:
# Final Prediction:
# cat

# Main Functions Used:
# count(), list, if condition

# Viva Explanation:
# Ensembling improves prediction by combining multiple models.
