
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
import shap
import warnings
warnings.filterwarnings("ignore")  
df = pd.read_csv("cleaned_patient_readmission.csv")
categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
categorical_cols.remove("readmitted")  
le = LabelEncoder()
for col in categorical_cols:
    df[col] = le.fit_transform(df[col])
df['readmitted'] = df['readmitted'].map({'NO':0, '<30':1, '>30':1}) 
X = df.drop("readmitted", axis=1)
y = df["readmitted"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
explainer = shap.LinearExplainer(model, X_train, feature_perturbation="interventional")
shap_values = explainer.shap_values(X_test)
feature_importance = pd.DataFrame({
    "Feature": X_test.columns,
    "Importance": abs(shap_values).mean(axis=0)
}).sort_values(by="Importance", ascending=False)
feature_importance.to_csv("shap_feature_importance.csv", index=False)
print("SHAP feature importance saved as shap_feature_importance.csv")
import matplotlib.pyplot as plt
shap.summary_plot(shap_values, X_test, plot_type="bar", show=True)
