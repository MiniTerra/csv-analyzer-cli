# CSV Analyzer CLI

A command-line tool for analyzing CSV files.

## Features

- Detects numeric columns
- Calculates:
  - Average
  - Minimum
  - Maximum
  - Median
- Column filtering
- Optional text report output
- Optional JSON export
- Automatic delimiter detection

## Usage

Basic usage:

python csv_analyzer.py data.csv

Analyze specific column:

python csv_analyzer.py data.csv --column age

Save report to file:

python csv_analyzer.py data.csv --output report.txt

Export JSON:

python csv_analyzer.py data.csv --json

## Technologies Used

- Python
- argparse
- csv module
- statistics module
- JSON handling
