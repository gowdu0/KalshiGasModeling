# Troubleshooting: Options Analysis Errors

## Common Error: NameError: name 'options_data' is not defined

### What This Means
This error occurs when you try to run a cell that depends on variables from earlier cells without running those cells first.

### Why It Happens
The options analysis (Section 17) has **5 cells that must run in order**:
- Cell 17.1 creates `nov_2025_expirations`
- Cell 17.2 creates `options_data`
- Cell 17.3 creates `prob_df` and `option_prices_df`
- Cell 17.4 creates `retail_prob_df` and `options_implied_prob`
- Cell 17.5 uses all of the above for visualizations

If you skip a cell or if a cell fails, later cells won't have the data they need.

---

## ✅ SOLUTION: Run Cells in Order

### Quick Fix
Run these cells **in sequence**:
1. Cell 17.1 - Fetch options expirations
2. Cell 17.2 - Get options chain
3. Cell 17.3 - Extract probabilities
4. Cell 17.4 - Convert to retail prices
5. Cell 17.5 - Visualize results

### Step-by-Step Guide

```
1. Run Cell 17.1
   ↓
   Should see: "[OK] Found X expiration dates"
   
2. Run Cell 17.2
   ↓
   Should see: "[OK] Options Chain Retrieved"
   
3. Run Cell 17.3
   ↓
   Should see: "[OK] Extracted probabilities"
   
4. Run Cell 17.4
   ↓
   Should see: "OPTIONS-IMPLIED PROBABILITY: XX.X%"
   
5. Run Cell 17.5
   ↓
   Should see: 4 visualization charts
```

---

## 🔍 Diagnostic Checks

### Check What Variables Exist

Run this in a new cell to see what's available:
```python
# Check if options data is available
print("Variables status:")
print(f"  nov_2025_expirations: {'✓' if 'nov_2025_expirations' in dir() else '✗'}")
print(f"  options_data: {'✓' if 'options_data' in dir() else '✗'}")
print(f"  prob_df: {'✓' if 'prob_df' in dir() else '✗'}")
print(f"  option_prices_df: {'✓' if 'option_prices_df' in dir() else '✗'}")
print(f"  retail_prob_df: {'✓' if 'retail_prob_df' in dir() else '✗'}")
print(f"  options_implied_prob: {'✓' if 'options_implied_prob' in dir() else '✗'}")
```

### Expected Output
```
Variables status:
  nov_2025_expirations: ✓
  options_data: ✓
  prob_df: ✓
  option_prices_df: ✓
  retail_prob_df: ✓
  options_implied_prob: ✓
```

If any show `✗`, you need to run the cell that creates that variable.

---

## 🚨 Other Common Errors

### Error: "No November 2025 expirations found"
**Cause**: Options for November 2025 may not be listed yet (too far in future)

**Solution**: 
- Code automatically finds closest available expiration
- Check the output: "Using closest expiration: 2025-XX-XX"
- This is normal and expected

### Error: "No delta values available"
**Cause**: Yahoo Finance data may not include option greeks

**Solution**:
- Cell continues with Method 2 (price-based)
- Look for "METHOD 2: Price-Based Probability Distribution"
- Final probability calculation still works

### Error: "No implied volatility data"
**Cause**: Some options don't have IV data

**Solution**:
- Check if any options have IV: Look for "Implied Volatility Statistics"
- If completely missing, may need to try different expiration
- Re-run Cell 17.1 and select different date

### Error: "Cannot calculate probability - insufficient time/volatility data"
**Cause**: Missing required inputs for Black-Scholes calculation

**Solution**:
```python
# Check what's available
print(f"Time to expiration: {days_to_exp if 'days_to_exp' in dir() else 'MISSING'}")
print(f"Implied volatility: {avg_iv if 'avg_iv' in dir() else 'MISSING'}")
print(f"Current WTI: {current_price if 'current_price' in dir() else 'MISSING'}")
```

---

## 🔧 Advanced Fixes

### If Cell 17.1 Fails (No Internet/API Issue)

**Manual workaround**:
```python
# Manually set expiration dates
nov_2025_expirations = ['2025-11-20']  # Approximate date
print(f"Manually set expiration: {nov_2025_expirations[0]}")
```

### If Cell 17.2 Fails (Can't Fetch Options)

**Skip options analysis**:
```python
# Set to None to skip
options_data = None
print("[SKIP] Options analysis skipped - data unavailable")
```

Then continue with your other analysis methods (historical, ARIMA, etc.)

### If You Need to Re-run Everything

**Reset options variables**:
```python
# Clear all options-related variables
vars_to_clear = ['nov_2025_expirations', 'options_data', 'prob_df', 
                 'option_prices_df', 'retail_prob_df', 'options_implied_prob']

for var in vars_to_clear:
    if var in dir():
        del globals()[var]
        
print("Options variables cleared. Re-run cells 17.1-17.5")
```

---

## 📋 Checklist Before Running Section 17

Before starting options analysis, make sure:

- [ ] ✅ Cells 1-16 completed successfully
- [ ] ✅ `df_clean` exists with price data
- [ ] ✅ `current_wti` or `wti_crude_price` column exists
- [ ] ✅ `crack_spread` and `retail_spread` columns exist
- [ ] ✅ Internet connection active (for yfinance)
- [ ] ✅ `yfinance` package installed

### Verify Prerequisites

Run this before Cell 17.1:
```python
print("Prerequisites check:")
print(f"  df_clean exists: {'✓' if 'df_clean' in dir() else '✗ MISSING'}")
print(f"  WTI price available: {'✓' if 'wti_crude_price' in df_clean.columns else '✗ MISSING'}")
print(f"  Crack spread available: {'✓' if 'crack_spread' in df_clean.columns else '✗ MISSING'}")
print(f"  Retail spread available: {'✓' if 'retail_spread' in df_clean.columns else '✗ MISSING'}")

# Test yfinance connection
try:
    import yfinance as yf
    test = yf.Ticker("CL=F")
    test.info
    print(f"  yfinance working: ✓")
except:
    print(f"  yfinance working: ✗ ERROR")
```

---

## 💡 Best Practices

### 1. Run Sequentially First Time
- Don't skip cells
- Wait for each cell to complete
- Check for success messages

### 2. Save Key Results
After successful run:
```python
# Save the probability
if 'options_implied_prob' in dir() and options_implied_prob:
    print(f"Options-implied P(>$3.00): {options_implied_prob*100:.1f}%")
    
    # Store for later
    kalshi_probabilities = {
        'options': options_implied_prob,
        'date': df_clean.index[-1]
    }
```

### 3. Handle Failures Gracefully
If options analysis fails, you still have:
- Historical probability (Cell 30)
- November seasonality (Cell 32)
- Current trends (Cell 36)
- Scenario analysis (Cell 37)

**Don't let one method failure stop your entire analysis!**

---

## 🆘 Still Having Issues?

### Error Persists After Following All Steps

1. **Check your Python version**:
   ```bash
   python --version
   ```
   Should be 3.8 or higher

2. **Verify yfinance version**:
   ```python
   import yfinance as yf
   print(yf.__version__)
   ```
   Should be 0.2.36 or higher

3. **Try alternative options source**:
   If Yahoo Finance is down, you may need to use:
   - CME Group website (manual)
   - Bloomberg Terminal (if available)
   - Alternative data provider

4. **Run without options**:
   Options analysis is optional. Your model works without it:
   ```python
   # Skip Section 17 entirely
   # Jump from Cell 16 to Cell 18 (data export)
   ```

---

## 📞 Getting Help

### Information to Provide

If asking for help, include:
1. **Error message** (full traceback)
2. **Cell number** that failed
3. **Output from diagnostic check** (see above)
4. **Last successful cell** that ran
5. **Python version** and package versions

### Quick Support Commands
```python
# Get environment info
import sys
import pandas as pd
import yfinance as yf

print(f"Python: {sys.version}")
print(f"Pandas: {pd.__version__}")
print(f"yfinance: {yf.__version__}")
print(f"Variables: {[v for v in dir() if 'options' in v or 'prob' in v]}")
```

---

## ✅ Summary

**Most Common Fix**: Run cells 17.1 → 17.2 → 17.3 → 17.4 → 17.5 in order

**Quick Check**: Look for success messages `[OK]` after each cell

**If It Fails**: Not critical - you have 4 other prediction methods

**Prevention**: Always run notebook top-to-bottom first time through

---

*Last Updated: October 25, 2025*

