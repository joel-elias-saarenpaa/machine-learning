import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from sklearn.preprocessing import OneHotEncoder
import matplotlib.pyplot as plt

# --------------------------
# 1. Load dataset
# --------------------------
df = pd.read_csv("data.csv")

# --------------------------
# 2. Preprocess target variable (Transmission Type → auto vs manual)
# --------------------------
# Drop rows we don’t want
df = df[~df["Transmission Type"].isin(["DIRECT_DRIVE", "UNKNOWN"])]

# Map transmission types
df["is_automatic"] = df["Transmission Type"].map({
    "AUTOMATIC": 1,
    "MANUAL": 0,
    "AUTOMATED_MANUAL": 1  # <-- try changing to 0 and compare results
})

# --------------------------
# 3. Select features
# --------------------------
# Drop columns that won’t be used (adjust as needed)
X = df.drop(columns=["Transmission Type", "is_automatic", "Model"])
y = df["is_automatic"]

# Handle categorical features
categorical_cols = X.select_dtypes(include=["object"]).columns
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False, min_frequency=10)
X_encoded = encoder.fit_transform(X[categorical_cols])

# Replace categorical with encoded
X_num = X.drop(columns=categorical_cols).reset_index(drop=True)
import numpy as np
X_final = np.hstack([X_num, X_encoded])

# --------------------------
# 4. Train/test split
# --------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_final, y, test_size=0.2, random_state=42
)

# --------------------------
# 5. Train models
# --------------------------
# Decision Tree
dt = DecisionTreeClassifier(random_state=42, max_depth=5)
dt.fit(X_train, y_train)
y_pred_dt = dt.predict(X_test)

# Random Forest
rf = RandomForestClassifier(random_state=42, n_estimators=100)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

# --------------------------
# 6. Evaluate
# --------------------------
print("=== Decision Tree ===")
print(classification_report(y_test, y_pred_dt))
print("Accuracy:", accuracy_score(y_test, y_pred_dt))

print("\n=== Random Forest ===")
print(classification_report(y_test, y_pred_rf))
print("Accuracy:", accuracy_score(y_test, y_pred_rf))

# --------------------------
# 7. Visualization (Decision Tree)
# --------------------------
plt.figure(figsize=(20, 10))
plot_tree(dt, filled=True, max_depth=3, fontsize=10)
plt.show()

# Feature importances
importances = rf.feature_importances_
print("\nTop 10 features (Random Forest):")
indices = importances.argsort()[-10:][::-1]
for i in indices:
    print(i, importances[i])
