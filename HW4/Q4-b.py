"""
Assignment 4 – Q4(b)
Logistic Regression (Bernoulli) solved with Newton's Method
Author: <Your-Name Here>
Libraries allowed: numpy, matplotlib
"""

import numpy as np
import matplotlib.pyplot as plt

# -------------------------------------------------------------------------
# 1. Training set (8 rows) -------------------------------------------------
# -------------------------------------------------------------------------
# Format: (color, legs, height, smelly, species)
rows = [
    ("white", 3, "short", "yes", "M"),
    ("green", 2, "tall",  "no",  "M"),
    ("green", 3, "short", "yes", "M"),
    ("white", 3, "short", "yes", "M"),
    ("green", 2, "short", "no",  "H"),
    ("white", 2, "tall",  "no",  "H"),
    ("white", 2, "tall",  "no",  "H"),
    ("white", 2, "short", "yes", "H"),
]

# -------------------------------------------------------------------------
# 2. One-hot / binary encoding + label vector -----------------------------
# -------------------------------------------------------------------------
def encode(row):
    """Map one raw row to a numeric feature vector x and label y∈{0,1}."""
    color, legs, height, smelly, species = row

    # ---- binary feature indicators (order is fixed) ----
    color_green  = 1.0 if color  == "green" else 0.0
    legs_2       = 1.0 if legs   == 2       else 0.0
    height_tall  = 1.0 if height == "tall"  else 0.0
    smelly_no    = 1.0 if smelly == "no"    else 0.0

    x = np.array([color_green, legs_2, height_tall, smelly_no], dtype=float)
    y = 1.0 if species == "H" else 0.0          # target: 1=H, 0=M
    return x, y

# Build design matrix X (n×d) and label vector y (n×1)
X, y = zip(*[encode(r) for r in rows])
X = np.vstack(X)                          # shape (8,4)
y = np.asarray(y).reshape(-1, 1)          # shape (8,1)

# Add bias column of ones  →  Xb shape (8,5)
Xb = np.hstack([np.ones((X.shape[0], 1)), X])

# -------------------------------------------------------------------------
# 3. Helper functions ------------------------------------------------------
# -------------------------------------------------------------------------
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def neg_log_likelihood(w, Xb, y):
    """Negative log-likelihood for Bernoulli LR (to minimise)."""
    z = Xb @ w
    p = sigmoid(z)
    eps = 1e-12                   # numeric guard for log(0)
    ll = y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps)
    return -np.sum(ll)

def newton_logistic(Xb, y, max_iter=10, tol=1e-6):
    """
    Newton's method for logistic regression.

    Returns
    -------
    w : (d×1) array   final weight vector
    losses : list     negative log-likelihood after each update
    """
    n, d = Xb.shape
    w = np.zeros((d, 1))          # initial weights = 0
    losses = []

    for k in range(max_iter):
        # ---- forward pass ----
        z = Xb @ w                # (n×1)
        p = sigmoid(z)            # predicted P(y=1|x)

        # ---- gradient g = Xᵀ(p - y) ----
        g = Xb.T @ (p - y)        # (d×1)

        # ---- Hessian H = Xᵀ R X,  R = diag(p*(1-p)) ----
        R = np.diag( (p * (1 - p)).ravel() )
        H = Xb.T @ R @ Xb         # (d×d)

        # ---- Newton step: solve H δ = g ----
        try:
            delta = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            print("⚠️  Hessian became singular — stopping early.")
            break

        # ---- update weights ----
        w -= delta

        # ---- book-keeping ----
        losses.append(neg_log_likelihood(w, Xb, y))

        # ---- convergence test ----
        if np.linalg.norm(delta) < tol:
            break

    return w, losses

# -------------------------------------------------------------------------
# 4. Train model -----------------------------------------------------------
# -------------------------------------------------------------------------
weights, loss_hist = newton_logistic(Xb, y, max_iter=10)

# -------------------------------------------------------------------------
# 5. Plot convergence ------------------------------------------------------
# -------------------------------------------------------------------------
plt.figure(figsize=(6,4))
plt.plot(range(1, len(loss_hist)+1), loss_hist, marker='o')
plt.title("Convergence of Newton's Method")
plt.xlabel("Iteration")
plt.ylabel("Negative log-likelihood")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------------------------------------------------
# 6. Report learned parameters --------------------------------------------
# -------------------------------------------------------------------------
feature_names = ["bias", "color_green", "legs_2", "height_tall", "smelly_no"]
print("\nLearned weight vector:")
for name, w in zip(feature_names, weights.ravel()):
    print(f"  {name:>12s} : {w: .6f}")

# -------------------------------------------------------------------------
# 7. Predict the query sample ---------------------------------------------
# -------------------------------------------------------------------------
# Query: (green, 2, tall, no)
query_x = np.array([1, 1, 1, 1, 1], dtype=float).reshape(1, -1)  # bias + 4 bin feats
prob_H = sigmoid(query_x @ weights)[0, 0]
predicted = "H" if prob_H >= 0.5 else "M"

print(f"\nPredicted probability H for query sample: {prob_H:.4f}")
print(f"Predicted class: {predicted}")
