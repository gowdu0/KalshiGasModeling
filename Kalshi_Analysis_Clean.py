# ============================================================================
# KALSHI CONTRACT ANALYSIS: US Gas Prices > $3.00 in November 2025
# ============================================================================
# 
# Contract Question: Will U.S. national average gasoline prices finish 
# November 2025 above $3.00 per gallon?
#
# Analysis Framework:
# 1. Current Market Position
# 2. Historical Probability  
# 3. Options-Implied Probability ⭐ (PRIMARY METHOD)
# 4. Scenario Analysis
# 5. Ensemble Forecast & Recommendation
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
import pandas_datareader.data as web
import yfinance as yf
from scipy.stats import norm
import math
import os

warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-darkgrid')

print("="*80)
print("KALSHI GAS PRICE CONTRACT ANALYZER")
print("="*80)
print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# ============================================================================
# SECTION 1: DATA COLLECTION
# ============================================================================

TARGET_PRICE = 3.00
TARGET_DATE = datetime(2025, 11, 30)
start_date = '2010-01-01'
end_date = datetime.now().strftime('%Y-%m-%d')

print("📊 Collecting market data...")

# Fetch from FRED
retail_gas = web.DataReader('GASREGW', 'fred', start_date, end_date)
wti_crude = web.DataReader('DCOILWTICO', 'fred', start_date, end_date)
brent_crude = web.DataReader('DCOILBRENTEU', 'fred', start_date, end_date)

retail_gas.columns = ['retail_gas_price']
wti_crude.columns = ['wti_crude_price']
brent_crude.columns = ['brent_crude_price']

# Fetch from Yahoo Finance
rbob = yf.download('RB=F', start=start_date, end=end_date, progress=False)[['Close']]
rbob.columns = ['rbob_futures_price']

# Merge and clean
df = retail_gas.join(wti_crude, how='outer').join(brent_crude, how='outer').join(rbob, how='outer')
df = df.ffill(limit=5).interpolate(method='linear').dropna()

# Calculate derived metrics
df['wti_per_gallon'] = df['wti_crude_price'] / 42
df['crack_spread'] = df['rbob_futures_price'] - df['wti_per_gallon']
df['retail_spread'] = df['retail_gas_price'] - df['rbob_futures_price']
df['total_spread'] = df['crack_spread'] + df['retail_spread']
df['above_3'] = (df['retail_gas_price'] > TARGET_PRICE).astype(int)
df['year'] = df.index.year
df['month'] = df.index.month
df['is_november'] = (df['month'] == 11).astype(int)

print(f"✓ Loaded {len(df)} observations from {df.index[0].date()} to {df.index[-1].date()}\n")

# ============================================================================
# SECTION 2: CURRENT MARKET SNAPSHOT
# ============================================================================

current_price = df['retail_gas_price'].iloc[-1]
current_wti = df['wti_crude_price'].iloc[-1]
current_rbob = df['rbob_futures_price'].iloc[-1]
current_crack = df['crack_spread'].iloc[-1]
current_retail_spread = df['retail_spread'].iloc[-1]
current_total_spread = df['total_spread'].iloc[-1]
current_date = df.index[-1]
days_to_november = (TARGET_DATE - current_date).days

gap_to_target = current_price - TARGET_PRICE
pct_change_needed = ((TARGET_PRICE / current_price) - 1) * 100

print("="*80)
print("📍 CURRENT MARKET SNAPSHOT")
print("="*80)
print(f"\nAs of: {current_date.date()}")
print(f"Days to November 2025: {days_to_november}\n")
print(f"Retail Gas Price:    ${current_price:.3f}/gallon")
print(f"WTI Crude:           ${current_wti:.2f}/barrel (${current_wti/42:.3f}/gal)")
print(f"RBOB Futures:        ${current_rbob:.3f}/gallon")
print(f"\nSpreads:")
print(f"  Crack Spread:      ${current_crack:.3f}/gal")
print(f"  Retail Spread:     ${current_retail_spread:.3f}/gal")
print(f"  Total Spread:      ${current_total_spread:.3f}/gal")
print(f"\nTarget Analysis:")
print(f"  Target Price:      ${TARGET_PRICE:.2f}/gallon")
print(f"  Current Gap:       ${gap_to_target:+.3f}")
print(f"  % Change Needed:   {pct_change_needed:+.2f}%")
print(f"  Status:            {'✓ ABOVE' if current_price > TARGET_PRICE else '✗ BELOW'} threshold")
print("="*80 + "\n")

# ============================================================================
# SECTION 3: HISTORICAL PROBABILITY ANALYSIS
# ============================================================================

hist_above_3 = (df['above_3'].sum() / len(df)) * 100
november_data = df[df['is_november'] == 1]
nov_above_3 = (november_data['above_3'].sum() / len(november_data)) * 100 if len(november_data) > 0 else 0
recent_data = df[df.index >= (datetime.now() - timedelta(days=3*365))]
recent_above_3 = (recent_data['above_3'].sum() / len(recent_data)) * 100

# November seasonality
november_years = df[df['is_november'] == 1].groupby('year')['retail_gas_price'].mean()
october_years = df[df['month'] == 10].groupby('year')['retail_gas_price'].mean()
nov_changes = ((november_years - october_years) / october_years * 100).dropna()

print("="*80)
print("📊 HISTORICAL PROBABILITY ANALYSIS")
print("="*80)
print(f"\nDataset: {len(df)} observations ({df.index[0].year}-{df.index[-1].year})")
print(f"\nHistorical Probabilities:")
print(f"  Overall (all months):      {hist_above_3:.1f}%")
print(f"  November-specific:         {nov_above_3:.1f}%")
print(f"  Recent (last 3 years):     {recent_above_3:.1f}%")
print(f"\nNovember Seasonality (Oct → Nov):")
print(f"  Average change:            {nov_changes.mean():+.2f}%")
print(f"  Median change:             {nov_changes.median():+.2f}%")
print(f"  Std deviation:             {nov_changes.std():.2f}%")

expected_nov_price = current_price * (1 + nov_changes.mean()/100)
print(f"\nIf pattern repeats:")
print(f"  Expected November price:   ${expected_nov_price:.3f}/gallon")
print(f"  Would be:                  {'✓ ABOVE' if expected_nov_price > TARGET_PRICE else '✗ BELOW'} $3.00")
print("="*80 + "\n")

prob_historical = nov_above_3

# ============================================================================
# SECTION 4: OPTIONS-IMPLIED PROBABILITY ⭐ (PRIMARY METHOD)
# ============================================================================

print("="*80)
print("⭐ OPTIONS-IMPLIED PROBABILITY ANALYSIS")
print("="*80)
print("\nExtracting forward-looking market expectations from WTI options...\n")

crude_ticker = yf.Ticker("CL=F")
options_implied_prob = None
implied_vol = None

try:
    expirations = crude_ticker.options
    
    if not expirations:
        raise Exception("No options expirations available")
    
    # Find November 2025 or closest
    nov_2025_exps = [exp for exp in expirations if '2025-11' in exp]
    
    if nov_2025_exps:
        target_exp = nov_2025_exps[0]
        print(f"✓ Found November 2025 expiration: {target_exp}")
    else:
        closest_exp = min(expirations, 
                         key=lambda x: abs((datetime.strptime(x, '%Y-%m-%d') - TARGET_DATE).days))
        target_exp = closest_exp
        days_diff = abs((datetime.strptime(closest_exp, '%Y-%m-%d') - TARGET_DATE).days)
        print(f"⚠ November 2025 not available. Using closest: {target_exp} ({days_diff} days off)")
    
    # Get options chain
    opt = crude_ticker.option_chain(target_exp)
    
    # Extract implied volatility
    all_ivs = []
    if not opt.calls.empty and 'impliedVolatility' in opt.calls.columns:
        all_ivs.extend(opt.calls['impliedVolatility'].dropna().tolist())
    if not opt.puts.empty and 'impliedVolatility' in opt.puts.columns:
        all_ivs.extend(opt.puts['impliedVolatility'].dropna().tolist())
    
    if all_ivs:
        implied_vol = np.mean(all_ivs)
        print(f"✓ Extracted IV from {len(all_ivs)} options")
        print(f"  Average Implied Volatility: {implied_vol*100:.1f}%\n")
    else:
        raise Exception("No implied volatility data available")
        
except Exception as e:
    print(f"⚠ Options fetch failed: {e}")
    print("\nUsing historical volatility as fallback...\n")
    wti_returns = df['wti_crude_price'].pct_change().dropna()
    implied_vol = wti_returns.std() * np.sqrt(252)
    print(f"Historical WTI Volatility (annualized): {implied_vol*100:.1f}%")

# Calculate probability
if implied_vol and implied_vol > 0:
    avg_crack = df['crack_spread'].mean()
    avg_retail_spread = df['retail_spread'].mean()
    total_spread_avg = avg_crack + avg_retail_spread
    
    wti_required = (TARGET_PRICE - total_spread_avg) * 42
    time_to_exp = days_to_november / 365.0
    
    if time_to_exp > 0:
        d2 = (math.log(current_wti / wti_required) - 0.5 * implied_vol**2 * time_to_exp) / (implied_vol * math.sqrt(time_to_exp))
        options_implied_prob = norm.cdf(d2) * 100
        
        print("\n" + "-"*80)
        print("PROBABILITY CALCULATION")
        print("-"*80)
        print(f"Current WTI:              ${current_wti:.2f}/barrel")
        print(f"Required WTI for $3.00:   ${wti_required:.2f}/barrel")
        print(f"WTI change needed:        {((wti_required/current_wti - 1)*100):+.1f}%")
        print(f"Average spreads:          ${total_spread_avg:.3f}/gal")
        print(f"Implied volatility:       {implied_vol*100:.1f}%")
        print(f"Time to November:         {days_to_november} days ({time_to_exp:.2f} years)")
        print(f"\n⭐ OPTIONS-IMPLIED PROBABILITY: {options_implied_prob:.1f}%")
        
        if options_implied_prob > 70:
            confidence = "HIGH (>70%)"
            expectation = "Market expects prices ABOVE $3.00 ✓"
        elif options_implied_prob > 50:
            confidence = "MODERATE (50-70%)"
            expectation = "Market leans ABOVE $3.00"
        elif options_implied_prob > 30:
            confidence = "MODERATE (30-50%)"
            expectation = "Market leans BELOW $3.00"
        else:
            confidence = "HIGH (<30%)"
            expectation = "Market expects prices BELOW $3.00 ✗"
        
        print(f"\nConfidence Level:         {confidence}")
        print(f"Market Expectation:       {expectation}")
else:
    print("\n⚠ Cannot calculate options-implied probability")
    options_implied_prob = None

print("\n" + "="*80 + "\n")

prob_options = options_implied_prob if options_implied_prob else prob_historical

# ============================================================================
# SECTION 5: SCENARIO ANALYSIS
# ============================================================================

print("="*80)
print("🎯 SCENARIO ANALYSIS: What gets us to $3.00?")
print("="*80)

scenarios = []
wti_req_current = (TARGET_PRICE - current_total_spread) * 42
wti_change_1 = ((wti_req_current / current_wti) - 1) * 100
scenarios.append(('Current Spreads', wti_req_current, wti_change_1, current_total_spread))

avg_spread = df['total_spread'].mean()
wti_req_avg = (TARGET_PRICE - avg_spread) * 42
wti_change_2 = ((wti_req_avg / current_wti) - 1) * 100
scenarios.append(('Historical Avg Spreads', wti_req_avg, wti_change_2, avg_spread))

tight_spread = df['total_spread'].quantile(0.25)
wti_req_tight = (TARGET_PRICE - tight_spread) * 42
wti_change_3 = ((wti_req_tight / current_wti) - 1) * 100
scenarios.append(('Tight Spreads (P25)', wti_req_tight, wti_change_3, tight_spread))

print(f"\nCurrent WTI: ${current_wti:.2f}/barrel\n")
for name, wti_req, change, spread in scenarios:
    print(f"{name:25s} → WTI needs ${wti_req:6.2f} ({change:+6.1f}%) | Spread: ${spread:.3f}/gal")

print("="*80 + "\n")

# ============================================================================
# SECTION 6: ENSEMBLE FORECAST & FINAL RECOMMENDATION
# ============================================================================

print("="*80)
print("🎯 ENSEMBLE FORECAST - FINAL PROBABILITY ESTIMATE")
print("="*80)

# Weights (emphasize forward-looking methods)
if options_implied_prob:
    weights = {'historical': 0.20, 'options': 0.50, 'seasonality': 0.30}
    
    if current_price > TARGET_PRICE and nov_changes.mean() < 0:
        seasonality_prob = 100 - abs(nov_changes.mean()) * 10
    else:
        seasonality_prob = prob_historical
    
    ensemble_prob = (
        weights['historical'] * prob_historical +
        weights['options'] * prob_options +
        weights['seasonality'] * seasonality_prob
    )
else:
    weights = {'historical': 0.60, 'recent': 0.40}
    ensemble_prob = weights['historical'] * prob_historical + weights['recent'] * recent_above_3

print(f"\nComponent Probabilities:")
print(f"  Historical (Nov only):     {prob_historical:5.1f}%  (weight: {weights.get('historical', 0)*100:.0f}%)")
if options_implied_prob:
    print(f"  Options-Implied:  ⭐       {prob_options:5.1f}%  (weight: {weights.get('options', 0)*100:.0f}%)")
    print(f"  Seasonality-Adjusted:      {seasonality_prob:5.1f}%  (weight: {weights.get('seasonality', 0)*100:.0f}%)")
else:
    print(f"  Recent (3-year):           {recent_above_3:5.1f}%  (weight: {weights.get('recent', 0)*100:.0f}%)")

print(f"\n{'='*80}")
print(f"\n🎯 FINAL ENSEMBLE PROBABILITY: {ensemble_prob:.1f}%")
print(f"\n{'='*80}")

# Recommendation
print("\n💡 RECOMMENDATION:")
if ensemble_prob > 65:
    recommendation = "STRONG BUY (YES)"
    confidence_desc = "High confidence that prices will be above $3.00"
elif ensemble_prob > 50:
    recommendation = "MODERATE BUY (YES)"
    confidence_desc = "Moderate confidence leaning toward above $3.00"
elif ensemble_prob > 35:
    recommendation = "MODERATE SELL (NO)"
    confidence_desc = "Moderate confidence leaning toward below $3.00"
else:
    recommendation = "STRONG SELL (NO)"
    confidence_desc = "High confidence that prices will be below $3.00"

print(f"  {recommendation}")
print(f"  {confidence_desc}")

print(f"\n📋 Key Factors:")
print(f"  • Current price: ${current_price:.3f}/gal ({'above' if current_price > TARGET_PRICE else 'below'} target)")
print(f"  • Days to November: {days_to_november}")
print(f"  • Historical November probability: {nov_above_3:.1f}%")
print(f"  • Typical Oct→Nov change: {nov_changes.mean():.1f}%")
if options_implied_prob:
    print(f"  • Market expectation (options): {options_implied_prob:.1f}%")
    print(f"  • Required WTI: ${wti_required:.2f}/barrel (current: ${current_wti:.2f})")

print("\n" + "="*80)

# ============================================================================
# SECTION 7: EXPORT DATA
# ============================================================================

os.makedirs('data', exist_ok=True)

# Export summary
snapshot = pd.DataFrame({
    'metric': ['current_date', 'retail_gas_price', 'wti_crude_price', 'target_price', 
               'gap_to_target', 'days_to_november', 'hist_probability', 'options_probability',
               'ensemble_probability', 'recommendation'],
    'value': [current_date.date(), current_price, current_wti, TARGET_PRICE, gap_to_target,
              days_to_november, prob_historical, prob_options if prob_options else None, 
              ensemble_prob, recommendation]
})
snapshot.to_csv('data/analysis_summary.csv', index=False)

# Export report
with open('data/kalshi_analysis_report.txt', 'w') as f:
    f.write("="*80 + "\n")
    f.write("KALSHI CONTRACT ANALYSIS REPORT\n")
    f.write("US Gas Prices November 2025 > $3.00\n")
    f.write("="*80 + "\n\n")
    f.write(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write(f"FINAL RECOMMENDATION: {recommendation}\n")
    f.write(f"Ensemble Probability: {ensemble_prob:.1f}%\n\n")
    f.write(f"Current Price: ${current_price:.3f}/gal\n")
    f.write(f"Days to November: {days_to_november}\n\n")
    f.write(f"Historical Prob: {prob_historical:.1f}%\n")
    if options_implied_prob:
        f.write(f"Options Prob: {options_implied_prob:.1f}%\n")
    f.write(f"Ensemble Prob: {ensemble_prob:.1f}%\n")

print("\n✓ Data exported to data/ directory")
print("  - analysis_summary.csv")
print("  - kalshi_analysis_report.txt")

print("\n" + "="*80)
print("✓ ANALYSIS COMPLETE")
print("="*80)

