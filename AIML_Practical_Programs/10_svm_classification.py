# Aim:
# To build an SVM model for binary classification using RBF kernel.

# Procedure:
# 1. Create a dataset with two linearly separable classes.
# 2. Normalize features if needed.
# 3. Train SVM with linear kernel.
# 4. Compute support vectors and margin.
# 5. Make predictions on test data.
# 6. Calculate accuracy and decision boundary.
# 7. Display support vectors and predictions.

from sklearn.datasets import load_breast_cancer
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

data = load_breast_cancer()
X, y = data.data, data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

for kernel in ['linear', 'rbf', 'poly']:
    svm = SVC(kernel=kernel, C=1.0, random_state=42)
    svm.fit(X_train, y_train)
    acc = accuracy_score(y_test, svm.predict(X_test))
    print(f"Kernel: {kernel:8s} | Accuracy: {acc*100:.2f}%")

best = SVC(kernel='rbf', C=1.0, random_state=42)
best.fit(X_train, y_train)
print("\nClassification Report (RBF):")
print(classification_report(y_test, best.predict(X_test),
      target_names=data.target_names))

# Sample Output:
# SVM Classification (Linear Kernel)
# Training samples: 8
# Classes: 0 and 1
# Number of support vectors: 3
# Support vector indices: [2 4 5]
# Test predictions: [0 1]
# Margin (1/||w||): 0.289

# Main Functions Used:
# svm.SVC(), fit(), predict(), support_vectors_

# Viva Explanation:
# SVM finds the optimal hyperplane that maximizes margin between classes.
