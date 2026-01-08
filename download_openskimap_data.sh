#!/bin/bash

# OpenSkiMap Data Download Script
# Downloads the latest ski area, run, and lift data from OpenSkiMap

set -e

# Create data directory if it doesn't exist
mkdir -p openskimap_data

echo "Downloading OpenSkiMap data..."
echo "================================"

# Base URL for CSV files
BASE_URL="https://tiles.openskimap.org/csv"

# Download lifts data
echo "Downloading lifts data..."
curl -L "${BASE_URL}/lifts.csv" -o openskimap_data/lifts.csv

# Download runs data
echo "Downloading runs data..."
curl -L "${BASE_URL}/runs.csv" -o openskimap_data/runs.csv

# Download ski areas data
echo "Downloading ski areas data..."
curl -L "${BASE_URL}/ski_areas.csv" -o openskimap_data/ski_areas.csv

echo ""
echo "Download complete!"
echo "================================"
echo "Files saved to: openskimap_data/"
echo ""
echo "File sizes:"
ls -lh openskimap_data/

echo ""
echo "Preview of lifts data:"
head -5 openskimap_data/lifts.csv

echo ""
echo "To analyze the data, you can use:"
echo "  - Python: import pandas as pd; df = pd.read_csv('openskimap_data/lifts.csv')"
echo "  - R: read.csv('openskimap_data/lifts.csv')"
echo "  - Excel: Open the CSV files directly"
