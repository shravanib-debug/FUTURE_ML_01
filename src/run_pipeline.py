import pandas as pd
import os
import sys

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_preprocessing import load_data, clean_data
from feature_engineering import extract_date_features, generate_aggregated_features
from forecasting_models import train_prophet_model, make_prophet_forecast, evaluate_model

def main():
    print("Starting pipeline...")
    
    # 1. Load Data
    data_path = os.path.join("data", "superstore_sales.csv")
    if not os.path.exists(data_path):
        # Fallback for running from src folder
        data_path = os.path.join("..", "data", "superstore_sales.csv")
    
    print(f"Loading data from {data_path}...")
    df = load_data(data_path)
    df_clean = clean_data(df)
    
    # 2. Feature Engineering & Aggregation
    print("Aggregating data...")
    df_features = extract_date_features(df_clean)
    monthly_sales = generate_aggregated_features(df_features, group_cols=['year', 'month'], agg_col='sales')
    
    # 3. Prophet Modeling
    print("Training Prophet model...")
    prophet_df = monthly_sales.reset_index()[['date', 'sales']].rename(columns={'date': 'ds', 'sales': 'y'})
    
    train_size = int(len(prophet_df) * 0.8)
    train_df = prophet_df.iloc[:train_size]
    test_df = prophet_df.iloc[train_size:]
    
    model = train_prophet_model(train_df)
    forecast = make_prophet_forecast(model, periods=len(test_df) + 12)
    
    # 4. Evaluation
    print("Evaluating model...")
    y_true = test_df['y'].values
    y_pred = forecast.iloc[train_size:train_size+len(test_df)]['yhat'].values
    evaluate_model(y_true, y_pred, model_name="Prophet")
    
    # 5. Export
    print("Exporting results for Power BI...")
    output_df = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].copy()
    output_df = output_df.rename(columns={'ds': 'Date', 'yhat': 'Forecast', 'yhat_lower': 'Lower_Confidence', 'yhat_upper': 'Upper_Confidence'})
    
    actuals = prophet_df.rename(columns={'ds': 'Date', 'y': 'Actual_Sales'})
    final_df = pd.merge(output_df, actuals, on='Date', how='left')
    
    output_path = os.path.join("data", "power_bi_forecast_data.csv")
    if not os.path.exists("data"):
         # Fallback
         output_path = os.path.join("..", "data", "power_bi_forecast_data.csv")

    final_df.to_csv(output_path, index=False)
    print(f"Success! Data saved to {output_path}")

if __name__ == "__main__":
    main()
