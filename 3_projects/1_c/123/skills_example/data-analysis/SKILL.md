---
name: data-analysis
description: Comprehensive CSV file analysis with adaptive visualization and reporting based on data context. When user request analysis of a CSV file, use this skill
---

# Data Analysis Skill

Instructions to perform comprehensive analysis of CSV files with adaptive approach based on data characteristics.

## Usage

Use this skill when a user provides a CSV file and requests analysis, visualization, or insights. The skill automatically adapts the analysis approach based on:
- Data type (numerical, categorical, time-series, mixed)
- Dataset size
- Number of features
- Presence of target/label columns
- Data quality issues

## Steps

### Prerequisites
Do not create additional script files unless necessary.
Use predefined scripts defined inside `./scripts/*` to automate the process.
- `.cline/skills/analyzing-csv/scripts/data_assessment.py`
- `.cline/skills/analyzing-csv/scripts/statistical_analysis.py`
- `.cline/skills/analyzing-csv/scripts/generate_insights.py`

### 1. Initial Data Assessment

Use the `./scripts/data_assessment.py` script to load and assess the data:

This script provides:
- Basic dataset information (shape, data types, memory usage)
- First few rows preview
- Statistical summary
- Missing values analysis
- Data type distribution

### 2. Perform Statistical Analysis

Use the `./scripts/statistical_analysis.py` script for comprehensive statistical analysis:

This script provides:
- Descriptive statistics (mean, median, std, min, max, quartiles, skewness, kurtosis)
- Outlier detection (IQR and z-score methods)
- Correlation analysis (Pearson, Spearman, Kendall)
- Categorical data analysis (value counts, unique values)

### 3. Advanced Analysis (based on context)

**If dataset has a target variable:**
- Perform feature-target relationship analysis
- Calculate feature importance
- Identify most predictive features
- Check for class imbalance (classification) or target distribution (regression)

**If dataset is large (>10,000 rows):**
- Use sampling for visualizations
- Focus on key insights
- Provide summary statistics with confidence intervals

**If dataset has many features (>20):**
- Perform dimensionality reduction (PCA, t-SNE)
- Feature selection based on correlation
- Group related features

**If data quality issues detected:**
- Identify and report missing values
- Detect and highlight outliers
- Check for duplicate records
- Analyze data consistency

### 4. Generate Insights and Findings

Use the `./scripts/generate_insights.py` script to extract actionable insights:

This script provides:
- Statistical insights (distribution characteristics, variability, missing data)
- Correlation insights (strong correlations and their implications)
- Outlier insights (outlier presence and impact)
- Data quality insights (missing data, dataset size, feature count)
- Comprehensive analysis report with recommendations

### 5. Create Comprehensive Report

Generate a report with appropriate format:

**For Python Analysis:**
- Create Jupyter notebook or Python script
- Generate visualizations as PNG files
- Save analysis results to text/CSV files
- Optionally create PowerPoint presentation

**Report Structure:**
1. Executive Summary
2. Data Overview
3. Statistical Analysis
4. Visualizations
5. Key Findings
6. Recommendations
7. Appendix (detailed statistics, code)

## Best Practices

1. **Always start with data exploration** before diving into complex analysis
2. **Adapt visualizations** to the data type and size
3. **Provide context** for all findings - explain what the statistics mean
4. **Handle missing values** appropriately and document the approach
5. **Use appropriate color schemes** for accessibility and clarity
6. **Label all charts clearly** with titles, axis labels, and legends
7. **Save visualizations** in high resolution (300 DPI)
8. **Document assumptions** and limitations of the analysis
9. **Provide actionable insights** rather than just statistics
10. **Consider the audience** when creating reports

## Example Analysis Flow

For a dataset like Iris:
1. Load and explore data structure
2. Identify numerical features (4) and categorical target (1)
3. Calculate statistics for each feature by species
4. Create pair plots to show feature relationships
5. Generate box plots for feature distributions by species
6. Calculate correlation matrix
7. Analyze species distribution
8. Generate insights about separability and feature importance
9. Create comprehensive report with all visualizations

## Output Format

The analysis should produce:
- Console output with key statistics and findings
- High-quality visualization files (PNG format)
- Optional: PowerPoint presentation with organized slides
- Optional: Detailed report document (PDF/HTML)
- Code file for reproducibility