# 💻 Laptop Price Prediction

A machine learning web app that estimates a laptop's price (PKR) from its specifications, built with **scikit-learn** and **Flask**.

## Features

- Predicts price from 9 specifications
- Searchable dropdowns with readable names
- Animated, responsive interface
- Full workflow in one notebook: cleaning, encoding, training and evaluation

## Dataset

[eBay Laptops and Netbooks Sales (Kaggle)](https://www.kaggle.com/datasets/elvinrustam/ebay-laptops-and-netbooks-sales)

Prices are converted from USD to PKR at a fixed rate of 285.

**Inputs:** Brand, Condition, GPU, Processor, Processor Speed, Storage Type, Hard Drive Capacity, SSD Capacity, RAM Size

## Workflow

1. Exploratory data analysis
2. Data cleaning, mainly standardising processor names
3. Filling missing values (median and mode)
4. Label encoding of text columns
5. 80/20 train-test split
6. Training SVR, Linear Regression, Decision Tree and Random Forest models
7. Evaluation with R² and Mean Absolute Error

The **Random Forest Regressor** is used in the app.

## Project structure

```
├── app.py                            # Flask application
├── templates/
│   └── index.html                    # User interface
├── model-RFR.pkl                     # Trained model
├── laptop-price-data-processed.csv   # Processed data used by the app
└── *.ipynb                           # Training notebook
```

## Run locally

```bash
pip install flask pandas joblib scikit-learn
python app.py
```

Open http://127.0.0.1:5000

Use the same scikit-learn version that trained the model. The search box needs an internet connection.

## Limitations

- Predictions are rough estimates, not market prices.
- Several columns have many missing values, which limits accuracy.
- Prices reflect the dataset's eBay listings, not the local Pakistani market.
