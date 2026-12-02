
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


# Load dataset
df = pd.read_csv("telecom_churn(MID DATASET).csv")

print("Dataset Loaded Successfully!")
print(df.head())

print("\nDataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())


# Separate features and target
X = df.drop("Churn", axis=1)
y = df["Churn"]


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)


# Experiment 1: Before preprocessing
model_before = LinearRegression()
model_before.fit(X_train, y_train)

y_pred_before = model_before.predict(X_test)

mae_before = mean_absolute_error(y_test, y_pred_before)
mse_before = mean_squared_error(y_test, y_pred_before)
rmse_before = np.sqrt(mse_before)
r2_before = r2_score(y_test, y_pred_before)

print("\n--- Before Preprocessing ---")
print("MAE:", mae_before)
print("MSE:", mse_before)
print("RMSE:", rmse_before)
print("R2 Score:", r2_before)


# Experiment 2: After preprocessing
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model_after = LinearRegression()
model_after.fit(X_train_scaled, y_train)

y_pred_after = model_after.predict(X_test_scaled)

mae_after = mean_absolute_error(y_test, y_pred_after)
mse_after = mean_squared_error(y_test, y_pred_after)
rmse_after = np.sqrt(mse_after)
r2_after = r2_score(y_test, y_pred_after)

print("\n--- After Preprocessing ---")
print("MAE:", mae_after)
print("MSE:", mse_after)
print("RMSE:", rmse_after)
print("R2 Score:", r2_after)


# Performance comparison
comparison = pd.DataFrame({
    "Metrics": ["MAE", "MSE", "RMSE", "R2 Score"],
    "Before Preprocessing": [
        mae_before, mse_before, rmse_before, r2_before
    ],
    "After Preprocessing": [
        mae_after, mse_after, rmse_after, r2_after
    ]
})

print("\n--- Performance Comparison ---")
print(comparison.to_string(index=False))


# Final conclusion
print("\n--- Conclusion ---")

if np.isclose(r2_before, r2_after, atol=1e-10):
    print("Model performance remained almost unchanged after preprocessing.")
elif r2_after > r2_before:
    print("Model performance improved after preprocessing.")
else:
    print("Model performance decreased after preprocessing.")

print("\nExperiment Completed Successfully!")
