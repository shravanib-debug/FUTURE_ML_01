# AI-Powered Sales Forecasting Dashboard

## Project Overview
This project delivers a production-ready sales forecasting solution for a retail business. It leverages historical sales data to predict future trends using machine learning models (Prophet, SARIMA) and visualizes the results in an interactive Power BI dashboard.

## Directory Structure
- `data/`: Contains the raw dataset (`superstore_sales.csv`) and generated forecast data (`power_bi_forecast_data.csv`).
- `notebooks/`: Jupyter Notebooks for EDA and Modeling (`Sales_Forecasting_Analysis.ipynb`).
- `src/`: Modular Python scripts for data processing, feature engineering, and modeling.
- `reports/`: Executive summary and presentation assets.
- `dashboard/`: (Placeholder) Folder for Power BI .pbix file.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn prophet statsmodels
   ```

2. **Run the Analysis**:
   Open `notebooks/Sales_Forecasting_Analysis.ipynb` in Jupyter Notebook.
   Run all cells to:
   - Clean the data.
   - Train the forecasting models.
   - Generate the Forecast Analysis.
   - Export `data/power_bi_forecast_data.csv`.

3. **Power BI Dashboard Setup**:
   - Open Power BI Desktop.
   - Import `data/power_bi_forecast_data.csv`.
   - Create the visualizations as described in `reports/Presentation_Outline.md`.

## Methodology
- **Data Cleaning**: Standardized column names, handled missing values, and removed duplicates.
- **Feature Engineering**: Extracted temporal features (month, year, season) and created lag/rolling features.
- **Modeling**:
  - **Prophet**: Used for its robustness to missing data and ability to handle seasonality effortlessly.
  - **SARIMA**: Used as a baseline for classical time series forecasting.
- **Evaluation**: Models were evaluated using RMSE, MAE, and MAPE.

## Future Improvements
- Incorporate external factors (economic indicators, marketing spend).
- deploy model as an API using Flask/FastAPI.
