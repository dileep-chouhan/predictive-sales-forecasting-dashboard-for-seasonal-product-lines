import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
num_years = 5
num_products = 3
dates = pd.date_range(start='2019-01-01', periods=num_years*12, freq='MS')
sales_data = {}
for product in range(1, num_products + 1):
    sales = 1000 + 500 * np.sin(2 * np.pi * np.arange(num_years * 12) / 12) + np.random.normal(0, 100, num_years * 12) #Seasonal trend + noise
    sales_data[f'Product {product}'] = sales
df = pd.DataFrame(sales_data, index=dates)
df['Total Sales'] = df.sum(axis=1)
# --- 2. Data Cleaning and Analysis ---
# (In this synthetic example, data cleaning is minimal.  Real-world data would require more extensive cleaning.)
# Time series decomposition to separate trend, seasonality, and residual
decomposition = sm.tsa.seasonal_decompose(df['Total Sales'], model='additive', period=12)
trend = decomposition.trend
seasonal = decomposition.seasonal
residual = decomposition.resid
# Forecasting (simple example using a moving average)
window_size = 12
forecast = df['Total Sales'].rolling(window=window_size).mean().shift(-window_size+1) #Simple moving average forecast
# --- 3. Visualization ---
# Plot the original time series, trend, seasonality, and residual
plt.figure(figsize=(12, 8))
plt.subplot(4,1,1)
plt.plot(df['Total Sales'], label='Original')
plt.legend(loc='best')
plt.subplot(4,1,2)
plt.plot(trend, label='Trend')
plt.legend(loc='best')
plt.subplot(4,1,3)
plt.plot(seasonal, label='Seasonality')
plt.legend(loc='best')
plt.subplot(4,1,4)
plt.plot(residual, label='Residual')
plt.legend(loc='best')
plt.tight_layout()
plt.savefig('time_series_decomposition.png')
print("Plot saved to time_series_decomposition.png")
# Plot the forecast
plt.figure(figsize=(10, 6))
plt.plot(df['Total Sales'], label='Actual Sales')
plt.plot(forecast, label='Forecast')
plt.legend(loc='best')
plt.title('Sales Forecast')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('sales_forecast.png')
print("Plot saved to sales_forecast.png")
#Further analysis and more sophisticated forecasting models (ARIMA, Prophet etc.) could be added here for a more robust solution.