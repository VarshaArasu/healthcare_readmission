import pandas as pd
df = pd.read_csv("sample_patient_readmission.csv")
df = df.dropna()
categorical_cols = ["race", "gender", "admission_type", "diag_1", "readmitted"]
for col in categorical_cols:
    df[col] = df[col].astype("category")
df.to_csv("cleaned_patient_readmission.csv", index=False)
print("✅ Data cleaned and saved as cleaned_patient_readmission.csv")
