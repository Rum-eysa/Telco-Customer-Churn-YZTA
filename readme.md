# Customer Churn Prediction API

This project predicts whether a telecom customer is likely to churn using the Telco Customer Churn dataset.

## Project Steps

- Performed exploratory data analysis
- Cleaned and transformed the dataset
- Created additional features such as:
  - is_new_customer
  - is_month_to_month
  - is_electronic_check
  - is_auto_payment
  - service_count
- Trained multiple machine learning models
- Selected Logistic Regression as the final model
- Built a FastAPI service for predictions

## Final Model Performance

- Accuracy: 0.74
- ROC-AUC: 0.84
- Churn Recall: 0.79

## Most Important Factors

The model found that churn risk increases for customers who:

- Have a month-to-month contract
- Use fiber optic internet
- Are new customers
- Use electronic check

Churn risk decreases for customers who:

- Have a two-year contract
- Use online security
- Use tech support

## API Example Result

![API Result](images/api_result.png)


## Business Insights (report)

The exploratory analysis and model results showed that customer churn is mainly driven by contract type, payment method and customer tenure.

Key findings:

- Customers with a month-to-month contract have the highest churn risk.
- Customers using electronic check are much more likely to churn compared to customers using automatic payment methods.
- Customers in their first 12 months are significantly more likely to leave.
- Fiber optic internet users show higher churn probability than DSL users.
- Customers with two-year contracts have the lowest churn risk.
- Online security and tech support services reduce churn risk.

The final Logistic Regression model confirmed these findings. The most important features increasing churn were:

- Month-to-month contract
- Fiber optic internet
- Being a new customer
- Electronic check payment

The strongest factors decreasing churn were:

- Two-year contract
- Online security
- Tech support

## Recommendations

Based on these results, the company could reduce churn by:

- Encouraging customers to switch from month-to-month to annual contracts
- Offering discounts or campaigns for automatic payment methods
- Targeting new customers in their first 12 months with retention campaigns
- Offering bundled packages that include online security and tech support


## Running with Docker

```bash
docker build -t customer-churn-api .
docker run -p 8000:8000 customer-churn-api
```

## Running the API

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app:app --reload
```

Then open:

http://127.0.0.1:8000/docs


## Optional UI

A simple web interface is included to test the model visually.

Run the API and open:

http://127.0.0.1:8000/ui# Telco-Customer-Churn-YZTA
