#!/usr/bin/env python3
"""
OpenSkiMap Data Analysis Example

This script demonstrates how to download and analyze OpenSkiMap data.
It shows basic statistics and examples of what you can do with the data.
"""

import pandas as pd
import requests
from io import StringIO

# URLs for OpenSkiMap CSV data
URLS = {
    'lifts': 'https://tiles.openskimap.org/csv/lifts.csv',
    'runs': 'https://tiles.openskimap.org/csv/runs.csv',
    'ski_areas': 'https://tiles.openskimap.org/csv/ski_areas.csv'
}

def download_data(data_type='lifts'):
    """Download OpenSkiMap data and return as DataFrame"""
    print(f"Downloading {data_type} data...")
    try:
        response = requests.get(URLS[data_type])
        response.raise_for_status()
        df = pd.read_csv(StringIO(response.text))
        print(f"Successfully downloaded {len(df)} {data_type} records")
        return df
    except Exception as e:
        print(f"Error downloading {data_type}: {e}")
        return None

def analyze_lifts(df):
    """Analyze lift data"""
    print("\n=== LIFT ANALYSIS ===")
    print(f"Total lifts worldwide: {len(df)}")

    if 'type' in df.columns:
        print("\nLift types distribution:")
        print(df['type'].value_counts().head(10))

    if 'occupancy' in df.columns:
        print(f"\nAverage lift capacity: {df['occupancy'].mean():.0f}")

    if 'name' in df.columns:
        print(f"\nLifts with names: {df['name'].notna().sum()}")

def analyze_runs(df):
    """Analyze ski run data"""
    print("\n=== SKI RUN ANALYSIS ===")
    print(f"Total ski runs worldwide: {len(df)}")

    if 'difficulty' in df.columns:
        print("\nDifficulty distribution:")
        print(df['difficulty'].value_counts())

    if 'grooming' in df.columns:
        print("\nGrooming status:")
        print(df['grooming'].value_counts())

    if 'lit' in df.columns:
        lit_runs = df['lit'].sum() if df['lit'].dtype == 'bool' else df[df['lit'] == 'yes'].shape[0]
        print(f"\nLit runs (night skiing): {lit_runs}")

def analyze_ski_areas(df):
    """Analyze ski area data"""
    print("\n=== SKI AREA ANALYSIS ===")
    print(f"Total ski areas worldwide: {len(df)}")

    if 'name' in df.columns:
        print(f"\nNamed ski areas: {df['name'].notna().sum()}")

    if 'status' in df.columns:
        print("\nOperating status:")
        print(df['status'].value_counts())

def main():
    """Main analysis function"""
    print("OpenSkiMap Data Analysis")
    print("=" * 50)
    print("\nThis will download and analyze OpenSkiMap data.")
    print("Data source: https://openskimap.org/")
    print("Data updates daily from OpenStreetMap and Skimap.org")
    print("=" * 50)

    # Download and analyze lifts
    lifts_df = download_data('lifts')
    if lifts_df is not None:
        print(f"\nColumns available: {list(lifts_df.columns)}")
        analyze_lifts(lifts_df)

        # Save to CSV
        lifts_df.to_csv('lifts_analysis.csv', index=False)
        print("\nData saved to: lifts_analysis.csv")

    # You can uncomment these to analyze runs and ski areas too
    # runs_df = download_data('runs')
    # if runs_df is not None:
    #     analyze_runs(runs_df)

    # ski_areas_df = download_data('ski_areas')
    # if ski_areas_df is not None:
    #     analyze_ski_areas(ski_areas_df)

    print("\n" + "=" * 50)
    print("Analysis complete!")
    print("\nTo extend this analysis, you can:")
    print("  - Filter by country or region")
    print("  - Calculate statistics per ski area")
    print("  - Visualize difficulty distributions")
    print("  - Analyze vertical drop and run lengths")
    print("  - Map the data with geopandas")

if __name__ == "__main__":
    main()
