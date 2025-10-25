# Fix: ModuleNotFoundError: No module named 'distutils'

## Problem
Python 3.12+ removed `distutils` from the standard library. Some packages still try to import it, causing this error.

## Solution

### Option 1: Quick Fix (Recommended)
Run these commands in your terminal:

```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install setuptools (provides distutils replacement)
pip install --upgrade setuptools

# Reinstall all packages
pip install --upgrade --force-reinstall -r requirements.txt
```

### Option 2: Fresh Install
If Option 1 doesn't work, do a clean reinstall:

```bash
# Uninstall all packages
pip uninstall -y pandas numpy matplotlib seaborn yfinance pandas-datareader statsmodels scipy

# Install fresh with updated requirements
pip install -r requirements.txt
```

### Option 3: Use Python 3.11 (If issues persist)
If you're on Python 3.12 and still having issues:

1. Install Python 3.11 from python.org
2. Create a virtual environment:
```bash
python3.11 -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

## What Changed in requirements.txt

✅ Added `setuptools>=68.0.0` - Provides distutils replacement for Python 3.12+
✅ Updated `yfinance>=0.2.36` - Newer version with better Python 3.12+ support
✅ Organized dependencies with comments

## Verification

After installing, verify it works:

```python
# Test in Python
python -c "import pandas, numpy, matplotlib, seaborn, yfinance, pandas_datareader, statsmodels; print('All imports successful!')"
```

## Common Causes

This error typically comes from:
- **yfinance** (older versions)
- **pandas-datareader** (some versions)
- **setuptools** (missing or outdated)

The updated requirements.txt addresses all of these.

## If Error Persists

If you still see the error after trying the above:

1. **Check your Python version**:
```bash
python --version
```

2. **Check which package is failing**:
The error traceback will show which import failed. Share that with me and I can provide targeted help.

3. **Virtual Environment** (Strongly recommended):
```bash
# Create virtual environment
python -m venv gas_env

# Activate it
# Windows:
gas_env\Scripts\activate
# Mac/Linux:
source gas_env/bin/activate

# Install packages
pip install -r requirements.txt
```

## For Jupyter Notebook Users

If you're running in Jupyter:

```bash
# Install in the same environment as Jupyter
pip install -r requirements.txt

# Or install ipykernel and register the kernel
pip install ipykernel
python -m ipykernel install --user --name=gas_env --display-name="Python (Gas Modeling)"

# Then select this kernel in Jupyter
```

## Quick Test

Run this in your notebook's first cell to test:

```python
# Test all imports
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    from datetime import datetime, timedelta
    import warnings
    import pandas_datareader.data as web
    import yfinance as yf
    from statsmodels.tsa.stattools import adfuller
    print("✅ All imports successful!")
    print(f"pandas version: {pd.__version__}")
    print(f"yfinance version: {yf.__version__}")
except ImportError as e:
    print(f"❌ Import failed: {e}")
```

---

**After following these steps, your distutils error should be resolved!**

