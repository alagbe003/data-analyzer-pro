# Data Analyzer Pro 📊

A professional Python-based data analysis tool designed for quick insights, statistical summaries, and automated visualizations.

## Features

- **Multi-format Support**: Load data from CSV and Excel files.
- **Statistical Summaries**: Get instant insights into your data's shape, types, and missing values.
- **Automated Visualizations**:
  - Correlation Heatmaps
  - Distribution Plots for all numeric features
- **PDF Reporting**: Generate professional PDF reports with summaries and charts.
- **Clean API**: Easy to integrate into existing workflows.

## Installation

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

## Usage

```python
from src.analyzer import DataAnalyzer

# Initialize the analyzer
analyzer = DataAnalyzer('your_data.csv')

# Get summary statistics
summary = analyzer.get_summary()
print(summary)

# Generate visualizations
analyzer.plot_correlation('correlation.png')
analyzer.plot_distributions('output_plots')

# Generate a PDF report
analyzer.generate_pdf_report('my_report.pdf')
```

## Project Structure

```
data-analyzer-pro/
├── src/
│   └── analyzer.py    # Core analysis logic
├── data/              # Sample datasets
├── tests/             # Unit tests
├── README.md          # Documentation
└── requirements.txt   # Dependencies
```

## License

MIT
