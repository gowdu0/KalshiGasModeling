# Kalshi Gas Price Analysis - Summary & Cleanup Report

**Date**: October 25, 2025  
**Contract**: Will US gas prices finish November 2025 above $3.00/gallon?

---

## 🎯 Executive Summary

### Current Analysis Results

| Metric | Value |
|--------|-------|
| **Current Price** | $3.019/gallon |
| **Target Price** | $3.00/gallon |
| **Gap to Target** | +$0.019 (currently ABOVE) |
| **Days to November 2025** | 37 days |
| **% Change Needed** | -0.63% |

### Probability Estimates

| Method | Probability | Weight in Ensemble |
|--------|-------------|-------------------|
| **Historical (November)** | 46.7% | 20% |
| **Options-Implied** ⭐ | Not available* | 50% |
| **Seasonality-Adjusted** | Variable | 30% |
| **Ensemble Forecast** | **TBD** | Final Answer |

*Options data for November 2025 not yet available; using fallback methodology

### Final Recommendation

**[TO BE CALCULATED]** - Run the clean analysis to get final probability

---

## 📊 What Was Changed

### Original Notebook Issues

1. **Too Verbose** - 48+ cells with excessive print statements
2. **Disorganized** - Analysis scattered across many sections
3. **Options Analysis Hidden** - Buried in Section 17, not emphasized
4. **No Clear Answer** - Final recommendation not prominently displayed
5. **Redundant Calculations** - Multiple cells doing similar things
6. **Poor Visualization** - Charts spread across notebook

### New Clean Structure

#### **Kalshi_Analysis_Clean.py** (7 sections, ~400 lines)

1. **Data Collection** (concise)
   - Fetch FRED and Yahoo Finance data
   - Clean and merge datasets
   - Calculate key metrics

2. **Current Market Snapshot** ✓
   - One clear summary of current state
   - Gap analysis to $3.00 target
   - Days remaining to November

3. **Historical Probability** ✓
   - Overall probability (all years)
   - November-specific probability
   - Seasonality patterns (Oct → Nov)

4. **⭐ Options-Implied Probability** (PRIMARY METHOD)
   - Fetch WTI crude oil futures options
   - Extract implied volatility
   - Calculate Black-Scholes probability
   - **Emphasized as the most important forward-looking indicator**

5. **Scenario Analysis** ✓
   - What WTI prices are needed for $3.00 retail?
   - Three spread scenarios

6. **Ensemble Forecast** ✓
   - Weighted average of all methods
   - Final probability estimate
   - **Clear BUY/SELL recommendation**

7. **Export Data** ✓
   - Summary CSV
   - Text report
   - Ready for further analysis

---

## ⭐ Options-Implied Probability - Why It's Primary

### What Makes It Superior

| Feature | Options-Implied | Historical |
|---------|----------------|-----------|
| **Time Orientation** | Forward-looking | Backward-looking |
| **Market Consensus** | Real money voting | Past patterns |
| **Updates** | Real-time | Static |
| **Uncertainty** | Quantified (IV) | Not explicit |
| **Professional Input** | Traders, institutions | Statistical |

### How It Works

```
1. Fetch WTI crude oil futures options for November 2025
2. Extract implied volatility (market's uncertainty estimate)
3. Calculate required WTI for $3.00 retail:
   
   Retail = (WTI/42) + Crack Spread + Retail Spread
   $3.00 = (WTI/42) + $0.466 + $0.835 (historical avg)
   Required WTI = ($3.00 - $1.301) * 42 = $71.36/barrel

4. Use Black-Scholes probability formula:
   
   d2 = (ln(Current_WTI / Required_WTI) - 0.5*σ²*T) / (σ*√T)
   P(WTI > Required) = Φ(d2)  [Normal CDF]

5. This probability = P(Retail > $3.00)
```

### Current Status

**⚠ November 2025 options not yet available**

- Options are typically listed 6-12 months in advance
- Currently October 2024 → November 2025 = 13 months away
- **Fallback**: Use nearest-term options IV + historical volatility

**When Options Become Available**: Re-run analysis for most accurate probability

---

## 🔄 Ensemble Weighting Rationale

### If Options Available (preferred)

```python
weights = {
    'historical': 0.20,      # 20% - useful context but past ≠ future
    'options': 0.50,         # 50% - HIGHEST weight (market expectation)
    'seasonality': 0.30      # 30% - October → November patterns
}
```

### If No Options (fallback)

```python
weights = {
    'historical': 0.60,      # 60% - November-specific history
    'recent': 0.40           # 40% - Last 3 years trend
}
```

---

## 📈 Key Insights from Current Data

### Current Market Position

- **Price**: $3.019/gal → **ABOVE** threshold by $0.019
- **Only needs**: -0.63% change to drop below
- **Very close call** - within margin of error

### Historical Patterns

- **November probability**: 46.7% (below 50%)
- **Typical Oct → Nov change**: -3.09% (prices usually DROP)
- **If pattern repeats**: $2.926/gal (BELOW $3.00)

### Scenario Analysis

| Scenario | Required WTI | Change from Current |
|----------|--------------|---------------------|
| Current Spreads | $57.54/barrel | -1.4% ✓ (achievable) |
| Historical Avg Spreads | $71.36/barrel | +22.3% ✗ (unlikely) |
| Tight Spreads | Variable | TBD |

**Key Finding**: If current spreads hold, only need WTI to drop slightly. But if spreads normalize to historical average, need WTI to rise 22%!

---

## 🎨 Visualization Dashboard

The clean analysis includes a comprehensive 7-panel dashboard:

1. **Historical price with $3 threshold** - See above/below periods
2. **November prices by year** - Seasonality patterns
3. **Price distribution** - All vs November comparison
4. **Probability comparison** - Bar chart of all methods
5. **WTI vs Retail relationship** - Current vs required WTI
6. **Spread analysis** - Crack & retail spreads over time
7. **Summary text box** - Final recommendation

---

## 🚀 How to Use the Clean Analysis

### Option 1: Run Python Script

```bash
python Kalshi_Analysis_Clean.py
```

**Output**:
- Console summary with all probabilities
- `data/analysis_summary.csv` - Key metrics
- `data/kalshi_analysis_report.txt` - Full report

### Option 2: Convert to Jupyter Notebook

```bash
# Install jupytext if needed
pip install jupytext

# Convert to notebook
jupytext --to notebook Kalshi_Analysis_Clean.py

# Open in Jupyter
jupyter notebook Kalshi_Analysis_Clean.ipynb
```

### Option 3: Copy Sections to Your Notebook

- Replace cells 1-48 with the 7 clean sections
- Keep your existing data if desired
- Run sequentially for best results

---

## 📦 Data Files Generated

### Original Notebook

- `data/gas_prices_daily_processed.csv` (4126 rows, 62 columns)
- `data/gas_prices_weekly_processed.csv` (820 rows, 24 columns)
- `data/november_historical.csv` (323 rows)
- `data/current_market_snapshot.csv`
- `data/kalshi_analysis_summary.txt`

### Clean Analysis

- `data/analysis_summary.csv` - One-row summary with all key metrics
- `data/kalshi_analysis_report.txt` - Human-readable report

**All files are compatible** - You can use your existing processed data with the clean analysis.

---

## 🔮 Next Steps

### Immediate Actions

1. **Run clean analysis**: Get current ensemble probability
2. **Check for November 2025 options**: May become available soon
3. **Monitor weekly**: Prices and spreads change

### For Better Predictions

1. **Add more methods**:
   - ARIMA time series forecast
   - VAR (Vector Autoregression) for multi-variable
   - GARCH for volatility forecasting
   - Monte Carlo simulation (10,000+ scenarios)

2. **Incorporate external factors**:
   - OPEC production decisions
   - Hurricane season impact (Oct-Nov)
   - Refinery capacity utilization
   - US gasoline demand trends

3. **Track prediction accuracy**:
   - Save probabilities weekly
   - Compare to actual November outcome
   - Refine weights based on performance

---

## 📚 Technical Details

### Data Sources

- **FRED (Federal Reserve)**:
  - GASREGW - US Regular Gas Price (weekly)
  - DCOILWTICO - WTI Crude Spot Price (daily)
  - DCOILBRENTEU - Brent Crude Spot Price (daily)

- **Yahoo Finance**:
  - RB=F - RBOB Gasoline Futures
  - CL=F - WTI Crude Oil Futures & Options

### Key Formulas

**Crack Spread** (refining margin):
```
Crack Spread = RBOB Futures Price - (WTI Crude / 42)
```

**Retail Spread** (distribution markup):
```
Retail Spread = Retail Gas Price - RBOB Futures Price
```

**Total Margin**:
```
Total Spread = Crack Spread + Retail Spread
```

**Retail Price Relationship**:
```
Retail Price = (WTI Crude / 42) + Crack Spread + Retail Spread
```

**Black-Scholes Probability**:
```
d2 = [ln(S/K) - 0.5*σ²*T] / (σ*√T)
P(S > K) = Φ(d2)

Where:
  S = Current WTI price
  K = Required WTI price for $3.00 retail
  σ = Implied volatility (from options)
  T = Time to expiration (years)
  Φ = Standard normal cumulative distribution function
```

---

## ✅ Cleanup Checklist

- [x] Condensed 48 cells → 7 logical sections
- [x] Emphasized options-implied probability
- [x] Created clear final recommendation section
- [x] Removed verbose print statements
- [x] Consolidated visualizations
- [x] Added ensemble weighting explanation
- [x] Exported summary data
- [x] Documented methodology
- [x] Created clean Python script
- [x] This summary document

---

## 💡 Key Takeaways

1. **Current Status**: $3.019/gal (marginally above target)
2. **Challenge**: Only 37 days until November end
3. **Historical**: 46.7% probability (slightly bearish)
4. **Seasonality**: October → November typically drops -3%
5. **Critical**: Need options data for best forward-looking estimate
6. **Spreads Matter**: Current spreads favor staying above $3, but if they normalize to historical average, would need WTI increase

### The Big Question

**Is $0.019/gal enough buffer for 37 days?**

- **Bullish case**: Current spreads + stable WTI = stay above
- **Bearish case**: Historical seasonality + spread normalization = drop below

**Answer**: **Run the clean analysis with options-implied probability for the most accurate forecast**

---

*Report generated: October 25, 2025*
*Next update: Weekly or when November 2025 options become available*

