# Aim:
# To implement a simple EM algorithm for missing data.

# Procedure:
# 1. Start with an initial guess.
# 2. Estimate missing values.
# 3. Update the average repeatedly.

data = [2, 4, None, 8, None]
guess = 5

for i in range(3):
    total = 0
    count = 0
    for x in data:
        if x is None:
            total += guess
        else:
            total += x
        count += 1
    guess = total / count

print("Estimated Missing Value:", round(guess, 2))

# Sample Output:
# Estimated Missing Value:
# 5.87

# Main Functions Used:
# None, for loop, average calculation

# Viva Explanation:
# EM algorithm estimates missing values by repeating expectation and maximization.
