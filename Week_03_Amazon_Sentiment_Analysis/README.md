# Amazon Product Review Sentiment Analysis

## Overview
This project uses Machine Learning and Natural Language Processing (NLP) to classify Amazon product reviews as positive or negative based on their text.

## Dataset
- 5,000 Amazon product reviews
- Text column: `review_text`
- Target column: `label`
- Positive reviews: 3,092 (61.84%)
- Negative reviews: 1,908 (38.16%)
- No missing values

## Workflow
1. Loaded and explored the review dataset.
2. Analyzed sentiment distribution and review lengths.
3. Split the data into training and testing sets (80:20).
4. Converted review text into numerical features using TF-IDF.
5. Trained a Logistic Regression classifier.
6. Evaluated the model using accuracy, precision, recall, F1-score, and a confusion matrix.
7. Tested predictions on custom reviews.
8. Saved and reloaded the trained model for reuse.

## Model
- TF-IDF Vectorizer
- Lowercase text processing
- English stop-word removal
- Maximum features: 5,000
- Unigrams and bigrams
- Logistic Regression

## Evaluation
- Accuracy: **82%**
- Negative sentiment F1-score: 0.76
- Positive sentiment F1-score: 0.86
- Macro F1-score: 0.81

The model performs better at identifying positive reviews than negative reviews. Neutral or ambiguous reviews may be classified as either positive or negative since the model uses binary sentiment labels.

## Project Structure
```text
Week_03_Amazon_Sentiment_Analysis/
├── data/
│   └── amazon_reviews.csv
├── notebooks/
│   └── sentiment_analysis.ipynb
├── outputs/
│   └── sentiment_model.pkl
└── README.md
```

## Technologies Used
- Python
- Pandas
- Matplotlib
- Scikit-learn
- TF-IDF
- Logistic Regression
- Joblib
- Jupyter Notebook

## Outcome
Developed and evaluated a text classification model capable of predicting sentiment from Amazon product reviews and saved the trained pipeline for future use.
