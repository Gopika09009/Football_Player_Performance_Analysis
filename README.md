# FootMetrics — Football Player Performance Analysis

**Beyond the scoreboard.** A local, full-stack football intelligence dashboard built with Flask, Pandas, NumPy and Plotly.js, plus HTML, CSS and JavaScript. The supplied CSV is already bundled, so no separate data upload or API key is needed to start.

## Quick start in VS Code (Windows)

1. Extract the ZIP. Open the extracted `FootMetrics` folder using **File → Open Folder** in VS Code.
2. Open **Terminal → New Terminal**. Run the following commands one at a time:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Using the virtual environment's Python directly avoids PowerShell activation-policy errors. If `py` is unavailable, use `python -m venv .venv` for the first command. Python 3.11–3.13 is recommended. On macOS/Linux use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, then `.venv/bin/python app.py`.

3. Open **http://127.0.0.1:5000** in a browser. Keep the terminal open while using the site. Stop the server with Ctrl+C. If port 5000 is occupied, stop the other local application or change the port in the last line of `app.py`.

Internet access is needed to install Python dependencies initially. After installation, the application uses the bundled CSV and the local Plotly.js package; core charts do not need internet access.

## Features

- Executive dashboard: 8 KPIs and computed key findings.
- Player performance: goals, assists, shots and goal contributions.
- Head-to-head player comparison: select two players from the suggestions (names include IDs), compare totals, per-90 metrics, expected goals and assists, and season trends.
- League and season analytics, position distribution, scatter plot, playing-time distribution and correlation heatmap.
- Shared league, season, club and position filters; searchable, sortable, paginated table; filtered CSV and player summary exports; chart PNG downloads via Plotly toolbar.
- Responsive navigation, light/dark mode, and CSV replacement with validation. Uploading replaces the in-memory working dataset until the server restarts or the original dataset is restored in Dataset Explorer.

## Folder structure

```text
FootMetrics/
├── app.py                 # Flask routes and local server
├── analytics.py           # CSV validation and analytics
├── requirements.txt
├── README.md
├── test_analytics.py
├── templates/index.html   # Single-page workspace
├── static/css/style.css   # Responsive theme
├── static/js/app.js       # Charts, API requests, controls
└── data/football_real_raw_dataset.csv
```

## Data source and methodology

The bundled file is the user-provided Understat-derived player-statistics aggregation, covering 2014/15–2024/25. The original CSV is preserved. Attribution: [Understat](https://understat.com/). Check the original dataset repository's licensing and the provider's terms before redistributing the dataset publicly. No independent row-by-row verification of the third-party aggregation is claimed.

The original file contains 34,815 rows and 23 columns. The dashboard validates required fields and nonnegative finite performance metrics, standardizes column names and selected category labels, and removes exact duplicates from the working copy. It rejects invalid required values rather than silently filling them. Player IDs identify unique players. Multi-club source records are not split; club filters use exact source club labels. Historical totals represent the dataset coverage, not complete career or all-competition statistics. Per-90 metrics use summed minutes and are undefined for zero denominators. League rate is per 90 player-minutes rather than per match. The correlation heatmap uses Pearson correlations. The scatter plot displays a deterministic sample of up to 3,500 records for responsiveness; other aggregates use all filtered observations. Position S is preserved as the source substitute category. Player-name spellings are retained as supplied.

### Baseline results from the bundled dataset

- 34,815 records; 10,541 unique player IDs; 6 leagues; 11 seasons
- 59,714 goals; 41,736 assists; 563,528 shots
- Top goal scorer in dataset coverage: Robert Lewandowski (307)
- Top assist provider: Kevin De Bruyne (138)

## Tests

Run `python -m unittest test_analytics.py` in the configured environment. These tests validate the data processing and expected baseline results, including empty filter responses and invalid CSV rejection.

This is a local portfolio application. It is not configured for public multi-user deployment or user authentication. The server binds to localhost only. Do not expose it publicly without deployment security and upload isolation.
