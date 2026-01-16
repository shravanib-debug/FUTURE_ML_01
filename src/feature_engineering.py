import pandas as pd
import numpy as np

def extract_date_features(df, date_col='order_date'):
    """
    Extract temporal features from the date column.
    """
    df = df.copy()
    if date_col not in df.columns:
        raise ValueError(f"Column {date_col} not found in dataframe")
        
    df['year'] = df[date_col].dt.year
    df['month'] = df[date_col].dt.month
    df['day'] = df[date_col].dt.day
    df['day_of_week'] = df[date_col].dt.dayofweek
    df['quarter'] = df[date_col].dt.quarter
    df['is_weekend'] = df['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)
    
    # Simple Seasonality (Month-based)
    # 1: Winter, 2: Spring, 3: Summer, 4: Fall (Approximation)
    df['season'] = (df['month'] % 12 + 3) // 3
    
    return df

def generate_aggregated_features(df, group_cols=['year', 'month'], agg_col='sales'):
    """
    Generate aggregated sales data for forecasting (e.g., Monthly Sales).
    Returns a new dataframe with aggregated index.
    """
    # Group by specified columns and sum the target
    agg_df = df.groupby(group_cols)[agg_col].sum().reset_index()
    
    # Create a proper datetime index for the aggregated data (e.g. Month Start)
    if 'year' in group_cols and 'month' in group_cols:
        agg_df['date'] = pd.to_datetime(agg_df[['year', 'month']].assign(DAY=1))
        agg_df = agg_df.set_index('date').sort_index()
        
    return agg_df

def create_time_series_features(df, target_col='sales'):
    """
    Create lag and rolling features for the time series data.
    Assumes df has a DateTimeIndex.
    """
    df = df.copy()
    
    # Lags
    df['lag_1'] = df[target_col].shift(1)
    df['lag_3'] = df[target_col].shift(3)
    df['lag_12'] = df[target_col].shift(12) # YoY
    
    # Rolling Statistics
    df['rolling_mean_3'] = df[target_col].rolling(window=3).mean()
    df['rolling_mean_6'] = df[target_col].rolling(window=6).mean()
    df['rolling_std_6'] = df[target_col].rolling(window=6).std()
    
    return df

if __name__ == "__main__":
    pass
