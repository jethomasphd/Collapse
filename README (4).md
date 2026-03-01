# Replication Repository: "First Evidence of AI-Driven Sector Collapse: The Broken Curve of Recruitment Economics"

## Overview

This repository contains all code, data, and documentation necessary to replicate the findings in our paper documenting the structural break in recruitment economics following ChatGPT's launch on November 30, 2022.

## Repository Structure

```
broken-curve-replication/
│
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── LICENSE                      # MIT License
├── .gitignore                  # Git ignore file
│
├── data/
│   ├── raw/                    # Original data files
│   ├── processed/              # Processed datasets
│   └── README.md              # Data documentation
│
├── code/
│   ├── 01_data_preparation.py     # Data cleaning and merging
│   ├── 02_statistical_tests.py    # Structural break tests
│   ├── 03_correlation_analysis.py # Era-specific correlations
│   ├── 04_counterfactual.py      # Counterfactual modeling
│   ├── 05_visualizations.py      # All figures
│   ├── 06_robustness_checks.py   # Additional analyses
│   └── utils.py                  # Helper functions
│
├── figures/                    # Generated figures
│   ├── figure1_normalized_series.pdf
│   ├── figure2_correlation_structure.pdf
│   ├── figure3_sector_performance.pdf
│   ├── figure4_volatility_regime.pdf
│   ├── figure5_labor_indicators.pdf
│   └── figure6_counterfactual.pdf
│
├── results/                    # Statistical outputs
│   ├── structural_break_tests.csv
│   ├── correlation_by_era.csv
│   ├── counterfactual_metrics.csv
│   └── bradford_hill_criteria.csv
│
└── docs/
    ├── methods_supplement.pdf
    ├── variable_definitions.md
    └── replication_guide.md
```

## Quick Start

### Prerequisites

- Python 3.8+
- R 4.0+ (for structural break tests)
- FRED API key (for labor market data)

### Installation

```bash
# Clone repository
git clone https://github.com/[your-username]/broken-curve-replication.git
cd broken-curve-replication

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Data Access

Due to proprietary restrictions, the recruitment revenue data is provided in anonymized form with normalized values. The original relationships and statistical properties are preserved.

1. **Proprietary data**: Available in `data/processed/revenue_anonymized.csv`
2. **FRED data**: Auto-downloaded with API key
3. **Equity data**: Included in `data/raw/equity_prices.csv`

### Replication Steps

```bash
# Run complete analysis pipeline
python code/01_data_preparation.py
python code/02_statistical_tests.py
python code/03_correlation_analysis.py
python code/04_counterfactual.py
python code/05_visualizations.py
python code/06_robustness_checks.py
```

Or run all at once:
```bash
python run_all.py
```

## Key Findings to Replicate

1. **Correlation Inversion**: +0.842 (pre-LLM) to -0.588 (GPT-4 era)
2. **Revenue Decline**: 45.5% from peak despite elevated job openings
3. **Structural Break Date**: November 30, 2022 (ChatGPT launch)
4. **Cumulative Loss**: $59.1 million in foregone revenue
5. **Volatility Change**: 26-fold increase in volatility index
6. **Sector Divergence**: -48.6% recruitment vs +71.9% S&P 500

## Statistical Methods

- **Structural Break Tests**: Chow test, CUSUM, Bai-Perron
- **Time Series**: ARIMA, interrupted time series
- **Correlation Analysis**: Rolling windows, era-specific estimation
- **Counterfactual**: Log-linear regression, synthetic control
- **Validation**: Cross-sector equity analysis

## Citation

```bibtex
@article{holmes2025broken,
  title={First Evidence of AI-Driven Sector Collapse: The Broken Curve of Recruitment Economics},
  author={[Authors]},
  journal={[Journal]},
  year={2025},
  volume={},
  pages={},
  doi={}
}
```

## License

MIT License - See LICENSE file for details

## Contact

For questions about replication: [your-email]
For data access requests: [data-email]

## Acknowledgments

We thank the Federal Reserve Economic Data (FRED) for labor market indicators and Yahoo Finance for equity price data.

---

*"The age of costless text has begun. The age of costly trust is here."*
