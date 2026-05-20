# Aim:
# To calculate probability relationships using Bayes' theorem.

# Procedure:
# 1. Create a dataset with two related events.
# 2. Count occurrences of each event.
# 3. Calculate prior probabilities P(A), P(B).
# 4. Calculate joint probability P(A and B).
# 5. Calculate conditional probability P(B|A).
# 6. Apply Bayes theorem P(A|B) = P(B|A) * P(A) / P(B).
# 7. Display all calculated probabilities.

data = [
    ['rain', 'traffic'],
    ['rain', 'traffic'],
    ['sun', 'no_traffic'],
    ['rain', 'traffic']
]

print("Bayesian Network Probability Calculation")
print("Dataset size:", len(data))
total = len(data)
rain_count = 0
traffic_count = 0
rain_traffic = 0

for row in data:
    if row[0] == 'rain':
        rain_count += 1
    if row[1] == 'traffic':
        traffic_count += 1
    if row[0] == 'rain' and row[1] == 'traffic':
        rain_traffic += 1

p_rain = rain_count / total
p_traffic = traffic_count / total
p_rain_and_traffic = rain_traffic / total
p_traffic_given_rain = rain_traffic / rain_count
p_rain_given_traffic = (p_traffic_given_rain * p_rain) / p_traffic

print("\nProbabilities:")
print("P(Rain) =", round(p_rain, 3))
print("P(Traffic) =", round(p_traffic, 3))
print("P(Rain AND Traffic) =", round(p_rain_and_traffic, 3))
print("P(Traffic | Rain) =", round(p_traffic_given_rain, 3))
print("P(Rain | Traffic) =", round(p_rain_given_traffic, 3))

# Sample Output:
# Bayesian Network Probability Calculation
# Dataset size: 4
# P(Rain) = 0.75
# P(Traffic) = 0.75
# P(Rain AND Traffic) = 0.75
# P(Traffic | Rain) = 1.0
# P(Rain | Traffic) = 1.0

# Main Functions Used:
# counting, division, conditional probability, Bayes theorem

# Viva Explanation:
# Bayes theorem shows how to update belief given new evidence.
