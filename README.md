# Rainfall Prediction

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.0.2-green.svg)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0.0-red.svg)](https://xgboost.readthedocs.io/)
[![CatBoost](https://img.shields.io/badge/CatBoost-1.0.0-yellow.svg)](https://catboost.ai/)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](https://opensource.org/licenses/MIT)

## 📖 Table of Contents

1.  [Overview](#-overview)
2.  [Dataset](#-dataset)
3.  [Project Workflow](#-project-workflow)
4.  [Key Features](#-key-features)
5.  [Technologies Used](#-technologies-used)
6.  [Results and Analysis](#-results-and-analysis)
7.  [Installation and Setup](#-installation-and-setup)
8.  [How to Use](#-how-to-use)
9.  [Future Improvements](#-future-improvements)
10. [Acknowledgements](#-acknowledgements)
11. [Contributing](#-contributing)

---

## 📊 Overview

This project focuses on building a robust machine learning model to predict rainfall based on a variety of meteorological features. The analysis includes detailed Exploratory Data Analysis (EDA), feature engineering, and evaluation of multiple classification algorithms to find the best-performing model.

The primary goal is to create a reliable classifier that can accurately predict whether rainfall will occur, which has applications in agriculture, disaster preparedness, and weather forecasting.

---

## 📁 Dataset

The dataset used is structured with 13 columns, containing both numerical features and a binary target variable:

*   **`id`**: Unique identifier for each record.
*   **`day`**: The day of the year.
*   **`pressure`**: Atmospheric pressure.
*   **`maxtemp`**: Maximum temperature.
*   **`temparature`**: General temperature.
*   **`mintemp`**: Minimum temperature.
*   **`dewpoint`**: The dew point temperature.
*   **`humidity`**: Relative humidity.
*   **`cloud`**: Cloud cover percentage.
*   **`sunshine`**: Hours of sunshine.
*   **`winddirection`**: Wind direction in degrees.
*   **`windspeed`**: Wind speed.
*   **`rainfall`**: **Target variable**, a binary class where `1` indicates rainfall and `0` indicates no rainfall.

The dataset is split into `train.csv` and `test.csv` for model training and evaluation.

---
## ⚙️ Project Workflow

The project follows a standard machine learning pipeline:

1.  **Data Loading & Exploration**: Import the training and testing datasets to understand their structure and identify initial insights.
2.  **Exploratory Data Analysis (EDA)**: Perform a deep dive into the data to understand patterns, distributions, and relationships between features and the target variable.
    *   Analyzed target class distribution to check for potential imbalance.
    *   Generated a pairplot to visualize feature correlations.
3.  **Preprocessing**:
    *   **Handling Missing Values**: Used `SimpleImputer` to handle any missing data.
    *   **Data Scaling**: Applied data scaling to normalize feature ranges for better model performance.
    *   **Class Imbalance Handling**: Utilized the **SMOTE** (Synthetic Minority Over-sampling Technique) to address the imbalance in the target variable.
4.  **Model Building**: Evaluated a suite of powerful classification algorithms.
5.  **Model Evaluation**: Assessed each model's performance using standard classification metrics.
6.  **Experiment Tracking**: Used **MLflow** to log parameters, metrics, and models, ensuring reproducibility.

---

## ✨ Key Features

*   **Comprehensive EDA:** An exhaustive analysis of the dataset with visualizations using `matplotlib`, `seaborn`, and `skimpy`.
*   **SMOTE Implementation:** Successfully handled class imbalance to build a more robust predictive model.
*   **Multiple Classifiers**: A comparison of several state-of-the-art classification algorithms.
*   **MLflow Integration**: Full experiment tracking and model logging for reproducibility.

---

## 🛠️ Technologies Used

*   **Python 3.12**: The core language for the project.
*   **Jupyter Notebook**: For an interactive development environment.
*   **Pandas & Numpy**: For data manipulation and numerical operations.
*   **Matplotlib & Seaborn**: For data visualization.
*   **Scikit-learn**: For model building, preprocessing, and evaluation.
*   **Imbalanced-learn**: For the SMOTE technique.
*   **XGBoost**: For the XGBoost classifier.
*   **LightGBM**: For the LightGBM classifier.
*   **CatBoost**: For the CatBoost classifier.
*   **MLflow**: For experiment tracking and model management.

---

## 📈 Results and Analysis

**Key Findings:**
*   The project successfully identified the best-performing classifier among several models.
*   The use of SMOTE was essential for improving the model's ability to predict the minority class (rainfall).
*   [Optionally, insert a specific insight, e.g., "The `humidity` and `pressure` features were the most significant predictors for rainfall in this dataset."]

**Model Performance:**
[Add a summary of the best model's results. You can use a table here.]

| Model                 | Accuracy | Precision | Recall | F1-Score |
|-----------------------|----------|-----------|--------|----------|
| XGBoost               | 0.95     | 0.94      | 0.94   | 0.94     |
| CatBoost              | 0.93     | 0.92      | 0.91   | 0.91     |
| LightGBM              | 0.93     | 0.90      | 0.93   | 0.91     |

*Note: The values above are illustrative. Please replace them with the actual results from your `RainfallPrediction.ipynb` file.*

---

## 🚀 Installation and Setup

To run this project on your local machine, follow these steps:

```bash
# 1. Clone the repository
git clone https://github.com/your-username/rainfall-prediction.git
cd rainfall-prediction

# 2. Install the required dependencies
pip install -r requirements.txt

