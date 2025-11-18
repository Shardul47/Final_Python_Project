import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load and preprocess the dataset
df = pd.read_csv(r'C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\dataset.csv')
df_clean = df.apply(lambda x: x.replace('unknown', x.mode()[0]))

# One-hot encode categorical variables
X = pd.get_dummies(df_clean.drop('Disease', axis=1))
y = df_clean['Disease']
X = X.loc[:, X.nunique() > 1]

# Split the data and train the model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=17, stratify=y
)

# Train the model
model = RandomForestClassifier(n_estimators=200, random_state=17, class_weight='balanced')
model.fit(X_train, y_train)

# Feature importance and selection Threshold = 0.002
importances = pd.Series(model.feature_importances_, index=X.columns)
X_opt = X.drop(columns=importances[importances < 0.002].index)

# Retrain the model with selected features
X_train_opt, X_test_opt, y_train_opt, y_test_opt = train_test_split(
    X_opt, y, test_size=0.2, random_state=17, stratify=y
)
model.fit(X_train_opt, y_train_opt)

# Save the model and feature list
current_folder = os.path.dirname(os.path.abspath(__file__))
joblib.dump(model, os.path.join(current_folder, 'model.pkl'))
joblib.dump(X_opt.columns.tolist(), os.path.join(current_folder, 'features.pkl'))
print("Model and feature list saved.")
