# Aim:
# To check probability relationship between two datasets using Bayes rule.

# Procedure:
# 1. Find individual probabilities from the data.
# 2. Find conditional probability.
# 3. Compare the result using Bayes theorem.

data = [
    ['rain', 'traffic'],
    ['rain', 'traffic'],
    ['sun', 'no_traffic'],
    ['rain', 'traffic']
]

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
p_traffic_given_rain = rain_traffic / rain_count

print("P(Rain) =", round(p_rain, 2))
print("P(Traffic) =", round(p_traffic, 2))
print("P(Traffic | Rain) =", round(p_traffic_given_rain, 2))

# Sample Output:
# P(Rain) = 0.75
# P(Traffic) = 0.75
# P(Traffic | Rain) = 1.0

# Main Functions Used:
# counting, division, conditional probability

# Viva Explanation:
# Bayesian networks use probabilities to show relationships between variables.
