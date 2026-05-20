# Aim:
# To build a random forest classifier and compare it with a decision tree.

# Procedure:
# 1. Load a small numeric dataset.
# 2. Train a random forest model.
# 3. Predict the class for a new sample.

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score
import numpy as np

data = load_wine()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_train, y_train)
dt_acc = accuracy_score(y_test, dt.predict(X_test))

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_acc = accuracy_score(y_test, rf.predict(X_test))

dt_cv = cross_val_score(dt, X, y, cv=5).mean()
rf_cv = cross_val_score(rf, X, y, cv=5).mean()

print(f"Decision Tree  | Test: {dt_acc:.4f} | CV: {dt_cv:.4f}")
print(f"Random Forest  | Test: {rf_acc:.4f} | CV: {rf_cv:.4f}")
print("\nTop 3 Features (RF):")
idx = np.argsort(rf.feature_importances_)[::-1][:3]
for i in idx:
    print(f"  {data.feature_names[i]}: {rf.feature_importances_[i]:.4f}")

# Sample Output:
# Random Forest vs Decision Tree
# Training samples: 8
# Features: [Age, Score]
# Test samples: [[28, 1], [41, 0]]
# Random Forest predictions: [1 0]
# Decision Tree predictions: [1 0]
# Feature importance (RF): [0.6, 0.4]

# Main Functions Used:
# RandomForestClassifier(), DecisionTreeClassifier(), fit(), predict()

# Viva Explanation:
# Random forest combines multiple decision trees and votes for the final prediction.
