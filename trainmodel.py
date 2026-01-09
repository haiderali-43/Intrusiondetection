import pandas as pd
import joblib
from sklearn.preprocessing import OrdinalEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load datasets
train_df = pd.read_csv("dataset/UNSW_NB15_training-set.csv")
test_df  = pd.read_csv("dataset/UNSW_NB15_testing-set.csv")

# Drop unused columns
drop_cols = ["id", "attack_cat"]
train_df.drop(columns=drop_cols, inplace=True)
test_df.drop(columns=drop_cols, inplace=True)

# Identify categorical columns
cat_cols = train_df.select_dtypes(include=["object"]).columns

# Ordinal Encoder (SAFE for unseen values)
encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)

# Fit ONLY on training data
train_df[cat_cols] = encoder.fit_transform(train_df[cat_cols])

# Transform test data safely
test_df[cat_cols] = encoder.transform(test_df[cat_cols])

# Split features & labels
X_train = train_df.drop("label", axis=1)
y_train = train_df["label"]

X_test = test_df.drop("label", axis=1)
y_test = test_df["label"]

# Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Model
model = RandomForestClassifier(
    n_estimators=150,
    max_depth=20,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Save everything
joblib.dump(model, "model/ids_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")
joblib.dump(encoder, "model/encoder.pkl")
