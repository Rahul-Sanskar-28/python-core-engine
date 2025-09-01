import sys
import importlib

# Utility function to check and safely import modules
# - Supports submodules (e.g., matplotlib.pyplot)
# - Prints helpful pip install instructions if missing
def safe_import(module_name, alias=None, pip_name=None):
    try:
        module = importlib.import_module(module_name)
        if alias:
            globals()[alias] = module  # Assign alias (like np, pd, plt)
        else:
            globals()[module_name] = module
    except ModuleNotFoundError:
        print(f"❌ {module_name} is not installed. Please run: pip install {pip_name or module_name}")
        sys.exit(1)

# ----------------------------
# Safe Imports (core libraries)
# ----------------------------
safe_import("numpy", "np", "numpy")
safe_import("pandas", "pd", "pandas")
safe_import("matplotlib.pyplot", "plt", "matplotlib")
safe_import("seaborn", "sns", "seaborn")
safe_import("sklearn")

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# ----------------------------
# Example Workflow
# ----------------------------

# 1. NumPy - Generate synthetic dataset
np.random.seed(42)  # Ensure reproducibility
X = np.random.rand(100, 1) * 10  # 100 random values between 0-10
y = 3 * X.squeeze() + 7 + np.random.randn(100) * 2  # Linear relation + noise

# 2. Pandas - Store data in a DataFrame and save to CSV
df = pd.DataFrame({"Feature": X.squeeze(), "Target": y})
df.to_csv("sample_data.csv", index=False)
print("✅ Sample dataset created: sample_data.csv")

# 3. Seaborn + Matplotlib - Visualize relationship
sns.scatterplot(x="Feature", y="Target", data=df)
plt.title("Scatterplot of Feature vs Target")
plt.savefig("scatterplot.png")
plt.close()
print("✅ Scatterplot saved as scatterplot.png")

# 4. Scikit-learn - Train/test split & Linear Regression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)  # Train model
y_pred = model.predict(X_test)  # Predict on test data

# Evaluate model
mse = mean_squared_error(y_test, y_pred)
print(f"✅ Model trained: Coefficient={model.coef_[0]:.3f}, Intercept={model.intercept_:.3f}")
print(f"✅ Mean Squared Error: {mse:.3f}")

# 5. Matplotlib - Prediction vs Actual plot
plt.scatter(X_test, y_test, color="blue", label="Actual")
plt.scatter(X_test, y_pred, color="red", label="Predicted")
plt.legend()
plt.title("Actual vs Predicted")
plt.savefig("prediction.png")
plt.close()
print("✅ Prediction plot saved as prediction.png")
