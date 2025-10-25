# Crude Oil Options Analysis - Implementation Guide

## Overview

We've added comprehensive crude oil options analysis to extract market-implied probabilities for the Kalshi prediction: **Will US gas prices finish November 2025 above $3.00/gallon?**

---

## What Was Added

### Section 17: Crude Oil Options Analysis

**New Cells Added to Notebook:**

#### 17.1 - Fetch WTI Crude Oil Futures Options Data
- Fetches available expiration dates for WTI crude oil futures options (ticker: CL=F)
- Identifies November 2025 expirations
- If November 2025 not available, finds closest expiration date
- **Output**: List of available expirations and target expiration date

#### 17.2 - Analyze November Options Chain
- Retrieves full options chain (calls and puts) for target expiration
- Displays strike price ranges
- Shows at-the-money (ATM) option prices and implied volatility
- **Output**: Options data stored for probability analysis

#### 17.3 - Extract Implied Probability Distribution
- **Method 1**: Delta-based probabilities
  - Uses option delta as proxy for probability of finishing in-the-money
  - Extracts from both calls and puts
- **Method 2**: Price-based distribution (Breeden-Litzenberger approach)
  - Uses option prices to construct probability distribution
  - Calculates implied volatility statistics (mean, median, min, max)
- **Output**: Probability distribution DataFrame

#### 17.4 - Convert WTI to Retail Gas Price Probabilities
- Uses pricing relationship: `Retail = (WTI/42) + Crack Spread + Retail Spread`
- Calculates required WTI price for $3.00 retail gas
- Uses Black-Scholes framework with implied volatility
- Computes **options-implied probability** that retail > $3.00
- **Key Output**: `P(Retail > $3.00)` based on options market

#### 17.5 - Visualize Options-Implied Probabilities
- **4 comprehensive visualizations:**
  1. Implied Volatility Surface (by strike)
  2. Retail Gas Price Distribution
  3. WTI to Retail Price Conversion Chart
  4. Probability Summary Dashboard

---

## How It Works

### The Math Behind It

**Step 1: Get Market Expectations**
- Options prices reflect market's forward-looking view
- Implied volatility (IV) = market's expectation of price uncertainty
- Higher IV = more uncertainty, wider price range

**Step 2: Convert WTI to Retail**
```
Retail Gas Price = (WTI Crude / 42 gallons) + Crack Spread + Retail Spread

Example:
- If WTI = $70/barrel
- Crack Spread = $0.50/gallon (average)
- Retail Spread = $0.80/gallon (average)
- Then: Retail = ($70/42) + $0.50 + $0.80 = $2.97/gallon
```

**Step 3: Calculate Probability**
Using Black-Scholes framework:
```python
# Required WTI for $3.00 retail
WTI_threshold = ($3.00 - crack_spread - retail_spread) * 42

# Probability calculation (lognormal distribution)
d2 = (log(Current_WTI / WTI_threshold) - 0.5*IV^2*T) / (IV*sqrt(T))
P(WTI > threshold) = Normal_CDF(d2)
P(Retail > $3.00) = P(WTI > threshold)
```

Where:
- `IV` = Implied Volatility from options
- `T` = Time to expiration (in years)
- `Normal_CDF` = Cumulative distribution function

---

## Interpreting the Results

### Probability Levels

| Probability | Interpretation | Recommended Action |
|------------|----------------|-------------------|
| > 70% | High confidence ABOVE $3.00 | Strong BUY signal |
| 50-70% | Moderate confidence ABOVE | Lean BUY |
| 30-50% | Moderate confidence BELOW | Lean SELL |
| < 30% | High confidence BELOW $3.00 | Strong SELL signal |

### Key Metrics to Watch

1. **Implied Volatility**
   - Higher IV = More uncertainty
   - Typical range: 20-40% for crude oil
   - Spikes during crises or uncertainty

2. **WTI Required for $3.00**
   - If Current WTI < Required: Need price increase
   - If Current WTI > Required: Can afford some decline
   - Shows "margin of safety"

3. **Time to Expiration**
   - More time = More uncertainty
   - Less time = More certainty in forecast
   - Options closer to November more valuable

---

## Example Output

```
OPTIONS-IMPLIED PROBABILITY SUMMARY
==================================================

Market Expectation (from options):
  P(Retail > $3.00) = 62.3%

  Moderate confidence (50-70%)
  Market leans toward ABOVE $3.00

--------------------------------------------------

Key Inputs:
  Current WTI: $68.50/barrel
  Required WTI: $64.20/barrel
  Implied Vol: 28.5%
  Days to Nov: 378
```

**Interpretation**: 
- Market sees 62.3% chance of prices above $3.00
- WTI only needs to stay above $64.20 (already $68.50)
- 28.5% implied volatility suggests moderate uncertainty
- Have ~1 year until November 2025

---

## Advantages of Options-Based Analysis

### Why Options Are Valuable

✅ **Forward-Looking**
- Unlike historical data, options reflect future expectations
- Market participants "voting with their money"

✅ **Risk-Neutral Probability**
- Options prices contain unbiased market expectations
- Professional traders and institutions involved

✅ **Volatility Information**
- Implied volatility shows expected price range
- Can construct confidence intervals

✅ **Real-Time Updates**
- Options prices update continuously
- Can track probability changes over time

### Complementary to Other Methods

| Method | Time Frame | Strength | Weakness |
|--------|-----------|----------|----------|
| Historical | Backward | Proven patterns | Past≠Future |
| ARIMA/VAR | Backward+ | Statistical rigor | Assumes stationarity |
| Options | Forward | Market consensus | Can be wrong |
| Monte Carlo | Forward | Full distribution | Input-dependent |

**Best Approach**: Combine all methods for ensemble forecast

---

## Limitations & Caveats

### When Options Analysis May Not Work Well

⚠️ **Low Liquidity**
- If November 2025 options don't exist yet
- Wide bid-ask spreads = noise in probabilities
- Solution: Use nearest available expiration

⚠️ **Market Disruptions**
- Major events can skew probabilities
- Geopolitical shocks affect crude oil
- Solution: Monitor news and adjust interpretation

⚠️ **Model Assumptions**
- Assumes lognormal distribution (may not hold)
- Assumes constant volatility (changes over time)
- Solution: Use as one input among many

⚠️ **Spread Stability**
- Assumes crack spread and retail spread stay constant
- These can change with refining capacity, regulations
- Solution: Monitor spread trends, use scenario analysis

---

## How to Use This in Your Analysis

### Integration with Existing Analysis

1. **Baseline Probability**: Historical November > $3.00 frequency

2. **Time Series Forecast**: ARIMA/VAR point estimate + confidence interval

3. **Options-Implied**: Market expectation from futures options (NEW!)

4. **Scenario Analysis**: Bull/bear cases with required WTI levels

5. **Monte Carlo**: Simulate 10,000 scenarios with distribution parameters

### Ensemble Forecast Example

```python
# Weighted average of different methods
weights = {
    'historical': 0.20,    # 20% weight
    'time_series': 0.25,   # 25% weight  
    'options': 0.35,       # 35% weight (highest - forward looking)
    'monte_carlo': 0.20    # 20% weight
}

final_probability = (
    weights['historical'] * hist_prob +
    weights['time_series'] * ts_prob +
    weights['options'] * options_prob +
    weights['monte_carlo'] * mc_prob
)
```

---

## Running the Analysis

### Prerequisites

All required packages already in `requirements.txt`:
- `yfinance` - Fetch options data
- `scipy` - Normal distribution for probability calculation
- `pandas`, `numpy` - Data manipulation

### Execution Steps

1. **Run all cells sequentially** through Section 17
2. **Check for November 2025 expirations** (may not exist far in advance)
3. **Review implied volatility values** (should be 20-40% typically)
4. **Note the calculated probability** in Section 17.4
5. **View visualizations** in Section 17.5

### Troubleshooting

**Problem**: "No November 2025 expirations found"
- **Solution**: Code automatically finds closest expiration
- Check how many days away it is
- Further expirations = less reliable

**Problem**: "No implied volatility data"
- **Solution**: Options may not have IV field
- Try using different expiration
- May need to calculate IV manually from prices

**Problem**: Probability seems too high/low
- **Solution**: Check all inputs (Current WTI, spreads, IV)
- Verify calculation is using correct units
- Consider if market conditions are unusual

---

## Next Steps

### After Options Analysis

1. **Save the probability** for comparison with other methods

2. **Track over time** - Re-run weekly to see how market expectations evolve

3. **Build ensemble model** combining:
   - Historical probability
   - Options-implied probability
   - Time series forecasts
   - Monte Carlo simulations

4. **Make final prediction** with confidence intervals

5. **Monitor key drivers**:
   - WTI crude oil price trends
   - Crack spread changes
   - Implied volatility movements
   - Geopolitical events

---

## Files Generated

**Updated Notebook Sections**:
- Section 17.1-17.5 (5 new cells)

**New Variables Created**:
- `options_data` - Raw options chain
- `prob_df` - Strike-level probabilities
- `option_prices_df` - Option prices and IV
- `retail_prob_df` - WTI to retail conversion
- `options_implied_prob` - **Final probability estimate**

**Visualizations**:
- Implied volatility surface
- Retail price distribution
- WTI to retail conversion chart
- Probability summary dashboard

---

## Summary

The options analysis adds a **powerful forward-looking component** to your Kalshi prediction model. By extracting market-implied probabilities from WTI crude oil futures options, you get real-time insights into what professional traders expect for November 2025.

**Key Takeaway**: Options provide a market consensus probability that complements historical and statistical forecasts, giving you a more robust and well-rounded prediction for the $3.00 threshold.

---

*Last Updated: October 25, 2025*

