# FV-SEC001 - Software Engineer Challenge

Ad Performance Aggregator CLI application.

## Project Structure

```txt
.
├── aggregator.py
├── src/
│   ├── processor.py
│   ├── metrics.py
│   ├── writer.py
│   └── exceptions.py
│
├── tests/
│   ├── test_processor.py
│   ├── test_metrics.py
│   └── sample.csv
│
├── results/
│   ├── top10_ctr.csv
│   └── top10_cpa.csv
│
├── requirements.txt
├── README.md
├── PROMPTS.md
├── Dockerfile
└── .gitignore
```

## Requirements

- Python 3.13+
- pip

## Setup

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python aggregator.py --input ad_data.csv --output results/
```

Example output:

```txt
Processing CSV...
Processed 1,000,000 rows...
Finished reading 26,843,544 rows
Campaigns found: 50
PROCESS COMPLETED
```

Generated files:

```txt
results/top10_ctr.csv
results/top10_cpa.csv
```

## Testing

Run unit tests:

```bash
pytest -v
```

Expected:

```txt
4 passed
```

### Python Standard Library

- `csv` — streaming CSV processing
- `logging` — progress and execution logs
- `pathlib` — file path handling
- `argparse` — CLI argument parsing
- `collections.defaultdict` — efficient aggregation

### External Dependencies

- `pytest` — unit testing
- `psutil` — memory usage measurement (optional)

## Performance

Dataset size:

```txt
~995 MB
```

Measured runtime:

```txt

Finished reading 26,843,544 rows
CSV processing completed in 38.81s
Total execution time: 38.81s
Peak memory usage: 20.18 MB
```

Memory optimization approach:

- Streaming CSV processing
- No full file loading
- Aggregation using dictionary
- Constant memory footprint

## Error Handling

The application handles:

- Missing input files
- Malformed CSV rows
- Invalid numeric values

##  Docker
Build:

```bash
docker build -t ad-aggregator .
```

Run:

```bash
docker run ad-aggregator
```

### Memory Optimization

The application processes the CSV file using a streaming approach (`csv.reader`) instead of loading the entire dataset into memory.

Only aggregated campaign statistics are stored in memory, which keeps memory usage low and proportional to the number of unique campaigns rather than total row count.

The current implementation works efficiently for datasets with a manageable number of campaigns. Since memory complexity is `O(k)` (where `k` is the number of unique campaigns), very high campaign cardinality could increase memory usage.

For larger-scale scenarios with many unique campaigns, chunked aggregation and disk-backed storage (e.g., SQLite) could be used to keep memory usage manageable.
