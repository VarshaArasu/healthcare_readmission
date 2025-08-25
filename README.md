# Healthcare Analytics – Patient Readmission

## Overview
This project analyzes hospital patient data to identify factors that contribute to patient readmissions. The goal is to provide actionable insights for hospital administrators to reduce readmissions and improve patient care.

---

## Dataset
- **Source:** Diabetes Readmission Dataset (~50k records)  
- **Features:** Patient demographics, hospital stay details, medications, and diagnoses  
- **Target Variable:** `readmitted` (<30 days, >30 days, or NO)  

---

## Tools & Technologies
- **Python:** pandas, scikit-learn, SHAP for data preprocessing, modeling, and feature importance analysis  
- **Power BI:** Dashboard creation for interactive visualization and KPIs  

---

## Project Workflow
1. **Data Cleaning & Preprocessing**
   - Handle missing values, encode categorical variables, and convert target to binary.  
   - Export cleaned dataset as `cleaned_patient_readmission.csv`.  

2. **Exploratory Data Analysis (EDA)**
   - Visualize readmission distribution, length of stay, and diagnoses vs readmission.  
   - Identify patterns and potential risk factors.  

3. **Machine Learning & Feature Importance**
   - Train a **Logistic Regression model** to predict patient readmission risk.  
   - Apply **SHAP** (SHapley Additive exPlanations) to rank the top risk factors.  
   - Export feature importance as `shap_feature_importance.csv` for Power BI.  

4. **Power BI Dashboard**
   - Visualizations include:  
     - Readmission distribution (Bar Chart)  
     - Length of stay analysis (Box Plot / Bar Chart)  
     - Diagnoses vs Readmission (Stacked Column Chart)  
     - Top Risk Factors (Horizontal Clustered Bar Chart)  
     - KPIs: Avg. Length of Stay, Readmission %, Top Risk Factors  
   - Saved dashboard as `powerbi_dashboard.pbix`  

---

## Key Insights
- Patients with **higher number of medications** and **longer hospital stays** have a higher likelihood of readmission.  
- Certain **diagnoses**, such as diabetes complications, are correlated with increased readmission risk.  
- SHAP analysis helps identify **top risk factors**, supporting targeted interventions.  

---

## Repository Contents
| File | Description |
|------|-------------|
| `ml_model_shap.py` | Python script for data cleaning, model training, and SHAP analysis |
| `cleaned_patient_readmission.csv` | Preprocessed dataset ready for analysis |
| `shap_feature_importance.csv` | SHAP-based feature importance for Power BI visualization |
| `powerbi_dashboard.pbix` | Interactive dashboard for hospital administrators |

---

## Outcome
- Enables evidence-based decision making for patient retention and hospital management.  
- Highlights actionable risk factors for reducing readmissions.  

---

## Optional
- Run `ml_model_shap.py` to generate cleaned dataset and SHAP CSV.  
- Open `powerbi_dashboard.pbix` in Power BI Desktop to explore visualizations interactively.
