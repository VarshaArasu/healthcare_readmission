import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("cleaned_patient_readmission.csv")
sns.countplot(data=df, x="readmitted")
plt.title("Readmission Distribution")
plt.show()
sns.boxplot(data=df, x="readmitted", y="time_in_hospital")
plt.title("Length of Stay vs Readmission")
plt.show()
top_diag = df["diag_1"].value_counts().head(10).index
sns.countplot(data=df[df["diag_1"].isin(top_diag)], x="diag_1", hue="readmitted")
plt.title("Top Diagnoses vs Readmission")
plt.xticks(rotation=45)
plt.show()
