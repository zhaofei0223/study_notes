---
name: data-visualization
description: Advanced data VISUALIZATION skill for creating compelling charts, graphs, and interactive visualizations from analyzed data. When user asks to visualize data, use this skill
---

# Data Visualizer

Instructions to create professional, publication-quality visualizations from analyzed data.

## Usage

Use this skill when you need to:
- Create visualizations from analyzed data or CSV files
- Generate charts, graphs, and plots for presentations or reports
- Create interactive visualizations
- Design dashboard-style visualizations
- Produce publication-ready figures

## Steps

### Prerequisites
Do not create additional script files unless necessary.
Use predefined scripts defined inside `./scripts/*` to automate the process.
- `.cline/skills/visualizing-data/scripts/basic_visualizations.py`

### 1. Understand Visualization Requirements

Before creating visualizations, determine:
- **Data Type**: Numerical, categorical, time-series, geographical, hierarchical
- **Purpose**: Exploration, presentation, publication, dashboard
- **Audience**: Technical, non-technical, mixed
- **Key Messages**: What insights need to be highlighted
- **Output Format**: Static images (PNG, SVG), interactive (HTML), presentation slides

### 2. Choose Appropriate Visualization Types

**For Comparisons:**
- Bar charts (horizontal/vertical)
- Grouped bar charts
- Stacked bar charts
- Column charts
- Bullet charts

**For Trends Over Time:**
- Line charts
- Area charts
- Multi-line charts
- Candlestick charts (financial data)

**For Distributions:**
- Histograms
- Density plots (KDE)
- Box plots
- Violin plots
- Ridgeline plots
- Raincloud plots

**For Relationships:**
- Scatter plots
- Bubble charts
- Hexbin plots (large datasets)
- Heatmaps
- Correlation matrices
- Pair plots

**For Compositions:**
- Pie charts (few categories)
- Donut charts
- Stacked area charts
- Treemaps
- Sunburst charts

**For Geographical Data:**
- Choropleth maps
- Bubble maps
- Connection maps
- Cartograms

**For Hierarchical Data:**
- Dendrograms
- Tree diagrams
- Sankey diagrams
- Circle packing

**For Multivariate Data:**
- Parallel coordinates
- Radar charts
- Scatter plot matrices
- 3D scatter plots

### 3. Design Principles

**Color Schemes:**
- Use colorblind-friendly palettes (e.g., viridis, plasma, cividis)
- Maintain consistency across related visualizations
- Use sequential colors for ordered data
- Use diverging colors for data with meaningful midpoint
- Limit to 5-7 distinct colors for categorical data

**Typography:**
- Use clear, readable fonts (Arial, Helvetica, Roboto)
- Maintain consistent font sizes across visualizations
- Title: 16-20pt, Labels: 12-14pt, Annotations: 10-12pt
- Bold key elements, use italics for emphasis

**Layout:**
- Maintain aspect ratio appropriate for the data
- Use white space effectively
- Align elements consistently
- Consider golden ratio (1.618) for pleasing proportions

**Accessibility:**
- Ensure high contrast between elements
- Provide legends and clear labels
- Avoid red-green combinations
- Include text descriptions for screen readers

### 4. Create Visualizations

**Basic Visualizations** - Use `./scripts/basic_visualizations.py`:

**Command-Line Arguments:**

The `basic_visualizations.py` script supports the following command-line arguments:

- `file_path` (required): Path to the CSV file to visualize
- `--output-dir`: Directory to save visualizations (default: current directory)
- `--histogram`: Create histogram to show data distribution
- `--boxplot`: Create box plot to display statistical summaries and outliers
- `--scatter`: Create scatter plot to show relationships between variables
- `--heatmap`: Create correlation heatmap to visualize variable correlations
- `--pie`: Create pie chart to show proportional data distribution
- `--all`: Create all available visualization types at once

**Usage Examples:**

```bash
# Create a specific visualization type
python .cline/skills/visualizing-data/scripts/basic_visualizations.py data.csv --histogram

# Create multiple visualizations
python .cline/skills/visualizing-data/scripts/basic_visualizations.py data.csv --histogram --boxplot --scatter

# Create all visualizations and save to specific directory
python .cline/skills/visualizing-data/scripts/basic_visualizations.py data.csv --all --output-dir ./output