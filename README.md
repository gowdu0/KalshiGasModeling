# Kalshi Gas Price Prediction - Will November 2025 Be Above $3.00?

This project implements a comprehensive data preprocessing and analysis pipeline specifically designed to predict whether U.S. national average gasoline prices will finish November 2025 above $3.00 per gallon - a binary outcome for the Kalshi prediction market.

## Project Overview

**Primary Objective**: Estimate the probability that US retail gas prices will be above $3.00/gallon at the end of November 2025.

**Approach**: Multi-method quantitative analysis combining:
1. **Historical Analysis** - $3.00 threshold patterns and November seasonality
2. **ARIMA** - Univariate time series forecasting
3. **VAR** - Multivariate time series forecasting
4. **GARCH** - Volatility modeling for uncertainty quantification
5. **Monte Carlo Simulation** - Probabilistic forecasting with scenario analysis
6. **Machine Learning** (future) - Binary classification using engineered features

## Setup Instructions

### 1. Install Required Packages

```bash
pip install -r requirements.txt
```

### 2. Run the Preprocessing Notebook

Open and run `PreProcessing.ipynb` to:
- Fetch historical data from FRED and Yahoo Finance (2010-present)
- Clean and align time series data
- **Analyze $3.00 threshold**: Historical patterns of prices above/below $3.00
- **November seasonality**: Specific analysis of November price behavior
- Calculate derived metrics (crack spreads, margins, momentum, volatility)
- **Current market position**: Where we are now vs. the $3.00 target
- **Scenario analysis**: What needs to happen to reach $3.00 by November 2025
- Generate comprehensive visualizations
- Export processed datasets ready for modeling

## Data Sources

### Federal Reserve Economic Data (FRED)
- **GASREGW**: U.S. Regular All Formulations Gas Price (Weekly, $/gallon)
- **DCOILWTICO**: WTI Crude Oil Spot Price (Daily, $/barrel)
- **DCOILBRENTEU**: Brent Crude Oil Spot Price (Daily, $/barrel)

### Yahoo Finance
- **RB=F**: RBOB Gasoline Futures
- **CL=F**: WTI Crude Oil Futures

## Output Files

After running the preprocessing notebook, the following files will be generated in the `data/` directory:

- `gas_prices_daily_processed.csv` - Daily frequency dataset with all features
- `gas_prices_weekly_processed.csv` - Weekly frequency dataset with all features
- `november_historical.csv` - **November-specific** historical data for training
- `current_market_snapshot.csv` - Current prices, spreads, and gap to $3.00 target
- `kalshi_analysis_summary.txt` - **Key findings** and probability estimates

## Key Variables

### Target Variable (for Kalshi prediction)
- **`above_3`** - Binary indicator: 1 if price > $3.00, 0 otherwise

### Price Series
- `retail_gas_price` - U.S. National Average Retail Price ($/gallon)
- `wti_crude_price` - WTI Crude Oil Spot Price ($/barrel)
- `brent_crude_price` - Brent Crude Oil Spot Price ($/barrel)
- `rbob_futures_price` - RBOB Gasoline Futures ($/gallon)

### Derived Metrics
- `crack_spread` - RBOB - (WTI/42) - Refining margin proxy
- `retail_spread` - Retail - RBOB - Distribution markup
- `refining_margin` - Retail - (WTI/42) - Total margin

### Predictive Features
- `price_lag_*m` - Lagged prices (1, 2, 3, 6, 12 months)
- `*_momentum_*d` - Price momentum over various windows
- `price_ma_*d` - Moving averages (30, 60, 90 days)
- `volatility_*d` - Rolling volatility measures
- `month`, `quarter`, `is_summer`, `is_winter` - Seasonal indicators

### Returns and Volatility
- `*_returns` - Percentage returns
- `*_log_returns` - Log returns
- `*_volatility_30d` - 30-day rolling volatility

## Next Steps - Modeling for Kalshi Prediction

Once preprocessing is complete, build multiple models to estimate P(November 2025 price > $3.00):

1. **ARIMA Modeling** - Point forecast for November 2025 price
   - Use stationarity tests (ADF) from preprocessing
   - Generate forecast with confidence intervals
   - Calculate P(forecast > $3.00) from confidence intervals

2. **VAR Modeling** - Multi-variable system (WTI → RBOB → Retail)
   - Capture price interdependencies
   - Forecast entire supply chain
   - More robust than single-variable ARIMA

3. **GARCH Modeling** - Volatility forecasting
   - Quantify uncertainty in November forecast
   - Calculate probability using volatility estimates
   - Build confidence intervals

4. **Monte Carlo Simulation** - Full probability distribution
   - Simulate 10,000+ November 2025 outcomes
   - Direct calculation: P(>$3.00) = (# scenarios > $3.00) / total scenarios
   - Incorporate volatility, spreads, and seasonality

5. **Ensemble Approach** - Combine all model probabilities
   - Weight by historical accuracy
   - Generate final probability estimate

## Project Structure

```
KalshiGasModeling/
│
├── PreProcessing.ipynb          # Data collection, preprocessing, and Kalshi analysis
├── requirements.txt             # Python dependencies
├── README.md                    # This file
│
└── data/                        # Generated datasets (after running notebook)
    ├── gas_prices_daily_processed.csv      # Full daily dataset with all features
    ├── gas_prices_weekly_processed.csv     # Weekly aggregated dataset
    ├── november_historical.csv             # November-specific training data
    ├── current_market_snapshot.csv         # Current market position
    └── kalshi_analysis_summary.txt         # Key findings and probabilities
```

## Key Features

- **Binary Target Analysis**: Specifically designed for yes/no prediction markets
- **$3.00 Threshold Focus**: Historical analysis of prices crossing this specific level
- **November Seasonality**: Dedicated analysis of November price patterns
- **Current Market Context**: Real-time gap analysis and scenario modeling
- **Multiple Timeframes**: Both daily and weekly data for different modeling approaches
- **Rich Feature Engineering**: Lagged prices, momentum, volatility, spreads, seasonality
- **Stationarity Tests**: ADF tests included to guide ARIMA/VAR modeling
- **Automatic Missing Value Handling**: Forward-filling and interpolation
- **Comprehensive Visualizations**: Understand patterns, correlations, and trends

## Troubleshooting

If you encounter issues fetching data:
- Check your internet connection (data is fetched from online sources)
- FRED data requires no authentication
- Yahoo Finance may occasionally have rate limits or temporary outages
- If a specific ticker fails, the notebook will continue with available data

## License

This project is for educational and research purposes.

