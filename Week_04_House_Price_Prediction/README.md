# House Price Prediction System

## Project Overview

This project develops a machine learning system to predict house prices using property-related features from the California Housing dataset.

The project includes data exploration, preprocessing, regression model training, performance evaluation, and a Streamlit application for interactive house price predictions.

## Dataset

- **Dataset:** California Housing Dataset
- **Source:** Scikit-learn
- **Total records:** 20,640
- **Features:** 8
- **Target:** Median house value

The target values are represented in units of $100,000.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Streamlit

## Project Workflow

1. Loaded and explored the California Housing dataset.
2. Checked for missing values and duplicate records.
3. Examined the distribution of house prices and feature correlations.
4. Identified important features influencing house prices.
5. Split the dataset into training and testing sets.
6. Trained Linear Regression and Random Forest regression models.
7. Evaluated both models using MAE, MSE, RMSE, and R² score.
8. Saved the trained Random Forest model using Joblib.
9. Developed a Streamlit interface to accept property details and predict house prices.

## Model Performance

| Model | MAE | MSE | RMSE | R² Score |
|---|---:|---:|---:|---:|
| Linear Regression | 0.5332 | 0.5559 | 0.7456 | 0.5758 |
| Random Forest | 0.3277 | 0.2560 | 0.5060 | 0.8046 |

The Random Forest model performed better, achieving an R² score of **0.8046** (approximately 80.46%).

## Important Features

The five most important features identified by the Random Forest model were:

1. Median Income (MedInc)
2. Average Occupancy (AveOccup)
3. Latitude
4. Longitude
5. House Age (HouseAge)

Median Income was the most influential feature.

## Running the Application

1. Install the required dependencies:

   ```bash
   pip install streamlit pandas numpy scikit-learn joblib matplotlib seaborn
   ```

2. Navigate to the Week 4 project directory.

3. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

4. Enter the property details and click **Predict House Price** to get the estimated price.

## Model File

The trained Random Forest model is saved at:

`outputs/house_price_model.pkl`

The Streamlit application loads this saved model to generate predictions.