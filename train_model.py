import os
import pickle
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

dataset_path = 'USA_Housing.csv'

if not os.path.exists(dataset_path):
    print(f"❌ Error: '{dataset_path}' file nahi mili!")
    exit()

df = pd.read_csv(dataset_path)

# Normalize column names (lowercase & remove spaces)
df.columns = df.columns.str.strip().str.lower()

# Find target column (Price)
price_col = [c for c in df.columns if 'price' in c]
if not price_col:
    print("❌ Error: Dataset me price column nahi mila!")
    exit()

target = price_col[0]

# Select only numeric features and drop price from X
X = df.select_dtypes(include=[np.number]).drop(columns=[target])
y = df[target]

# Force exact top 5 features sequence matching frontend form
X = X.iloc[:, :5]

print("Features used for training:", X.columns.tolist())

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Training
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluation
accuracy = r2_score(y_test, model.predict(X_test))
print(f"✅ Model Retrained! R2 Score: {round(accuracy * 100, 2)}%")

# Save Model
with open('house_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ 'house_model.pkl' saved successfully!")