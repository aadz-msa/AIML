# Aim:
# To implement an ensemble voting model using three classifiers.

# Procedure:
# 1. Load a small multi-class dataset.
# 2. Train multiple diverse classifiers.
# 3. Create voting classifier with hard voting.
# 4. Fit on training data.
# 5. Make predictions using ensemble.
# 6. Compare ensemble with individual models.
# 7. Calculate and display accuracy.

from sklearn.datasets import load_iris
from sklearn.ensemble import (BaggingClassifier, AdaBoostClassifier,
    GradientBoostingClassifier, VotingClassifier)
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = load_iris().data, load_iris().target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

models = {
  "Bagging":   BaggingClassifier(n_estimators=50, random_state=42),
  "AdaBoost":  AdaBoostClassifier(n_estimators=50, random_state=42),
  "GradBoost": GradientBoostingClassifier(n_estimators=50, random_state=42),
  "Voting":    VotingClassifier(estimators=[
                 ('dt', DecisionTreeClassifier()),
                 ('lr', LogisticRegression(max_iter=200)),
                 ('svm', SVC(probability=True))], voting='soft')
}

print(f"{'Model':<12} | Accuracy")
print("-"*25)
for name, model in models.items():
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"{name:<12} | {acc*100:.2f}%")

# Sample Output:
# Ensemble Voting Classifier
# Training samples: 105
# Test samples: 45
# Ensemble predictions: [1 0 2]
# Accuracy (Ensemble): 0.978

# Main Functions Used:
# VotingClassifier(), fit(), predict(), train_test_split()

# Viva Explanation:
# Ensembling combines predictions from multiple models to improve accuracy.
