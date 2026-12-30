"""
Generate Insights Script for CSV Analysis
Extract and present actionable insights from analysis results
"""

import pandas as pd
import numpy as np
import os


def generate_statistical_insights(stats_df):
    """
    Generate insights from statistical analysis
    
    Parameters:
    -----------
    stats_df : pandas.DataFrame
        Statistical summary dataframe
    
    Returns:
    --------
    insights : list
        List of statistical insights
    """
    insights = []
    
    for _, row in stats_df.iterrows():
        col = row['Column']
        
        # Distribution insights
        if row['Skewness'] > 1:
            insights.append(f"{col}: Highly right-skewed distribution (skewness={row['Skewness']:.2f})")
        elif row['Skewness'] < -1:
            insights.append(f"{col}: Highly left-skewed distribution (skewness={row['Skewness']:.2f})")
        
        if row['Kurtosis'] > 3:
            insights.append(f"{col}: Heavy-tailed distribution with potential outliers (kurtosis={row['Kurtosis']:.2f})")
        
        # Missing data insights
        if row['Missing'] > 0:
            missing_pct = (row['Missing'] / row['Count']) * 100
            if missing_pct > 10:
                insights.append(f"{col}: High missing data rate ({missing_pct:.1f}%) - requires attention")
            else:
                insights.append(f"{col}: Some missing data ({missing_pct:.1f}%)")
        
        # Variability insights
        cv = row['Std'] / row['Mean'] if row['Mean'] != 0 else 0
        if cv > 0.5:
            insights.append(f"{col}: High variability (CV={cv:.2f})")
        elif cv < 0.1:
            insights.append(f"{col}: Low variability (CV={cv:.2f})")
    
    return insights


def generate_correlation_insights(corr_matrix, threshold=0.7):
    """
    Generate insights from correlation analysis
    
    Parameters:
    -----------
    corr_matrix : pandas.DataFrame
        Correlation matrix
    threshold : float
        Threshold for strong correlation
    
    Returns:
    --------
    insights : list
        List of correlation insights
    """
    insights = []
    
    for i in range(len(corr_matrix.columns)):
        for j in range(i+1, len(corr_matrix.columns)):
            corr_value = corr_matrix.iloc[i, j]
            
            if abs(corr_value) > threshold:
                var1 = corr_matrix.columns[i]
                var2 = corr_matrix.columns[j]
                
                if corr_value > 0:
                    insights.append(f"Strong positive correlation between {var1} and {var2} (r={corr_value:.3f})")
                else:
                    insights.append(f"Strong negative correlation between {var1} and {var2} (r={corr_value:.3f})")
    
    if not insights:
        insights.append("No strong correlations detected among variables")
    
    return insights


def generate_outlier_insights(outliers, threshold_pct=5):
    """
    Generate insights from outlier analysis
    
    Parameters:
    -----------
    outliers : dict
        Dictionary containing outlier information
    threshold_pct : float
        Threshold percentage for significant outlier presence
    
    Returns:
    --------
    insights : list
        List of outlier insights
    """
    insights = []
    
    for col, outlier_info in outliers.items():
        outlier_pct = outlier_info['outlier_percentage']
        
        if outlier_pct > threshold_pct:
            insights.append(f"{col}: Significant outlier presence ({outlier_pct:.1f}%) - may affect analysis")
        elif outlier_pct > 0:
            insights.append(f"{col}: Some outliers detected ({outlier_pct:.1f}%)")
    
    if not insights:
        insights.append("No significant outliers detected in the dataset")
    
    return insights


def generate_data_quality_insights(df, characteristics):
    """
    Generate insights about data quality
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    characteristics : dict
        Data characteristics dictionary
    
    Returns:
    --------
    insights : list
        List of data quality insights
    """
    insights = []
    
    # Missing data
    total_missing = df.isnull().sum().sum()
    total_cells = len(df) * len(df.columns)
    missing_pct = (total_missing / total_cells) * 100
    
    if missing_pct > 20:
        insights.append(f"High missing data rate ({missing_pct:.1f}%) - data quality concern")
    elif missing_pct > 5:
        insights.append(f"Moderate missing data rate ({missing_pct:.1f}%) - requires handling")
    elif missing_pct > 0:
        insights.append(f"Low missing data rate ({missing_pct:.1f}%) - generally acceptable")
    else:
        insights.append("No missing data - excellent data quality")
    
    # Dataset size
    if characteristics['total_rows'] < 100:
        insights.append(f"Small dataset ({characteristics['total_rows']} rows) - limited statistical power")
    elif characteristics['total_rows'] < 1000:
        insights.append(f"Medium dataset ({characteristics['total_rows']} rows) - suitable for most analyses")
    else:
        insights.append(f"Large dataset ({characteristics['total_rows']} rows) - good statistical power")
    
    # Feature count
    if characteristics['total_columns'] > 50:
        insights.append(f"High-dimensional data ({characteristics['total_columns']} features) - consider dimensionality reduction")
    
    # Data types
    if len(characteristics['categorical_columns']) > 0:
        insights.append(f"Contains {len(characteristics['categorical_columns'])} categorical features")
    
    return insights


def generate_comprehensive_report(df, characteristics, stats_df, categorical_stats, outliers, corr_matrix, output_dir=None):
    """
    Generate a comprehensive analysis report
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe analyzed
    characteristics : dict
        Data characteristics
    stats_df : pandas.DataFrame
        Statistical summary
    categorical_stats : dict
        Categorical statistics
    outliers : dict
        Outlier information
    corr_matrix : pandas.DataFrame
        Correlation matrix
    output_dir : str
        Directory to save analysis results (default: analyzed_results)
    
    Returns:
    --------
    report : str
        Comprehensive analysis report
    """
    report_lines = []
    
    report_lines.append("=" * 80)
    report_lines.append("COMPREHENSIVE DATA ANALYSIS REPORT")
    report_lines.append("=" * 80)
    
    # Data Overview
    report_lines.append("\n" + "=" * 80)
    report_lines.append("DATA OVERVIEW")
    report_lines.append("=" * 80)
    report_lines.append(f"Total samples: {characteristics['total_rows']}")
    report_lines.append(f"Total features: {characteristics['total_columns']}")
    report_lines.append(f"Numerical features: {len(characteristics['numerical_columns'])}")
    report_lines.append(f"Categorical features: {len(characteristics['categorical_columns'])}")
    report_lines.append(f"Memory usage: {characteristics['memory_usage']:.2f} MB")
    
    # Data Quality Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("DATA QUALITY INSIGHTS")
    report_lines.append("=" * 80)
    quality_insights = generate_data_quality_insights(df, characteristics)
    for insight in quality_insights:
        report_lines.append(f"? {insight}")
    
    # Statistical Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("STATISTICAL INSIGHTS")
    report_lines.append("=" * 80)
    stat_insights = generate_statistical_insights(stats_df)
    for insight in stat_insights:
        report_lines.append(f"? {insight}")
    
    # Correlation Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("CORRELATION INSIGHTS")
    report_lines.append("=" * 80)
    corr_insights = generate_correlation_insights(corr_matrix)
    for insight in corr_insights:
        report_lines.append(f"? {insight}")
    
    # Outlier Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("OUTLIER INSIGHTS")
    report_lines.append("=" * 80)
    outlier_insights = generate_outlier_insights(outliers)
    for insight in outlier_insights:
        report_lines.append(f"? {insight}")
    
    # Categorical Insights
    if categorical_stats:
        report_lines.append("\n" + "=" * 80)
        report_lines.append("CATEGORICAL DATA INSIGHTS")
        report_lines.append("=" * 80)
        
        for col, stats in categorical_stats.items():
            report_lines.append(f"\n{col}:")
            report_lines.append(f"  ? Unique values: {stats['unique_values']}")
            report_lines.append(f"  ? Most common: {stats['most_common']} ({stats['most_common_count']} occurrences)")
            if stats['unique_values'] > 10:
                report_lines.append(f"  ? High cardinality - consider encoding strategies")
    
    # Recommendations
    report_lines.append("\n" + "=" * 80)
    report_lines.append("RECOMMENDATIONS")
    report_lines.append("=" * 80)
    
    if total_missing := df.isnull().sum().sum() > 0:
        report_lines.append("? Handle missing data using appropriate imputation methods")
    if any(outlier_info['outlier_percentage'] > 5 for outlier_info in outliers.values()):
        report_lines.append("? Investigate and handle outliers appropriately")
    if len(characteristics['numerical_columns']) > 20:
        report_lines.append("? Consider feature selection or dimensionality reduction")
    report_lines.append("? Create visualizations to better understand data distributions")
    report_lines.append("? Perform domain-specific analysis based on business context")
    
    report_lines.append("\n" + "=" * 80)
    report_lines.append("END OF REPORT")
    report_lines.append("=" * 80)
    
    return "\n".join(report_lines)


def save_insights_to_files(df, characteristics, stats_df, categorical_stats, outliers, corr_matrix, output_dir=None):
    """
    Save all insights to a single comprehensive file
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe analyzed
    characteristics : dict
        Data characteristics
    stats_df : pandas.DataFrame
        Statistical summary
    categorical_stats : dict
        Categorical statistics
    outliers : dict
        Outlier information
    corr_matrix : pandas.DataFrame
        Correlation matrix
    output_dir : str
        Directory to save analysis results (default: analyzed_results in project root)
    """
    # Set default output directory to analyzed_results in project root
    if output_dir is None:
        output_dir = os.path.join(os.getcwd(), 'analyzed_results')
        output_dir = os.path.join(os.path.dirname(os.path.abspath(df.iloc[0].name if hasattr(df.iloc[0], 'name') else '')), 'analyzed_results')
        # If that doesn't work, use current working directory
        if not os.path.exists(os.path.dirname(output_dir)):
            output_dir = os.path.join(os.getcwd(), 'analyzed_results')
    # Generate comprehensive report with all details
    report_lines = []
    
    report_lines.append("=" * 80)
    report_lines.append("COMPREHENSIVE DATA ANALYSIS REPORT")
    report_lines.append("=" * 80)
    
    # Data Overview
    report_lines.append("\n" + "=" * 80)
    report_lines.append("DATA OVERVIEW")
    report_lines.append("=" * 80)
    report_lines.append(f"Total samples: {characteristics['total_rows']}")
    report_lines.append(f"Total features: {characteristics['total_columns']}")
    report_lines.append(f"Numerical features: {len(characteristics['numerical_columns'])}")
    report_lines.append(f"Categorical features: {len(characteristics['categorical_columns'])}")
    report_lines.append(f"Memory usage: {characteristics['memory_usage']:.2f} MB")
    
    # Data Characteristics
    report_lines.append("\n" + "=" * 80)
    report_lines.append("DATA CHARACTERISTICS")
    report_lines.append("=" * 80)
    report_lines.append(f"Numerical columns: {', '.join(characteristics['numerical_columns'])}")
    report_lines.append(f"Categorical columns: {', '.join(characteristics['categorical_columns'])}")
    
    # Statistical Summary
    report_lines.append("\n" + "=" * 80)
    report_lines.append("STATISTICAL SUMMARY")
    report_lines.append("=" * 80)
    report_lines.append(stats_df.to_string(index=False))
    
    # Data Quality Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("DATA QUALITY INSIGHTS")
    report_lines.append("=" * 80)
    quality_insights = generate_data_quality_insights(df, characteristics)
    for insight in quality_insights:
        report_lines.append(f"? {insight}")
    
    # Statistical Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("STATISTICAL INSIGHTS")
    report_lines.append("=" * 80)
    stat_insights = generate_statistical_insights(stats_df)
    for insight in stat_insights:
        report_lines.append(f"? {insight}")
    
    # Correlation Matrix
    report_lines.append("\n" + "=" * 80)
    report_lines.append("CORRELATION MATRIX")
    report_lines.append("=" * 80)
    report_lines.append(corr_matrix.to_string())
    
    # Correlation Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("CORRELATION INSIGHTS")
    report_lines.append("=" * 80)
    corr_insights = generate_correlation_insights(corr_matrix)
    for insight in corr_insights:
        report_lines.append(f"? {insight}")
    
    # Outlier Analysis
    report_lines.append("\n" + "=" * 80)
    report_lines.append("OUTLIER ANALYSIS")
    report_lines.append("=" * 80)
    for col, outlier_info in outliers.items():
        report_lines.append(f"\n{col}:")
        report_lines.append(f"  Outliers detected: {outlier_info['outlier_count']} ({outlier_info['outlier_percentage']:.2f}%)")
        report_lines.append(f"  Bounds: [{outlier_info['lower_bound']:.2f}, {outlier_info['upper_bound']:.2f}]")
    
    # Outlier Insights
    report_lines.append("\n" + "=" * 80)
    report_lines.append("OUTLIER INSIGHTS")
    report_lines.append("=" * 80)
    outlier_insights = generate_outlier_insights(outliers)
    for insight in outlier_insights:
        report_lines.append(f"? {insight}")
    
    # Categorical Data Analysis
    if categorical_stats:
        report_lines.append("\n" + "=" * 80)
        report_lines.append("CATEGORICAL DATA ANALYSIS")
        report_lines.append("=" * 80)
        
        for col, stats in categorical_stats.items():
            report_lines.append(f"\n{col}:")
            report_lines.append(f"  Unique values: {stats['unique_values']}")
            report_lines.append(f"  Missing values: {stats['missing_values']}")
            report_lines.append(f"  Most common: {stats['most_common']} ({stats['most_common_count']} occurrences)")
            report_lines.append(f"\n  Value distribution:")
            for value, count in stats['value_counts'].items():
                report_lines.append(f"    {value}: {count}")
    
    # Recommendations
    report_lines.append("\n" + "=" * 80)
    report_lines.append("RECOMMENDATIONS")
    report_lines.append("=" * 80)
    
    if total_missing := df.isnull().sum().sum() > 0:
        report_lines.append("? Handle missing data using appropriate imputation methods")
    if any(outlier_info['outlier_percentage'] > 5 for outlier_info in outliers.values()):
        report_lines.append("? Investigate and handle outliers appropriately")
    if len(characteristics['numerical_columns']) > 20:
        report_lines.append("? Consider feature selection or dimensionality reduction")
    report_lines.append("? Create visualizations to better understand data distributions")
    report_lines.append("? Perform domain-specific analysis based on business context")
    
    report_lines.append("\n" + "=" * 80)
    report_lines.append("END OF REPORT")
    report_lines.append("=" * 80)
    
    # Save to single file
    report = "\n".join(report_lines)
    report_path = os.path.join(output_dir, 'comprehensive_analysis_report.txt')
    with open(report_path, 'w') as f:
        f.write(report)
    print(f"Comprehensive analysis report saved to {report_path}")


if __name__ == "__main__":
    import argparse
    import sys
    sys.path.append('..')
    from data_assessment import load_and_assess_data, analyze_data_characteristics
    from statistical_analysis import analyze_numerical_data, analyze_categorical_data, detect_outliers, analyze_correlations
    
    parser = argparse.ArgumentParser(description='Generate comprehensive insights from CSV data analysis')
    parser.add_argument('file_path', type=str, help='Path to the CSV file')
    parser.add_argument('--output-dir', type=str, default='analyzed_results',
                       help='Directory to save analysis results (default: analyzed_results)')
    parser.add_argument('--output', type=str, default='analysis_report.txt',
                       help='Path to save the analysis report (default: analysis_report.txt)')
    parser.add_argument('--save-files', action='store_true',
                       help='Save individual result files in addition to comprehensive report')
    
    args = parser.parse_args()
    
    df = load_and_assess_data(args.file_path, args.output_dir, save_files=args.save_files)
    characteristics = analyze_data_characteristics(df, args.output_dir, save_files=args.save_files)
    
    # Perform analysis
    stats_df = analyze_numerical_data(df, output_dir=args.output_dir, save_files=args.save_files)
    categorical_stats = analyze_categorical_data(df, output_dir=args.output_dir, save_files=args.save_files)
    outliers = detect_outliers(df, output_dir=args.output_dir, save_files=args.save_files)
    corr_matrix = analyze_correlations(df, output_dir=args.output_dir, save_files=args.save_files)
    
    # Generate and save insights
    save_insights_to_files(df, characteristics, stats_df, categorical_stats, outliers, corr_matrix, args.output_dir)
    
    # Generate report
    report = generate_comprehensive_report(df, characteristics, stats_df, categorical_stats, outliers, corr_matrix, args.output_dir)
    print(report)
    
    # Save report to file (legacy support)
    with open(args.output, 'w') as f:
        f.write(report)
    print(f"\nReport saved to {args.output}")