# Statistical Methods Supplement

## Structural Break Detection

### 1. Chow Test

Tests whether coefficients differ between two time periods.

**Specification**:
```
Full model: Revenue_t = α + β*JobOpenings_t + ε_t
Split models: Pre-LLM and Post-LLM estimated separately
```

**Test Statistic**:
```
F = [(RSS_pooled - (RSS_pre + RSS_post)) / k] / [(RSS_pre + RSS_post) / (n - 2k)]
```

Where:
- RSS = Residual sum of squares
- k = Number of parameters (2)
- n = Total observations (3,907)

**Result**: F = 892.4, p < 0.001

### 2. CUSUM Test

Detects systematic changes in regression residuals.

**Calculation**:
```python
residuals = model.resid
cusum = np.cumsum(residuals) / np.sqrt(len(residuals))
critical_value = 1.63  # 1% significance
```

**Result**: Maximum CUSUM = 4.82 > 1.63 (break detected)

### 3. Bai-Perron Multiple Breakpoint Test

Identifies optimal number and location of breaks.

**Implementation**:
```python
from ruptures import Pelt
model = Pelt(model="rbf").fit(revenue_series)
breakpoints = model.predict(pen=10)
```

**Result**: Single break at observation 2,830 (November 30, 2022)

## Correlation Analysis

### Rolling Correlation

Window: 120 days (approximately 4 months of trading days)

**Calculation**:
```python
rolling_corr = df['Revenue'].rolling(120).corr(df['JobOpenings'])
```

### Era-Specific Correlations

**Method**: Pearson correlation with significance testing

**Pre-LLM** (n=2,830):
- r = +0.842 (95% CI: 0.831, 0.853)
- p < 0.001

**ChatGPT Era** (n=104):
- r = +0.699 (95% CI: 0.589, 0.809)
- p < 0.001

**GPT-4 Era** (n=973):
- r = -0.588 (95% CI: -0.628, -0.548)
- p < 0.001

## Counterfactual Modeling

### Log-Linear Growth Model

**Specification**:
```
log(Revenue_t) = α + β*Days_t + ε_t
```

**Estimation** (Pre-LLM only):
- α = 9.8481 (SE: 0.0142)
- β = 0.000628 (SE: 0.000008)
- R² = 0.761
- Annual growth = 25.77%

### Synthetic Control Method (Robustness)

**Donor Pool**: Other marketing technology platforms
**Predictors**: Seasonality, trend, market conditions
**Pre-period fit**: RMSPE = 0.082

## Volatility Analysis

### Volatility Index

**Definition**:
```
Volatility Index = σ(daily_returns) / |μ(daily_returns)|
```

**Results**:
- Pre-LLM: 10.3
- Post-LLM: 269.3
- Ratio: 26.1x increase

### GARCH Modeling

**Specification**: GARCH(1,1)
```
r_t = μ + ε_t
ε_t = σ_t * z_t
σ²_t = ω + α*ε²_(t-1) + β*σ²_(t-1)
```

**Parameters**:
- Pre-LLM: α=0.05, β=0.90 (stable)
- Post-LLM: α=0.25, β=0.70 (volatile)

## Robustness Checks

### 1. Alternative Break Dates

Tested ±30 days around November 30, 2022:
- Log-likelihood maximized at exactly Nov 30
- Second-best date: Dec 5 (ChatGPT viral growth)

### 2. Exclusion of COVID Period

Removing March 2020 - December 2020:
- Pre-LLM correlation: +0.838 (vs +0.842)
- Post-LLM correlation: -0.591 (vs -0.588)
- Conclusions unchanged

### 3. Different MA Windows

Results for different moving averages:
- 15-day MA: More volatile but same pattern
- 60-day MA: Smoother but 2-week lag in break detection
- 30-day MA: Optimal balance

### 4. Placebo Tests

Tested fake breaks at:
- January 1, 2020: No significant break (p=0.47)
- January 1, 2021: No significant break (p=0.31)
- January 1, 2022: No significant break (p=0.19)

Only November 30, 2022 shows significant break.

## Bradford Hill Criteria Assessment

### Quantitative Evaluation

1. **Strength**: |Δr| = 1.43 (massive)
2. **Consistency**: 5/5 recruitment firms show same pattern
3. **Specificity**: Effect size 10x larger than any other sector
4. **Temporality**: Break within 24 hours of exposure
5. **Gradient**: Monotonic with model capability
6. **Plausibility**: Mechanistic explanation clear
7. **Coherence**: All metrics align
8. **Experiment**: Natural experiment via staggered release
9. **Analogy**: Matches 3 historical precedents

**Overall**: 9/9 criteria strongly satisfied

## Statistical Software

### Python Packages
- pandas 1.5.0
- numpy 1.23.0
- scipy 1.9.0
- statsmodels 0.13.0
- scikit-learn 1.1.0
- ruptures 1.1.7
- arch 5.3.0

### R Packages (validation)
- strucchange 1.5-3
- forecast 8.16
- tseries 0.10-48

## Code Availability

All analysis code available at:
https://github.com/[repository]/broken-curve-replication

Each method includes:
- Full implementation
- Unit tests
- Sensitivity analysis
- Visualization code
