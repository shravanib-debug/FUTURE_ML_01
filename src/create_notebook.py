import json
import os

notebook_content = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# AI-Powered Sales Forecasting Dashboard\n",
    "\n",
    "## 1. Introduction\n",
    "This notebook covers the end-to-end process of building a sales forecasting engine using the Superstore Sales dataset. We will perform Data Cleaning, Exploratory Data Analysis (EDA), Feature Engineering, and Forecasting using Prophet and SARIMA models."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import sys\n",
    "import os\n",
    "\n",
    "# Add src to path\n",
    "sys.path.append(os.path.abspath(os.path.join('..', 'src')))\n",
    "\n",
    "from data_preprocessing import load_data, clean_data\n",
    "from feature_engineering import extract_date_features, generate_aggregated_features, create_time_series_features\n",
    "from forecasting_models import train_prophet_model, make_prophet_forecast, evaluate_model, train_sarima_model\n",
    "\n",
    "# %matplotlib inline\n",
    "try:\n",
    "    get_ipython().run_line_magic('matplotlib', 'inline')\n",
    "except:\n",
    "    pass\n",
    "plt.style.use('ggplot')"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Data Loading and Preprocessing"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "data_path = os.path.join('..', 'data', 'superstore_sales.csv')\n",
    "df = load_data(data_path)\n",
    "df_clean = clean_data(df)\n",
    "print(f\"Data loaded. Shape: {df_clean.shape}\")\n",
    "df_clean.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Exploratory Data Analysis (EDA)\n",
    "Let's look at sales trends over time."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Extract features\n",
    "df_features = extract_date_features(df_clean)\n",
    "\n",
    "# Aggregate to Monthly Sales\n",
    "monthly_sales = generate_aggregated_features(df_features, group_cols=['year', 'month'], agg_col='sales')\n",
    "\n",
    "plt.figure(figsize=(15, 6))\n",
    "plt.plot(monthly_sales.index, monthly_sales['sales'], label='Monthly Sales')\n",
    "plt.title('Monthly Sales Trend')\n",
    "plt.xlabel('Date')\n",
    "plt.ylabel('Sales')\n",
    "plt.legend()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4. Forecasting with Facebook Prophet"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Prepare data for Prophet\n",
    "prophet_df = monthly_sales.reset_index()[['date', 'sales']].rename(columns={'date': 'ds', 'sales': 'y'})\n",
    "\n",
    "# Split Train/Test\n",
    "train_size = int(len(prophet_df) * 0.8)\n",
    "train_df = prophet_df.iloc[:train_size]\n",
    "test_df = prophet_df.iloc[train_size:]\n",
    "\n",
    "# Train\n",
    "model_prophet = train_prophet_model(train_df)\n",
    "\n",
    "# Forecast\n",
    "forecast_prophet = make_prophet_forecast(model_prophet, periods=len(test_df) + 12)\n",
    "\n",
    "# Plot\n",
    "model_prophet.plot(forecast_prophet)\n",
    "plt.title('Prophet Forecast')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Model Evaluation (Prophet)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "y_true = test_df['y'].values\n",
    "y_pred = forecast_prophet.iloc[train_size:train_size+len(test_df)]['yhat'].values\n",
    "\n",
    "metrics_prophet = evaluate_model(y_true, y_pred, model_name=\"Prophet\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 5. Export for Power BI\n",
    "We will export the historical data and the forecast to a CSV file."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Combine history and forecast\n",
    "output_df = forecast_prophet[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].copy()\n",
    "output_df = output_df.rename(columns={'ds': 'Date', 'yhat': 'Forecast', 'yhat_lower': 'Lower_Confidence', 'yhat_upper': 'Upper_Confidence'})\n",
    "\n",
    "# Merge with actuals\n",
    "actuals = prophet_df.rename(columns={'ds': 'Date', 'y': 'Actual_Sales'})\n",
    "final_df = pd.merge(output_df, actuals, on='Date', how='left')\n",
    "\n",
    "output_path = os.path.join('..', 'data', 'power_bi_forecast_data.csv')\n",
    "final_df.to_csv(output_path, index=False)\n",
    "print(f\"Exported forecast data to {output_path}\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}

with open(os.path.join("notebooks", "Sales_Forecasting_Analysis.ipynb"), "w") as f:
    json.dump(notebook_content, f, indent=1)
