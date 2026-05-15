# Notes

## Dataset
The tips dataset contains **244 records** with 7 columns: `total_bill`, `tip`, `sex`,
`smoker`, `day`, `time`, and `size`. No missing values were found.

## Model Performance
The linear regression model achieved the following on the held-out test set:

| Metric | Value |
|--------|-------|
| RMSE   | 0.8336 |
| R²     | 0.4441 |

This means the model predicts tip amounts within roughly **$0.83 on average**,
and explains about **44% of the variance** in tip amounts. For a simple linear
model on a small dataset, this is a reasonable baseline.

## Most Influential Variable
Based on the absolute coefficients from the linear regression model, **`size`**
(party size) is the most influential variable for predicting tip amount, followed
closely by **`smoker`** status.

| Feature | Absolute Coefficient |
|---------|----------------------|
| size | 0.2403 |
| smoker | 0.1917 |
| total_bill | 0.0940 |
| time | 0.0612 |
| sex | 0.0327 |
| day | 0.0068 |

Interestingly, while `total_bill` might intuitively seem like the strongest
predictor, the model coefficients show that `size` and `smoker` carry more
weight in this linear model. This may reflect that party size directly
influences tipping behaviour, and that smoker/non-smoker groups have
systematically different tipping patterns.

## Other Observations
- `day` has a near-zero coefficient, suggesting the day of the week has
  very little predictive power for tip amount.
- `sex` also contributes minimally to the prediction.
- A non-linear model (e.g. Random Forest) would likely improve R² further,
  but a linear model is a clean and interpretable starting point.