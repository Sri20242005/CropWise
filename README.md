# Crop Recommendation System Using Machine Learning

## 1. Project Overview

The Crop Recommendation System is a Machine Learning project that predicts a suitable crop based on soil nutrient values and environmental conditions.

The system uses a Random Forest Classification algorithm to analyze seven input parameters and recommend one crop from 22 available crop categories.

## 2. Project Objectives

- Understand and analyze agricultural data.
- Perform data preprocessing and visualization.
- Build and compare different Machine Learning classification algorithms.
- Select the best-performing model.
- Develop a web application for crop prediction using Streamlit.

## 3. Input Parameters

The application accepts seven inputs:

| Parameter | Description |
|---|---|
| Nitrogen (N) | Nitrogen content in soil |
| Phosphorus (P) | Phosphorus content in soil |
| Potassium (K) | Potassium content in soil |
| Temperature | Environmental temperature |
| Humidity | Environmental humidity |
| pH | Soil pH value |
| Rainfall | Rainfall amount |

**Output:** Predicted crop name.

## 4. Dataset Description

- Total records: 2,200
- Total columns: 8
- Input features: 7
- Target variable: 1 (`label`)
- Crop categories: 22
- Records per crop: 100
- Missing values: 0
- Duplicate records: 0

The dataset is a commonly used Crop Recommendation learning dataset. It is suitable for demonstrating supervised multi-class classification, but it is not verified real-world farm data.

## 5. Machine Learning Algorithms

Four classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree
3. K-Nearest Neighbors (KNN)
4. Random Forest

## 6. Model Accuracy Comparison

| Algorithm | Accuracy |
|---|---:|
| Logistic Regression | 97.27% |
| Decision Tree | 97.95% |
| KNN | 97.95% |
| Random Forest | 99.55% |

**Selected Model:** Random Forest Classifier.

It achieved the highest accuracy on the 20% held-out test dataset.

## 7. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Visual Studio Code

## 8. Project Structure

```text
Crop_Recommendation/
│
├── data/
│   └── Crop_recommendation.csv
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_data_quality.py
│   ├── 03_eda.py
│   ├── 04_data_visualization.py
│   ├── 05_data_preprocessing.py
│   ├── 06_logistic_regression.py
│   ├── 07_decision_tree.py
│   ├── 08_knn.py
│   ├── 09_random_forest.py
│   ├── 10_model_evaluation.py
│   └── 11_save_model.py
│
├── models/
│   └── crop_recommendation_model.pkl
│
├── app.py
├── README.md
└── requirements.txt
```

## 9. How to Run the Project

### Step 1: Install required libraries

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

### Step 2: Run the Streamlit application

```bash
python -m streamlit run app.py
```

### Step 3: Use the application

1. Enter the seven soil and weather parameters.
2. Click the Recommend Crop button.
3. View the predicted crop.

## 10. Testing

The application was tested with three sample input combinations.

| Test Case | Predicted Crop |
|---|---|
| 1 | Rice |
| 2 | Pigeonpeas |
| 3 | Coffee |

All three test cases produced predictions successfully.

## 11. Limitations

- The dataset is a curated learning dataset, not verified field measurements.
- Model accuracy on this dataset does not guarantee the same performance in real agricultural conditions.
- Recommendations depend on the quality and range of input values.
- The application does not consider every factor affecting crop selection, such as local market demand, crop rotation, pests, irrigation availability, and regional farming practices.

## 12. Future Enhancements

- Integrate real-time weather information.
- Use region-specific agricultural datasets.
- Add fertilizer recommendation functionality.
- Develop a multilingual interface.
- Improve the model using verified field data.

## 13. Conclusion

The Crop Recommendation System demonstrates how Machine Learning can be used for a multi-class classification problem. Four algorithms were implemented and evaluated, and Random Forest achieved the highest test accuracy of 99.55%.

A Streamlit web application was developed to allow users to enter soil and weather parameters and receive crop predictions.
