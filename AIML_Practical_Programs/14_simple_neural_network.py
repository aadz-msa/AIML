# Aim:
# To develop a neural network model for classification.

# Procedure:
# 1. Create a binary classification dataset (XOR-like).
# 2. Initialize MLP with one hidden layer.
# 3. Train using backpropagation and SGD.
# 4. Make predictions on test data.
# 5. Calculate training and test accuracy.
# 6. Display loss history and weights.
# 7. Show predictions and confidence levels.

from sklearn.neural_network import MLPClassifier
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

digits = load_digits()
X, y = digits.data, digits.target

scaler = StandardScaler()
X = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

mlp = MLPClassifier(
    hidden_layer_sizes=(128, 64),
    activation='relu',
    solver='adam',
    max_iter=500,
    learning_rate_init=0.001,
    random_state=42,
    verbose=False
)
mlp.fit(X_train, y_train)
y_pred = mlp.predict(X_test)

print(f"Accuracy : {accuracy_score(y_test, y_pred)*100:.2f}%")
print(f"Layers   : {mlp.n_layers_}")
print(f"Iterations: {mlp.n_iter_}")
print(f"Final Loss: {mlp.loss_:.6f}")
print("\nPer-class accuracy:")
report = classification_report(y_test, y_pred)
print(report[:400])

# Sample Output:
# Neural Network (MLP) Classifier
# Training samples: 6
# Input features: 2, Hidden layer: 3 neurons
# Predicted classes: [1 0]
# Prediction probabilities:
#   Sample 0: [0.187, 0.813]
#   Sample 1: [0.923, 0.077]
# Training loss: 0.234

# Main Functions Used:
# MLPClassifier(), fit(), predict(), predict_proba()

# Viva Explanation:
# Neural networks learn non-linear patterns through multiple layers and backpropagation.
