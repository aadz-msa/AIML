# Aim:
# To build an SVM model for classification.

# Procedure:
# 1. Take a small labeled dataset.
# 2. Find a separating line or boundary.
# 3. Predict the class for new input.

from sklearn import svm

x = [[1, 1], [2, 2], [2, 0], [0, 0]]
y = [1, 1, 0, 0]

model = svm.SVC(kernel='linear')
model.fit(x, y)

test = [[1, 0]]
pred = model.predict(test)

print("SVM Prediction:", pred[0])

# Sample Output:
# SVM Prediction:
# 0

# Main Functions Used:
# svm.SVC(), fit(), predict()

# Viva Explanation:
# SVM separates classes by finding the best margin boundary.
