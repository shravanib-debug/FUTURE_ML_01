import pandas as pd
import numpy as np
from prophet import Prophet
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
import warnings

warnings.filterwarnings('ignore')

def train_prophet_model(df, date_col='ds', target_col='y', seasonality_mode='multiplicative'):
    """
    Train a Prophet model.
    df should have columns 'ds' (date) and 'y' (target).
    """
    model = Prophet(seasonality_mode=seasonality_mode)
    model.fit(df)
    return model

def make_prophet_forecast(model, periods=12, freq='M'):
    """
    Generate forecast with Prophet model.
    """
    future = model.make_future_dataframe(periods=periods, freq=freq)
    forecast = model.predict(future)
    return forecast

def train_sarima_model(series, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12)):
    """
    Train a SARIMA model.
    series: pandas Series with DateTimeIndex.
    """
    model = SARIMAX(series, order=order, seasonal_order=seasonal_order, 
                    enforce_stationarity=False, enforce_invertibility=False)
    results = model.fit(disp=False)
    return results

def evaluate_model(y_true, y_pred, model_name="Model"):
    """
    Calculate and print evaluation metrics.
    """
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    
    # Handle NaNs
    mask = ~np.isnan(y_true) & ~np.isnan(y_pred)
    y_true = y_true[mask]
    y_pred = y_pred[mask]
    
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    mape = mean_absolute_percentage_error(y_true, y_pred)
    
    print(f"--- {model_name} Evaluation ---")
    print(f"RMSE: {rmse:.2f}")
    print(f"MAE: {mae:.2f}")
    print(f"MAPE: {mape:.2%}")
    
    return {"RMSE": rmse, "MAE": mae, "MAPE": mape}
