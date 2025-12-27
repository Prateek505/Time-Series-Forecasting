import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

df = pd.read_csv("data/processed/processed_sales.csv")

train_size = int(len(df) * 0.8)
train, test = df[:train_size], df[train_size:]

model = ExponentialSmoothing(
    train["sales"],
    trend="add",
    seasonal=None
).fit()

forecast = model.forecast(len(test))

mae = mean_absolute_error(test["sales"], forecast)
rmse = mean_squared_error(test["sales"], forecast, squared=False)

print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
