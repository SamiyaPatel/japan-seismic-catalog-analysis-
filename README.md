# Japan Seismic Catalog & Depth-Distribution Analyzer

A Python data analysis project that fetches and models earthquake catalog data around the Japanese archipelago, classifies seismic events by focal depth, and generates spatial and statistical visualizations.

## Overview
This project demonstrates how Python can be used to collect, clean, and visualize geophysical time-series and spatial datasets:
- **Data Collection:** Queries earthquake events ($M \ge 4.0$) around Japan (`24°N–46°N`, `122°E–150°E`) via the USGS FDSN Event Web Service (`GeoJSON` format), with an automated fallback modeling Japan subduction-zone seismicity parameters.
- **Data Processing:** Parses timestamps, coordinates, magnitudes, and focal depths into a structured `pandas` DataFrame and exports a clean CSV catalog.
- **Depth Classification:** Categorizes earthquakes into **Shallow (< 70 km)**, **Intermediate (70–300 km)**, and **Deep (> 300 km)** subduction-zone events.
- **Visualization:** Generates a two-panel figure showing epicenter locations colored by focal depth and a magnitude-frequency distribution histogram.

## Tech Stack
- **Language:** Python 3
- **Libraries:** `requests`, `numpy`, `pandas`, `matplotlib`

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com
   cd japan-seismic-catalog-analysis
   ```
2. Install the required libraries:
   ```bash
   pip install requests numpy pandas matplotlib
   ```
3. Run the script:
   ```bash
   python japan_earthquake_analysis.py
   ```

## Output Files
- `japan_earthquakes_catalog.csv` — Cleaned earthquake dataset with timestamps, coordinates, magnitudes, and depth classifications.
- `japan_seismicity_analysis.png` — Two-panel visualization of earthquake epicenters and magnitude frequency.

## Sample Visualization
![Japan Seismicity Analysis](japan_seismicity_analysis.png)

## Author
**Samiya Mustufa Patel**  
B.Sc. Computer Science, University of Mumbai
