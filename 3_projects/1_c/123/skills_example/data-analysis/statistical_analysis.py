"""
Statistical Analysis Script for CSV Analysis
Perform statistical analysis based on data characteristics
"""

import pandas as pd
import numpy as np
from scipy import stats
import os


def analyze_numerical_data(df, columns=None, output_dir=None, save_files=False):
    """
    Perform statistical analysis on numerical columns
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    columns : list, optional
        List of numerical columns to analyze. If None, analyzes all numerical columns.
    output_dir : str
        Directory to save analysis results (default: analyzed_results)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    stats_df : pandas.DataFrame
        DataFrame containing statistical summary
    """
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    stats_data = []
    for col in columns:
        col_data = df[col].dropna()
        
        stats_dict = {
            'Column': col,
            'Count': len(col_data),
            'Mean': col_data.mean(),
            'Median': col_data.median(),
            'Std': col_data.std(),
            'Min': col_data.min(),
            '25%': col_data.quantile(0.25),
            '50%': col_data.quantile(0.50),
            '75%': col_data.quantile(0.75),
            'Max': col_data.max(),
            'Skewness': stats.skew(col_data),
            'Kurtosis': stats.kurtosis(col_data),
            'Missing': df[col].isnull().sum()
        }
        stats_data.append(stats_dict)
    
    stats_df = pd.DataFrame(stats_data)
    
    print("\n" + "=" * 80)
    print("NUMERICAL DATA STATISTICAL SUMMARY")
    print("=" * 80)
    print(stats_df.to_string(index=False))
    
    # Save results to file only if requested
    if save_files:
        stats_df.to_csv(os.path.join(output_dir, 'numerical_statistics.csv'), index=False)
        print(f"\nNumerical statistics saved to {output_dir}/numerical_statistics.csv")
    
    return stats_df


def analyze_categorical_data(df, columns=None, output_dir=None, save_files=False):
    """
    Perform analysis on categorical columns
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    columns : list, optional
        List of categorical columns to analyze. If None, analyzes all categorical columns.
    output_dir : str
        Directory to save analysis results (default: analyzed_results)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    categorical_stats : dict
        Dictionary containing categorical statistics for each column
    """
    if columns is None:
        columns = df.select_dtypes(include=['object']).columns.tolist()
    
    categorical_stats = {}
    
    for col in columns:
        value_counts = df[col].value_counts()
        unique_count = df[col].nunique()
        missing_count = df[col].isnull().sum()
        
        stats = {
            'unique_values': unique_count,
            'missing_values': missing_count,
            'value_counts': value_counts,
            'most_common': value_counts.index[0] if len(value_counts) > 0 else None,
            'most_common_count': value_counts.iloc[0] if len(value_counts) > 0 else 0
        }
        
        categorical_stats[col] = stats
        
        print("\n" + "=" * 80)
        print(f"CATEGORICAL ANALYSIS: {col}")
        print("=" * 80)
        print(f"Unique values: {unique_count}")
        print(f"Missing values: {missing_count}")
        print(f"Most common: {stats['most_common']} ({stats['most_common_count']} occurrences)")
        print("\nValue distribution:")
        print(value_counts)
        
        # Save value counts to file only if requested
        if save_files:
            value_counts.to_csv(os.path.join(output_dir, f'categorical_{col}_value_counts.csv'))
    
    # Save summary to file only if requested
    if save_files:
        categorical_summary = []
        for col, stats in categorical_stats.items():
            categorical_summary.append({
                'Column': col,
                'Unique Values': stats['unique_values'],
                'Missing Values': stats['missing_values'],
                'Most Common': stats['most_common'],
                'Most Common Count': stats['most_common_count']
            })
        
        summary_df = pd.DataFrame(categorical_summary)
        summary_df.to_csv(os.path.join(output_dir, 'categorical_summary.csv'), index=False)
        print(f"\nCategorical summary saved to {output_dir}/categorical_summary.csv")
    
    return categorical_stats


def detect_outliers(df, columns=None, method='iqr', threshold=1.5, output_dir=None, save_files=False):
    """
    Detect outliers in numerical columns
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    columns : list, optional
        List of numerical columns to analyze
    method : str
        Method for outlier detection ('iqr' or 'zscore')
    threshold : float
        Threshold for outlier detection (1.5 for IQR, 3 for z-score)
    output_dir : str
        Directory to save analysis results (default: analyzed_results)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    outliers : dict
        Dictionary containing outlier information for each column
    """
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    outliers = {}
    
    for col in columns:
        col_data = df[col].dropna()
        
        if method == 'iqr':
            Q1 = col_data.quantile(0.25)
            Q3 = col_data.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            
            outlier_mask = (df[col] < lower_bound) | (df[col] > upper_bound)
            outlier_count = outlier_mask.sum()
            
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(col_data))
            outlier_mask = z_scores > threshold
            outlier_count = outlier_mask.sum()
            lower_bound = col_data.mean() - threshold * col_data.std()
            upper_bound = col_data.mean() + threshold * col_data.std()
        
        outliers[col] = {
            'outlier_count': outlier_count,
            'outlier_percentage': (outlier_count / len(df)) * 100,
            'lower_bound': lower_bound,
            'upper_bound': upper_bound,
            'outlier_indices': df[outlier_mask].index.tolist()
        }
        
        print("\n" + "=" * 80)
        print(f"OUTLIER DETECTION ({method.upper()}): {col}")
        print("=" * 80)
        print(f"Outliers detected: {outlier_count} ({outliers[col]['outlier_percentage']:.2f}%)")
        print(f"Bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")
    
    # Save outlier results to file only if requested
    if save_files:
        outlier_summary = []
        for col, outlier_info in outliers.items():
            outlier_summary.append({
                'Column': col,
                'Outlier Count': outlier_info['outlier_count'],
                'Outlier Percentage': outlier_info['outlier_percentage'],
                'Lower Bound': outlier_info['lower_bound'],
                'Upper Bound': outlier_info['upper_bound']
            })
        
        outlier_df = pd.DataFrame(outlier_summary)
        outlier_df.to_csv(os.path.join(output_dir, f'outliers_{method}.csv'), index=False)
        print(f"\nOutlier results saved to {output_dir}/outliers_{method}.csv")
    
    return outliers


def analyze_correlations(df, columns=None, method='pearson', output_dir=None, save_files=False):
    """
    Analyze correlations between numerical columns
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    columns : list, optional
        List of numerical columns to analyze
    method : str
        Correlation method ('pearson', 'spearman', 'kendall')
    output_dir : str
        Directory to save analysis results (default: analyzed_results)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    corr_matrix : pandas.DataFrame
        Correlation matrix
    """
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    corr_matrix = df[columns].corr(method=method)
    
    print("\n" + "=" * 80)
    print(f"CORRELATION MATRIX ({method.upper()})")
    print("=" * 80)
    print(corr_matrix)
    
    # Find strong correlations
    strong_correlations = []
    for i in range(len(corr_matrix.columns)):
        for j in range(i+1, len(corr_matrix.columns)):
            corr_value = corr_matrix.iloc[i, j]
            if abs(corr_value) > 0.7:  # Strong correlation threshold
                strong_correlations.append({
                    'var1': corr_matrix.columns[i],
                    'var2': corr_matrix.columns[j],
                    'correlation': corr_value
                })
    
    if strong_correlations:
        print("\n" + "=" * 80)
        print("STRONG CORRELATIONS (|r| > 0.7)")
        print("=" * 80)
        for corr in strong_correlations:
            print(f"{corr['var1']} <-> {corr['var2']}: {corr['correlation']:.3f}")
    
    # Save correlation matrix to file only if requested
    if save_files:
        corr_matrix.to_csv(os.path.join(output_dir, f'correlation_matrix_{method}.csv'))
        print(f"\nCorrelation matrix saved to {output_dir}/correlation_matrix_{method}.csv")
        
        # Save strong correlations to file
        if strong_correlations:
            strong_corr_df = pd.DataFrame(strong_correlations)
            strong_corr_df.to_csv(os.path.join(output_dir, f'strong_correlations_{method}.csv'), index=False)
            print(f"Strong correlations saved to {output_dir}/strong_correlations_{method}.csv")
    
    return corr_matrix


if __name__ == "__main__":
    import argparse
    import sys
    sys.path.append('..')
    from data_assessment import load_and_assess_data
    
    parser = argparse.ArgumentParser(description='Perform statistical analysis on CSV data')
    parser.add_argument('file_path', type=str, help='Path to the CSV file')
    parser.add_argument('--output-dir', type=str, default='analyzed_results',
                       help='Directory to save analysis results (default: analyzed_results)')
    parser.add_argument('--outlier-method', type=str, default='iqr', choices=['iqr', 'zscore'],
                       help='Method for outlier detection (default: iqr)')
    parser.add_argument('--outlier-threshold', type=float, default=1.5,
                       help='Threshold for outlier detection (default: 1.5 for IQR, 3 for z-score)')
    parser.add_argument('--correlation-method', type=str, default='pearson',
                       choices=['pearson', 'spearman', 'kendall'],
                       help='Correlation method (default: pearson)')
    
    args = parser.parse_args()
    
    df = load_and_assess_data(args.file_path, args.output_dir)
    
    # Perform statistical analysis
    numerical_stats = analyze_numerical_data(df, output_dir=args.output_dir)
    categorical_stats = analyze_categorical_data(df, output_dir=args.output_dir)
    outliers = detect_outliers(df, method=args.outlier_method, threshold=args.outlier_threshold, 
                              output_dir=args.output_dir)
    correlations = analyze_correlations(df, method=args.correlation_method, output_dir=args.output_dir)