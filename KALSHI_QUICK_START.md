# Kalshi Contract Quick Start Guide

## The Question
**Will US gas prices finish November 2025 above $3.00 per gallon?**

## Quick Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Open and run the notebook
# Open PreProcessing.ipynb in Jupyter and run all cells
```

## What the Notebook Does

### Part 1: Data Collection & Processing (Cells 1-12)
- Fetches 15+ years of historical data
- Cleans and aligns time series
- Calculates spreads and volatility
- Creates visualizations

### Part 2: Kalshi-Specific Analysis (Cells 13-17)
- **Cell 13**: $3.00 threshold historical analysis
  - What % of time has price been above $3.00?
  - Current position relative to $3.00
  
- **Cell 14**: November seasonality
  - Historical November prices
  - How often has November been above $3.00?
  - Month-by-month patterns
  
- **Cell 15**: Predictive features
  - Momentum indicators
  - Lagged prices
  - Volatility measures
  
- **Cell 16**: Current market position
  - Where are we now?
  - What needs to happen to reach $3.00?
  - Historical patterns from current month → November
  
- **Cell 17**: Data export
  - Saves processed datasets for modeling

## Key Outputs to Check

After running the notebook, look for these insights:

1. **Current Price** (Cell 16.1)
   - Latest gas price
   - Gap to $3.00 target
   - % change needed

2. **Historical Probability** (Cell 13.1)
   - Overall: What % of days historically above $3.00?
   - November-specific: What % of Novembers above $3.00?

3. **Seasonality Pattern** (Cell 14.1)
   - November vs other months
   - Recent 5-year trend
   - Distribution of November prices

4. **Scenario Analysis** (Cell 16.2)
   - What WTI price would give us $3.00 retail?
   - What if spreads change?
   - Bull/bear scenarios

## Files Generated

```
data/
├── gas_prices_daily_processed.csv     ← Full dataset for modeling
├── november_historical.csv            ← Train models on November patterns
├── current_market_snapshot.csv        ← Current state snapshot
└── kalshi_analysis_summary.txt        ← Key findings in text format
```

## Next Steps for Prediction

To get your probability estimate, you'll want to:

### 1. Simple Baseline (No modeling required)
- Historical probability from Cell 13.1
- November historical probability from Cell 14.1
- Current momentum trend

### 2. Time Series Models (Next notebooks)
- **ARIMA**: Forecast November 2025 price → Convert to probability
- **VAR**: Multi-variable forecast → More robust
- **GARCH**: Add volatility → Confidence intervals

### 3. Monte Carlo (Most robust)
- Simulate 10,000 scenarios
- Count how many end above $3.00
- That's your probability

### 4. Combine All Models
- Average probabilities from different methods
- Weight by historical accuracy
- Get final estimate

## Reading the Results

### If Current Price is $2.85:
- **Gap**: -$0.15 below target
- **% Change Needed**: +5.3%
- **Assessment**: Need moderate increase

### If Current Price is $3.10:
- **Gap**: +$0.10 above target
- **% Change Needed**: -3.2%
- **Assessment**: Need to avoid decrease

## What Makes November Different?

Check Cell 14.1 for:
- November is typically [higher/lower] than average
- Last 5 years: [X] out of 5 Novembers above $3.00
- Seasonal factors: Post-summer driving, pre-winter

## Key Drivers to Monitor

1. **WTI Crude Oil** - Primary input cost
   - Current: Check Cell 16.1
   - Needed for $3.00: Check Cell 16.2

2. **Crack Spread** - Refining margin
   - Current vs historical average
   - Wider spread = higher retail price

3. **Retail Spread** - Distribution/marketing/taxes
   - Usually stable
   - Seasonal variations

4. **Momentum** - Recent trend
   - 30-day, 90-day, 180-day changes
   - Direction matters

## Pro Tips

1. **Run the notebook regularly** to update with latest data
2. **Focus on November-specific patterns** - they're your best guide
3. **Watch WTI futures** - they lead retail prices
4. **Consider confidence intervals** - don't just use point estimates
5. **Multiple models** - ensemble prediction is more robust

## Questions to Answer

After running the notebook, you should be able to answer:

- ✅ What's the current gas price?
- ✅ How far are we from $3.00?
- ✅ What % of time historically above $3.00?
- ✅ What % of Novembers above $3.00?
- ✅ What's the recent trend (up/down)?
- ✅ What WTI price would give us $3.00 retail?
- ✅ What happens if spreads widen/narrow?
- ✅ Is current volatility high or low?

## Common Scenarios

### Scenario 1: Currently at $2.90
- Close to threshold
- Small moves matter
- High uncertainty → probability near 50%

### Scenario 2: Currently at $3.50
- Well above threshold
- Would need significant drop
- High confidence → probability > 80%

### Scenario 3: Currently at $2.50
- Well below threshold
- Would need significant rally
- Low confidence → probability < 20%

## Red Flags to Watch

- **High volatility** = More uncertainty
- **Rapidly falling WTI** = Downward pressure
- **Widening retail spread** = Upward pressure (good for >$3.00)
- **Collapsing crack spread** = Refining margin squeeze

## Remember

This is a **probabilistic prediction**, not a guarantee. The notebook gives you:
1. Historical context
2. Current position
3. Required scenarios
4. Data for modeling

You still need to:
1. Build forecasting models
2. Generate probability estimates
3. Weight different scenarios
4. Make your prediction

Good luck! 🚀

