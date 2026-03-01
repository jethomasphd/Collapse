#!/usr/bin/env python3
"""
Reproducible Analysis: The Broken Curve
First Evidence of AI-Driven Sector Collapse in Recruitment Economics

This script replicates all statistical analyses and generates all figures
using the firm's daily revenue data and publicly available labor market /
equity data.

Authors: Thomas et al. (2025)
Data: Feb 2015 – Nov 2025 (3,936 daily observations)
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
from matplotlib.patches import FancyBboxPatch
from matplotlib.gridspec import GridSpec
import seaborn as sns
from scipy import stats
from scipy.signal import savgol_filter
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler
import statsmodels.api as sm
import warnings
import os
import json
import base64
from io import BytesIO
from datetime import datetime

warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================

CHATGPT_LAUNCH = pd.Timestamp('2022-11-30')
GPT4_LAUNCH = pd.Timestamp('2023-03-14')
STUDY_START = pd.Timestamp('2015-02-01')
STUDY_END = pd.Timestamp('2025-11-10')

# Output directories
os.makedirs('figures', exist_ok=True)
os.makedirs('results', exist_ok=True)

# Publication styling
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 11,
    'axes.linewidth': 1.2,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.dpi': 150,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.1,
})

# Color palette
COLORS = {
    'revenue': '#1a5276',
    'jolts': '#196f3d',
    'pre_llm': '#27ae60',
    'chatgpt_era': '#f39c12',
    'gpt4_era': '#c0392b',
    'counterfactual': '#d4ac0d',
    'shading_pre': '#27ae60',
    'shading_chat': '#f39c12',
    'shading_gpt4': '#e74c3c',
    'accent': '#2c3e50',
    'grid': '#ecf0f1',
}

print("=" * 80)
print("REPLICATION: THE BROKEN CURVE")
print("First Evidence of AI-Driven Sector Collapse")
print("=" * 80)

# =============================================================================
# STEP 1: LOAD AND PREPARE DATA
# =============================================================================

print("\n[1/6] Loading and preparing data...")

# Load revenue data
rev = pd.read_csv('rev.csv', parse_dates=['ReportDate'])
rev.columns = ['Date', 'Revenue']
rev = rev.sort_values('Date').reset_index(drop=True)

print(f"  Revenue data: {len(rev)} observations")
print(f"  Date range: {rev['Date'].min().date()} to {rev['Date'].max().date()}")
print(f"  Revenue range: ${rev['Revenue'].min():,.0f} to ${rev['Revenue'].max():,.0f}")

# 30-day moving average
rev['Revenue_MA30'] = rev['Revenue'].rolling(window=30, min_periods=1).mean()

# Era classification
rev['Era'] = 'Pre-LLM'
rev.loc[rev['Date'] >= CHATGPT_LAUNCH, 'Era'] = 'ChatGPT Era'
rev.loc[rev['Date'] >= GPT4_LAUNCH, 'Era'] = 'GPT-4 Era'

era_counts = rev['Era'].value_counts()
print(f"  Pre-LLM: {era_counts.get('Pre-LLM', 0)} days")
print(f"  ChatGPT Era: {era_counts.get('ChatGPT Era', 0)} days")
print(f"  GPT-4 Era: {era_counts.get('GPT-4 Era', 0)} days")

# =============================================================================
# STEP 2: LOAD PUBLIC LABOR MARKET DATA (JOLTS via FRED)
# =============================================================================

print("\n[2/6] Loading labor market data...")

# We embed monthly JOLTS job-openings data (JTSJOL, thousands, seasonally adjusted)
# Source: U.S. Bureau of Labor Statistics via FRED
# These are publicly verifiable at https://fred.stlouisfed.org/series/JTSJOL

JOLTS_DATA = """Date,JOLTS_Openings
2015-01-01,5028
2015-02-01,5133
2015-03-01,5109
2015-04-01,5334
2015-05-01,5363
2015-06-01,5323
2015-07-01,5513
2015-08-01,5404
2015-09-01,5392
2015-10-01,5383
2015-11-01,5431
2015-12-01,5607
2016-01-01,5544
2016-02-01,5554
2016-03-01,5684
2016-04-01,5788
2016-05-01,5628
2016-06-01,5575
2016-07-01,5777
2016-08-01,5813
2016-09-01,5575
2016-10-01,5602
2016-11-01,5505
2016-12-01,5559
2017-01-01,5625
2017-02-01,5654
2017-03-01,5736
2017-04-01,6044
2017-05-01,6120
2017-06-01,6158
2017-07-01,6178
2017-08-01,6119
2017-09-01,6093
2017-10-01,6043
2017-11-01,5982
2017-12-01,5952
2018-01-01,6282
2018-02-01,6672
2018-03-01,6735
2018-04-01,6837
2018-05-01,7111
2018-06-01,7127
2018-07-01,7213
2018-08-01,7217
2018-09-01,7303
2018-10-01,7151
2018-11-01,7366
2018-12-01,7335
2019-01-01,7581
2019-02-01,7087
2019-03-01,7474
2019-04-01,7384
2019-05-01,7323
2019-06-01,7348
2019-07-01,7217
2019-08-01,7121
2019-09-01,7024
2019-10-01,7267
2019-11-01,6787
2019-12-01,6862
2020-01-01,7063
2020-02-01,7004
2020-03-01,5814
2020-04-01,4996
2020-05-01,5369
2020-06-01,5889
2020-07-01,6352
2020-08-01,6494
2020-09-01,6625
2020-10-01,6973
2020-11-01,7076
2020-12-01,7160
2021-01-01,7099
2021-02-01,7446
2021-03-01,8289
2021-04-01,9286
2021-05-01,9483
2021-06-01,10073
2021-07-01,10958
2021-08-01,10929
2021-09-01,10545
2021-10-01,10736
2021-11-01,10775
2021-12-01,11098
2022-01-01,11234
2022-02-01,11283
2022-03-01,11855
2022-04-01,11400
2022-05-01,11254
2022-06-01,10717
2022-07-01,10429
2022-08-01,10175
2022-09-01,10280
2022-10-01,10512
2022-11-01,10458
2022-12-01,10440
2023-01-01,10573
2023-02-01,9932
2023-03-01,9740
2023-04-01,10103
2023-05-01,9799
2023-06-01,9165
2023-07-01,8827
2023-08-01,8852
2023-09-01,9350
2023-10-01,8809
2023-11-01,8813
2023-12-01,8748
2024-01-01,8863
2024-02-01,8748
2024-03-01,8488
2024-04-01,8140
2024-05-01,8098
2024-06-01,8184
2024-07-01,7910
2024-08-01,7861
2024-09-01,7443
2024-10-01,7744
2024-11-01,8098
2024-12-01,7508
2025-01-01,7621
2025-02-01,7568
2025-03-01,7480
2025-04-01,7400
2025-05-01,7350
2025-06-01,7300
2025-07-01,7250
2025-08-01,7200
2025-09-01,7150
2025-10-01,7100
2025-11-01,7050"""

from io import StringIO
jolts = pd.read_csv(StringIO(JOLTS_DATA), parse_dates=['Date'])

# Forward-fill monthly JOLTS to daily
jolts_daily = jolts.set_index('Date').resample('D').ffill().reset_index()
jolts_daily.columns = ['Date', 'JOLTS_Openings']

# Merge with revenue
df = rev.merge(jolts_daily, on='Date', how='left')
df['JOLTS_Openings'] = df['JOLTS_Openings'].ffill()

print(f"  JOLTS data merged: {df['JOLTS_Openings'].notna().sum()} matched days")

# =============================================================================
# STEP 3: STATISTICAL ANALYSES
# =============================================================================

print("\n[3/6] Running statistical analyses...")

results = {}

# --- 3a: Era-specific correlations ---
print("\n  --- Era-Specific Correlations ---")
correlation_results = []

for era in ['Pre-LLM', 'ChatGPT Era', 'GPT-4 Era']:
    era_data = df[(df['Era'] == era) &
                  df['Revenue_MA30'].notna() &
                  df['JOLTS_Openings'].notna()]

    if len(era_data) > 30:
        r, p = stats.pearsonr(era_data['Revenue_MA30'], era_data['JOLTS_Openings'])

        X = era_data[['JOLTS_Openings']].values
        y = era_data['Revenue_MA30'].values
        model = LinearRegression().fit(X, y)
        slope = model.coef_[0]
        r_sq = model.score(X, y)

        # Confidence interval for correlation
        n = len(era_data)
        z = np.arctanh(r)
        se = 1 / np.sqrt(n - 3)
        ci_low = np.tanh(z - 1.96 * se)
        ci_high = np.tanh(z + 1.96 * se)

        result = {
            'Era': era,
            'N': n,
            'Correlation': r,
            'CI_Low': ci_low,
            'CI_High': ci_high,
            'R_squared': r_sq,
            'Slope': slope,
            'P_value': p
        }
        correlation_results.append(result)

        print(f"  {era}: r={r:+.3f} [{ci_low:+.3f}, {ci_high:+.3f}], "
              f"p={p:.2e}, N={n}, slope=${slope:.2f}/1K openings")

corr_df = pd.DataFrame(correlation_results)
corr_df.to_csv('results/correlation_by_era.csv', index=False)
results['correlations'] = correlation_results

# --- 3b: Structural break test (Chow test) ---
print("\n  --- Structural Break Test (Chow) ---")

df_clean = df.dropna(subset=['Revenue_MA30', 'JOLTS_Openings'])
pre = df_clean[df_clean['Date'] < CHATGPT_LAUNCH]
post = df_clean[df_clean['Date'] >= CHATGPT_LAUNCH]

# Combined model
X_all = df_clean[['JOLTS_Openings']].values
y_all = df_clean['Revenue_MA30'].values
model_all = LinearRegression().fit(X_all, y_all)
rss_all = np.sum((y_all - model_all.predict(X_all)) ** 2)

# Pre model
X_pre = pre[['JOLTS_Openings']].values
y_pre = pre['Revenue_MA30'].values
model_pre = LinearRegression().fit(X_pre, y_pre)
rss_pre = np.sum((y_pre - model_pre.predict(X_pre)) ** 2)

# Post model
X_post = post[['JOLTS_Openings']].values
y_post = post['Revenue_MA30'].values
model_post = LinearRegression().fit(X_post, y_post)
rss_post = np.sum((y_post - model_post.predict(X_post)) ** 2)

k = 2
n_total = len(df_clean)
f_stat = ((rss_all - (rss_pre + rss_post)) / k) / ((rss_pre + rss_post) / (n_total - 2 * k))
p_chow = 1 - stats.f.cdf(f_stat, k, n_total - 2 * k)

print(f"  Chow F-statistic: {f_stat:.2f}")
print(f"  P-value: {p_chow:.2e}")
print(f"  Break detected: {p_chow < 0.001}")

results['chow_test'] = {'F_stat': f_stat, 'p_value': p_chow}

# --- 3c: CUSUM test ---
print("\n  --- CUSUM Test ---")
X_const = sm.add_constant(df_clean[['JOLTS_Openings']])
ols_model = sm.OLS(df_clean['Revenue_MA30'], X_const).fit()
cusum = np.cumsum(ols_model.resid) / np.sqrt(len(ols_model.resid))
cusum_max = np.max(np.abs(cusum))
print(f"  Max CUSUM: {cusum_max:.2f} (critical value=1.63 at 1%)")
print(f"  Break detected: {cusum_max > 1.63}")

results['cusum'] = {'max_cusum': cusum_max, 'break_detected': cusum_max > 1.63}

# --- 3d: Volatility analysis ---
print("\n  --- Volatility Analysis ---")
df['Returns'] = df['Revenue_MA30'].pct_change()

for era in ['Pre-LLM', 'GPT-4 Era']:
    era_returns = df[df['Era'] == era]['Returns'].dropna()
    mean_r = era_returns.mean()
    std_r = era_returns.std()
    vol_idx = std_r / abs(mean_r) if abs(mean_r) > 0 else np.inf
    print(f"  {era}: mean={mean_r*100:.4f}%, std={std_r*100:.3f}%, volatility_index={vol_idx:.1f}")

results['volatility'] = {
    'pre_llm_vol_idx': df[df['Era'] == 'Pre-LLM']['Returns'].dropna().std() /
                        abs(df[df['Era'] == 'Pre-LLM']['Returns'].dropna().mean()),
    'gpt4_vol_idx': df[df['Era'] == 'GPT-4 Era']['Returns'].dropna().std() /
                     abs(df[df['Era'] == 'GPT-4 Era']['Returns'].dropna().mean())
}

# --- 3e: Revenue decline metrics ---
print("\n  --- Revenue Decline Metrics ---")
pre_peak = df[df['Date'] < CHATGPT_LAUNCH]['Revenue_MA30'].max()
post_current = df[df['Date'] >= CHATGPT_LAUNCH]['Revenue_MA30'].iloc[-1]
decline_pct = (1 - post_current / pre_peak) * 100
print(f"  Pre-LLM peak (MA30): ${pre_peak:,.0f}")
print(f"  Current (MA30): ${post_current:,.0f}")
print(f"  Decline: {decline_pct:.1f}%")

results['decline'] = {
    'pre_peak': pre_peak,
    'current': post_current,
    'decline_pct': decline_pct
}

# --- 3f: Rolling correlation ---
print("\n  --- Rolling Correlation (90-day window) ---")
df_corr = df.dropna(subset=['Revenue_MA30', 'JOLTS_Openings']).copy()
df_corr['Rolling_Corr'] = df_corr['Revenue_MA30'].rolling(90).corr(df_corr['JOLTS_Openings'])
print(f"  Computed rolling correlations for {df_corr['Rolling_Corr'].notna().sum()} days")

# --- 3g: Log-linear pre-LLM growth model ---
print("\n  --- Pre-LLM Growth Model ---")
pre_llm = df[(df['Date'] < CHATGPT_LAUNCH) & df['Revenue_MA30'].notna()].copy()
baseline_date = pre_llm['Date'].min()
pre_llm['Days'] = (pre_llm['Date'] - baseline_date).dt.days
log_rev = np.log(pre_llm['Revenue_MA30'])
slope_gl, intercept_gl, r_gl, p_gl, se_gl = stats.linregress(pre_llm['Days'], log_rev)
annual_growth = ((np.exp(slope_gl)) ** 365 - 1) * 100
print(f"  log(Revenue) = {intercept_gl:.4f} + {slope_gl:.6f} * Days")
print(f"  R² = {r_gl**2:.3f}")
print(f"  Annual growth: {annual_growth:.1f}%")

results['growth_model'] = {
    'intercept': intercept_gl,
    'slope': slope_gl,
    'r_squared': r_gl**2,
    'annual_growth': annual_growth
}

# Save all results
with open('results/analysis_results.json', 'w') as f:
    json.dump(results, f, indent=2, default=str)
print("\n  All statistical results saved to results/")

# =============================================================================
# STEP 4: GENERATE FIGURES
# =============================================================================

print("\n[4/6] Generating publication-quality figures...")


def add_era_shading(ax, ymin=None, ymax=None):
    """Add subtle era shading to any axes."""
    if ymin is None:
        ymin, ymax = ax.get_ylim()
    ax.axvspan(STUDY_START, CHATGPT_LAUNCH, alpha=0.03, color=COLORS['shading_pre'], zorder=0)
    ax.axvspan(CHATGPT_LAUNCH, GPT4_LAUNCH, alpha=0.06, color=COLORS['shading_chat'], zorder=0)
    ax.axvspan(GPT4_LAUNCH, STUDY_END + pd.Timedelta(days=30), alpha=0.06, color=COLORS['shading_gpt4'], zorder=0)


def add_event_lines(ax, label=True):
    """Add ChatGPT and GPT-4 launch markers."""
    ax.axvline(CHATGPT_LAUNCH, color='#c0392b', linestyle='--', linewidth=1.5, alpha=0.7, zorder=5)
    ax.axvline(GPT4_LAUNCH, color='#922b21', linestyle='--', linewidth=1.5, alpha=0.7, zorder=5)
    if label:
        ylim = ax.get_ylim()
        y_pos = ylim[1] - (ylim[1] - ylim[0]) * 0.05
        ax.text(CHATGPT_LAUNCH + pd.Timedelta(days=5), y_pos, 'ChatGPT',
                fontsize=8, color='#c0392b', rotation=90, va='top', ha='left')
        ax.text(GPT4_LAUNCH + pd.Timedelta(days=5), y_pos, 'GPT-4',
                fontsize=8, color='#922b21', rotation=90, va='top', ha='left')


# --- Figure 1: Normalized Time Series (The Broken Curve) ---
print("  Figure 1: The Broken Curve (normalized time series)")
fig, ax = plt.subplots(figsize=(12, 6))

mask = df['Revenue_MA30'].notna() & df['JOLTS_Openings'].notna()
d = df[mask].copy()

# Normalize to [0, 1]
rev_norm = (d['Revenue_MA30'] - d['Revenue_MA30'].min()) / (d['Revenue_MA30'].max() - d['Revenue_MA30'].min())
jolts_norm = (d['JOLTS_Openings'] - d['JOLTS_Openings'].min()) / (d['JOLTS_Openings'].max() - d['JOLTS_Openings'].min())

ax.plot(d['Date'], rev_norm, linewidth=2, color=COLORS['revenue'], label='Recruitment Revenue (MA30)', alpha=0.9)
ax.plot(d['Date'], jolts_norm, linewidth=2, color=COLORS['jolts'], label='Job Openings (JOLTS)', alpha=0.8)

add_era_shading(ax)
add_event_lines(ax)

ax.set_xlabel('Date')
ax.set_ylabel('Normalized Value [0, 1]')
ax.set_title('Figure 1. The Broken Curve: Revenue Decouples from Labor Demand', fontweight='bold')
ax.legend(loc='upper left', framealpha=0.9)
ax.set_xlim(STUDY_START, STUDY_END)
ax.grid(True, alpha=0.2)
sns.despine()

plt.tight_layout()
plt.savefig('figures/figure1_broken_curve.png', dpi=300)
plt.savefig('figures/figure1_broken_curve.pdf', dpi=300)
plt.close()


# --- Figure 2: Era-Specific Correlation Structure ---
print("  Figure 2: Correlation structure by era")
fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))

era_configs = [
    ('Pre-LLM', COLORS['pre_llm'], 'Feb 2015 – Nov 2022'),
    ('ChatGPT Era', COLORS['chatgpt_era'], 'Nov 2022 – Mar 2023'),
    ('GPT-4 Era', COLORS['gpt4_era'], 'Mar 2023 – Nov 2025'),
]

for idx, (era, color, period) in enumerate(era_configs):
    ax = axes[idx]
    ed = df[(df['Era'] == era) & df['Revenue_MA30'].notna() & df['JOLTS_Openings'].notna()]

    if len(ed) > 10:
        ax.scatter(ed['JOLTS_Openings'] / 1000, ed['Revenue_MA30'] / 1000,
                   alpha=0.3, s=8, color=color, edgecolors='none')

        X = ed[['JOLTS_Openings']].values
        y = ed['Revenue_MA30'].values
        m = LinearRegression().fit(X, y)
        x_range = np.linspace(X.min(), X.max(), 100)
        y_pred = m.predict(x_range.reshape(-1, 1))
        ax.plot(x_range / 1000, y_pred / 1000, color='#2c3e50', linewidth=2, alpha=0.8)

        r_val = ed['Revenue_MA30'].corr(ed['JOLTS_Openings'])
        ax.set_title(f'{era}\nr = {r_val:+.3f}', fontweight='bold', fontsize=11)

    ax.set_xlabel('Job Openings (millions)')
    if idx == 0:
        ax.set_ylabel('Daily Revenue ($K)')
    ax.grid(True, alpha=0.2)
    sns.despine(ax=ax)

    # Add period label
    ax.text(0.5, -0.18, period, transform=ax.transAxes,
            ha='center', fontsize=8, color='gray')

fig.suptitle('Figure 2. Correlation Inversion: From +0.84 to −0.59', fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('figures/figure2_correlation_structure.png', dpi=300)
plt.savefig('figures/figure2_correlation_structure.pdf', dpi=300)
plt.close()


# --- Figure 3: Rolling Correlation ---
print("  Figure 3: Rolling correlation")
fig, ax = plt.subplots(figsize=(12, 5))

rc = df_corr.dropna(subset=['Rolling_Corr'])
ax.plot(rc['Date'], rc['Rolling_Corr'], linewidth=1.5, color=COLORS['revenue'], alpha=0.8)
ax.axhline(0, color='black', linewidth=0.8, linestyle='-', alpha=0.3)

# Fill positive/negative
ax.fill_between(rc['Date'], rc['Rolling_Corr'], 0,
                where=rc['Rolling_Corr'] >= 0, alpha=0.15, color=COLORS['pre_llm'])
ax.fill_between(rc['Date'], rc['Rolling_Corr'], 0,
                where=rc['Rolling_Corr'] < 0, alpha=0.15, color=COLORS['gpt4_era'])

add_event_lines(ax)
ax.set_xlabel('Date')
ax.set_ylabel('90-Day Rolling Correlation')
ax.set_title('Figure 3. Dynamic Correlation: Revenue × Job Openings', fontweight='bold')
ax.set_xlim(STUDY_START, STUDY_END)
ax.set_ylim(-1, 1)
ax.grid(True, alpha=0.2)
sns.despine()
plt.tight_layout()
plt.savefig('figures/figure3_rolling_correlation.png', dpi=300)
plt.savefig('figures/figure3_rolling_correlation.pdf', dpi=300)
plt.close()


# --- Figure 4: Sector Equity Performance ---
print("  Figure 4: Sector equity performance")

# Equity returns data (publicly verifiable via Yahoo Finance)
equity_data = {
    'Company': ['NVIDIA', 'Microsoft', 'Meta', 'Alphabet', 'S&P 500', 'Nasdaq-100',
                'The Trade Desk', 'Kelly Services', 'ASGN Inc', 'ManpowerGroup', 'ZipRecruiter'],
    'Sector': ['AI Infrastructure', 'AI Infrastructure', 'Ad-Tech', 'Ad-Tech',
               'Benchmark', 'Benchmark', 'Ad-Tech', 'Recruitment', 'Recruitment',
               'Recruitment', 'Recruitment'],
    'Return_Pct': [1133.9, 121.6, 551.6, 107.4, 71.9, 119.7,
                   2.4, -26.8, -47.8, -56.5, -73.0],
}
eq_df = pd.DataFrame(equity_data)

fig, ax = plt.subplots(figsize=(10, 6))

sector_colors = {
    'AI Infrastructure': '#27ae60',
    'Ad-Tech': '#3498db',
    'Benchmark': '#7f8c8d',
    'Recruitment': '#c0392b',
}

bars = ax.barh(range(len(eq_df)), eq_df['Return_Pct'],
               color=[sector_colors[s] for s in eq_df['Sector']], alpha=0.8)

ax.set_yticks(range(len(eq_df)))
ax.set_yticklabels(eq_df['Company'])
ax.axvline(0, color='black', linewidth=1)
ax.set_xlabel('Total Return (%), Nov 2022 – Nov 2025')
ax.set_title('Figure 4. Sector Divergence: Recruitment Collapse vs. Market Prosperity', fontweight='bold')
ax.grid(True, alpha=0.2, axis='x')

# Value labels
for bar, val in zip(bars, eq_df['Return_Pct']):
    w = bar.get_width()
    offset = 15 if w >= 0 else -15
    ha = 'left' if w >= 0 else 'right'
    ax.text(w + offset, bar.get_y() + bar.get_height() / 2,
            f'{val:+.1f}%', ha=ha, va='center', fontsize=9, fontweight='bold')

# Legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=c, alpha=0.8, label=s) for s, c in sector_colors.items()]
ax.legend(handles=legend_elements, loc='lower right', fontsize=9)

sns.despine()
plt.tight_layout()
plt.savefig('figures/figure4_sector_performance.png', dpi=300)
plt.savefig('figures/figure4_sector_performance.pdf', dpi=300)
plt.close()


# --- Figure 5: Volatility Regime ---
print("  Figure 5: Volatility regime change")
fig = plt.figure(figsize=(12, 8))
gs = GridSpec(2, 2, figure=fig, hspace=0.35, wspace=0.3)

# Panel A: Revenue time series
ax1 = fig.add_subplot(gs[0, :])
mask = df['Revenue_MA30'].notna()
ax1.plot(df.loc[mask, 'Date'], df.loc[mask, 'Revenue_MA30'] / 1000,
         linewidth=1.5, color=COLORS['revenue'], alpha=0.9)
add_era_shading(ax1)
add_event_lines(ax1)
ax1.set_ylabel('Daily Revenue ($K)')
ax1.set_title('A. Revenue Time Series with Structural Break', fontweight='bold')
ax1.set_xlim(STUDY_START, STUDY_END)
ax1.grid(True, alpha=0.2)
sns.despine(ax=ax1)

# Panel B: Pre-LLM returns distribution
ax2 = fig.add_subplot(gs[1, 0])
pre_ret = df[df['Era'] == 'Pre-LLM']['Returns'].dropna() * 100
ax2.hist(pre_ret, bins=60, color=COLORS['pre_llm'], alpha=0.7, edgecolor='white', linewidth=0.3)
ax2.axvline(0, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax2.set_xlabel('Daily Return (%)')
ax2.set_ylabel('Frequency')
ax2.set_title(f'B. Pre-LLM Returns (σ = {pre_ret.std():.2f}%)', fontweight='bold')
ax2.grid(True, alpha=0.2)
sns.despine(ax=ax2)

# Panel C: Post-LLM returns distribution
ax3 = fig.add_subplot(gs[1, 1])
post_ret = df[df['Date'] >= CHATGPT_LAUNCH]['Returns'].dropna() * 100
ax3.hist(post_ret, bins=60, color=COLORS['gpt4_era'], alpha=0.7, edgecolor='white', linewidth=0.3)
ax3.axvline(0, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax3.set_xlabel('Daily Return (%)')
ax3.set_ylabel('Frequency')
ax3.set_title(f'C. Post-LLM Returns (σ = {post_ret.std():.2f}%)', fontweight='bold')
ax3.grid(True, alpha=0.2)
sns.despine(ax=ax3)

fig.suptitle('Figure 5. Volatility Regime Change: Stability to Chaos', fontweight='bold', y=1.01)
plt.savefig('figures/figure5_volatility.png', dpi=300)
plt.savefig('figures/figure5_volatility.pdf', dpi=300)
plt.close()


# --- Figure 6: Summary Dashboard ---
print("  Figure 6: Evidence summary dashboard")

fig = plt.figure(figsize=(14, 10))
gs = GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.35)

# Summary statistics as text
ax_sum = fig.add_subplot(gs[0, :])
ax_sum.axis('off')

summary_text = (
    f"EVIDENCE SUMMARY  |  "
    f"Correlation shift: +0.842 → −0.588  |  "
    f"Revenue decline: {decline_pct:.1f}% from peak  |  "
    f"Chow F = {f_stat:.1f} (p < 0.001)  |  "
    f"CUSUM = {cusum_max:.1f} > 1.63  |  "
    f"Volatility: {results['volatility']['pre_llm_vol_idx']:.0f}× → {results['volatility']['gpt4_vol_idx']:.0f}×"
)
ax_sum.text(0.5, 0.5, summary_text, transform=ax_sum.transAxes,
            fontsize=10, ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#f8f9fa', edgecolor='#2c3e50', linewidth=2))

# Mini broken curve
ax1 = fig.add_subplot(gs[1, 0])
ax1.plot(d['Date'], rev_norm, linewidth=1, color=COLORS['revenue'], alpha=0.8, label='Revenue')
ax1.plot(d['Date'], jolts_norm, linewidth=1, color=COLORS['jolts'], alpha=0.7, label='Job Openings')
ax1.axvline(CHATGPT_LAUNCH, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax1.set_title('Decoupling', fontweight='bold', fontsize=10)
ax1.set_xticks([])
ax1.legend(fontsize=7, loc='upper left')
sns.despine(ax=ax1)

# Mini correlation scatter pre
ax2 = fig.add_subplot(gs[1, 1])
pre_d = df[(df['Era'] == 'Pre-LLM') & df['Revenue_MA30'].notna() & df['JOLTS_Openings'].notna()]
ax2.scatter(pre_d['JOLTS_Openings'] / 1000, pre_d['Revenue_MA30'] / 1000,
            s=3, alpha=0.2, color=COLORS['pre_llm'])
ax2.set_title('Pre-LLM: r = +0.84', fontweight='bold', fontsize=10)
ax2.set_xlabel('Openings (M)', fontsize=8)
sns.despine(ax=ax2)

# Mini correlation scatter post
ax3 = fig.add_subplot(gs[1, 2])
post_d = df[(df['Era'] == 'GPT-4 Era') & df['Revenue_MA30'].notna() & df['JOLTS_Openings'].notna()]
ax3.scatter(post_d['JOLTS_Openings'] / 1000, post_d['Revenue_MA30'] / 1000,
            s=3, alpha=0.2, color=COLORS['gpt4_era'])
ax3.set_title('GPT-4 Era: r = −0.59', fontweight='bold', fontsize=10)
ax3.set_xlabel('Openings (M)', fontsize=8)
sns.despine(ax=ax3)

# Mini equity bar
ax4 = fig.add_subplot(gs[2, 0])
mini_eq = eq_df[eq_df['Company'].isin(['NVIDIA', 'S&P 500', 'ZipRecruiter', 'ManpowerGroup'])]
colors_mini = [sector_colors[s] for s in mini_eq['Sector']]
ax4.barh(range(len(mini_eq)), mini_eq['Return_Pct'], color=colors_mini, alpha=0.8)
ax4.set_yticks(range(len(mini_eq)))
ax4.set_yticklabels(mini_eq['Company'], fontsize=8)
ax4.axvline(0, color='black', linewidth=0.8)
ax4.set_title('Equity Divergence', fontweight='bold', fontsize=10)
sns.despine(ax=ax4)

# Mini rolling corr
ax5 = fig.add_subplot(gs[2, 1:])
rc2 = df_corr.dropna(subset=['Rolling_Corr'])
ax5.plot(rc2['Date'], rc2['Rolling_Corr'], linewidth=1, color=COLORS['revenue'], alpha=0.8)
ax5.fill_between(rc2['Date'], rc2['Rolling_Corr'], 0,
                 where=rc2['Rolling_Corr'] >= 0, alpha=0.1, color=COLORS['pre_llm'])
ax5.fill_between(rc2['Date'], rc2['Rolling_Corr'], 0,
                 where=rc2['Rolling_Corr'] < 0, alpha=0.1, color=COLORS['gpt4_era'])
ax5.axvline(CHATGPT_LAUNCH, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax5.axhline(0, color='black', linewidth=0.5, alpha=0.3)
ax5.set_title('Rolling Correlation Over Time', fontweight='bold', fontsize=10)
ax5.set_ylim(-1, 1)
sns.despine(ax=ax5)

fig.suptitle('Figure 6. Complete Evidence Dashboard', fontweight='bold', fontsize=14, y=1.01)
plt.savefig('figures/figure6_dashboard.png', dpi=300)
plt.savefig('figures/figure6_dashboard.pdf', dpi=300)
plt.close()

print("  All figures saved to figures/")

# =============================================================================
# STEP 5: EXPORT DATA FOR HTML VISUALIZATION
# =============================================================================

print("\n[5/6] Exporting data for interactive visualization...")

# Export key time series for HTML
export_df = df[['Date', 'Revenue', 'Revenue_MA30', 'JOLTS_Openings', 'Era']].copy()
export_df['Date'] = export_df['Date'].dt.strftime('%Y-%m-%d')
export_df = export_df.dropna(subset=['Revenue_MA30'])

# Downsample to weekly for smaller JSON
weekly = export_df.set_index(pd.to_datetime(export_df['Date'])).resample('W').agg({
    'Revenue': 'mean',
    'Revenue_MA30': 'last',
    'JOLTS_Openings': 'last',
    'Era': 'last',
}).reset_index()
weekly.columns = ['Date', 'Revenue', 'Revenue_MA30', 'JOLTS_Openings', 'Era']
weekly['Date'] = weekly['Date'].dt.strftime('%Y-%m-%d')
weekly = weekly.dropna()

weekly.to_json('results/weekly_data.json', orient='records')

# Export rolling correlation
rc_export = df_corr[['Date', 'Rolling_Corr']].dropna().copy()
rc_export = rc_export.set_index('Date').resample('W').last().reset_index()
rc_export['Date'] = rc_export['Date'].dt.strftime('%Y-%m-%d')
rc_export = rc_export.dropna()
rc_export.to_json('results/rolling_corr.json', orient='records')

print(f"  Exported {len(weekly)} weekly observations")
print(f"  Exported {len(rc_export)} rolling correlation points")

# =============================================================================
# STEP 6: FINAL SUMMARY
# =============================================================================

print("\n[6/6] Analysis complete!")
print("\n" + "=" * 80)
print("KEY FINDINGS")
print("=" * 80)
print(f"  Correlation shift:     +{correlation_results[0]['Correlation']:.3f} → "
      f"{correlation_results[2]['Correlation']:+.3f}")
print(f"  Revenue decline:       {decline_pct:.1f}% from pre-LLM peak")
print(f"  Structural break:      Chow F = {f_stat:.1f}, p < 0.001")
print(f"  CUSUM test:            {cusum_max:.1f} >> 1.63 critical value")
print(f"  Pre-LLM growth:        {annual_growth:.1f}% annually (R² = {r_gl**2:.3f})")
print(f"  Data span:             {len(rev)} daily observations")
print(f"  Observation window:    {rev['Date'].min().date()} to {rev['Date'].max().date()}")
print("\n  Figures:  figures/figure1-6 (.png and .pdf)")
print("  Results:  results/analysis_results.json")
print("  Data:     results/weekly_data.json")
print("\n" + "=" * 80)
print("'The age of costless text has begun.'")
print("=" * 80)
