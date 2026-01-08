# OpenSkiMap Data Sources and Access

## Overview
OpenSkiMap.org is an open-source project that provides detailed ski trail, lift, and ski area data worldwide. The platform processes and refines data from multiple sources.

## Primary Data Sources

### 1. **OpenStreetMap (OSM)**
- The main data source for geographic information
- Community-contributed data about ski areas, runs, and lifts
- Licensed under Open Data Commons Open Database License (ODbL)
- You can contribute by editing OpenStreetMap directly

### 2. **Skimap.org**
- Additional ski-specific mapping information
- Provides supplementary data to fill gaps in OSM

### 3. **TerrainRGB / Elevation Data**
- Since OpenStreetMap doesn't include granular elevation data
- Merges elevation data from multiple providers
- Used for elevation profiles and terrain visualization

## Available Data Downloads

OpenSkiMap provides **daily-updated datasets** in multiple formats:

### CSV Format (Tabular Data)
Available at `tiles.openskimap.org/csv/`:
- `lifts.csv` - All ski lifts data
- `runs.csv` - All ski runs/trails data (likely)
- `ski_areas.csv` - All ski area boundaries data (likely)

**Best for:** Statistical analysis, spreadsheet analysis, simple data processing

### GeoJSON Format (Spatial Data)
- Full spatial data with all attributes
- Includes geometry information for mapping
- Updates daily

**Best for:** GIS applications, web mapping, spatial analysis

### GeoPackage Format (.gpkg)
- Single file containing all three layers (ski areas, runs, and lifts)
- Can be opened with QGIS and other GIS software

**Best for:** Desktop GIS work, comprehensive analysis

### Mapbox Vector Tiles (.mbtiles)
- Optimized tile format for web mapping
- Used by OpenSkiMap.org frontend

**Best for:** Web applications, interactive maps

## Data Attributes

The datasets include detailed information such as:
- Trail difficulty levels
- Grooming status
- Lighting information
- Elevation profiles
- Lift types and capacities
- Operating status

## API Access

**API Endpoint:** `api.openskimap.org`
- Provides programmatic access to OpenSkiMap data
- Used by the OpenSkiMap.org frontend
- GitHub repo: https://github.com/russellporter/api.openskimap.org

## Processing Your Own Data

You can run the data pipeline yourself:

**Repository:** https://github.com/russellporter/openskidata-processor

This allows you to:
1. Download fresh OSM and Skimap.org data
2. Process it for specific regions
3. Generate custom GeoJSON and tiles
4. Create GeoPackage files

**Output location:** `data/` folder (configurable via `OUTPUT_DIR`)

## Open Source Components

All components are open source on GitHub:

1. **Frontend:** https://github.com/russellporter/openskimap.org
2. **API Server:** https://github.com/russellporter/api.openskimap.org
3. **Data Processor:** https://github.com/russellporter/openskidata-processor
4. **Data Format Spec:** https://github.com/russellporter/openskidata-format

## Important Notes

⚠️ **Data Format Stability:** Data formats are not stable and may change as the project evolves. Plan for potential schema changes.

⚠️ **Server Load:** When downloading data, please be respectful of server resources. The data updates daily, so there's no need for frequent downloads.

⚠️ **Licensing:** All data is released under the Open Data Commons Open Database License (ODbL). Make sure to provide appropriate attribution.

## Example Use Cases

1. **Statistical Analysis:** Download CSV files for spreadsheet analysis
2. **GIS Mapping:** Use GeoJSON or GeoPackage with QGIS
3. **Web Applications:** Access data via API or use vector tiles
4. **Research:** See OpenSkiStats project (https://openskistats.org/) as an example

## Getting Started

### Quick Start for Analysis:
1. Download CSV files from `tiles.openskimap.org/csv/`
2. Import into your analysis tool (Python pandas, R, Excel, etc.)
3. Start analyzing!

### For GIS Work:
1. Download GeoJSON files or GeoPackage
2. Open in QGIS or similar GIS software
3. Combine with other spatial datasets

### For Web Development:
1. Use the API at `api.openskimap.org`
2. Or download vector tiles for offline use
3. Integrate with Mapbox GL or similar mapping libraries

## Related Projects

- **OpenSkiStats** (https://openskistats.org/) - Research project analyzing ski areas using OpenSkiMap data
- **OpenPisteMap** - Alternative visualization of OSM ski data
- **OsmAnd** - Mobile app using OSM ski data

## References

- OpenSkiMap Website: https://openskimap.org/
- OSM Wiki: https://wiki.openstreetmap.org/wiki/OpenSkiMap
- Main GitHub Org: https://github.com/russellporter
