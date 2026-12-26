"""
Data Assessment Script for CSV Analysis
Initial data loading and basic exploration
"""

import pandas as pd
import numpy as np
import os
import io


def load_and_assess_data(file_path, output_dir=None, save_files=False):
    """
    Load CSV file and perform initial data assessment
    
    Parameters:
    -----------
    file_path : str
        Path to the CSV file
    output_dir : str
        Directory to save analysis results (default: analyzed_results in project root)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    df : pandas.DataFrame
        Loaded dataframe
    """
    # Set default output directory to analyzed_results in project root
    if output_dir is None:
        # Get the absolute path of the CSV file and find the project root
        csv_abs_path = os.path.normpath(os.path.abspath(file_path))
        csv_dir = os.path.dirname(csv_abs_path)
        output_dir = os.path.join(csv_dir, 'analyzed_results')
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Load the CSV file
    df = pd.read_csv(file_path)
    
    # Display basic information
    print("=" * 60)
    print("DATASET INFO")
    print("=" * 60)
    print(df.info())
    
    print("\n" + "=" * 60)
    print("FIRST FEW ROWS")
    print("=" * 60)
    print(df.head())
    
    print("\n" + "=" * 60)
    print("STATISTICAL SUMMARY")
    print("=" * 60)
    print(df.describe())
    
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    missing = df.isnull().sum()
    print(missing)
    print(f"\nTotal missing values: {missing.sum()}")
    
    print("\n" + "=" * 60)
    print("DATA TYPES")
    print("=" * 60)
    print(df.dtypes)
    
    # Save results to files only if requested
    if save_files:
        save_data_assessment_results(df, output_dir)
    
    return df


def save_data_assessment_results(df, output_dir):
    """
    Save data assessment results to files
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to save
    output_dir : str
        Directory to save results
    """
    # Save dataset info
    info_buffer = io.StringIO()
    df.info(buf=info_buffer)
    info_str = info_buffer.getvalue()
    
    with open(os.path.join(output_dir, 'dataset_info.txt'), 'w') as f:
        f.write("DATASET INFO\n")
        f.write("=" * 60 + "\n")
        f.write(info_str)
    
    # Save first few rows
    df.head().to_csv(os.path.join(output_dir, 'first_rows.csv'), index=False)
    
    # Save statistical summary
    df.describe().to_csv(os.path.join(output_dir, 'statistical_summary.csv'))
    
    # Save missing values
    missing = df.isnull().sum()
    missing.to_csv(os.path.join(output_dir, 'missing_values.csv'))
    
    # Save data types
    df.dtypes.to_csv(os.path.join(output_dir, 'data_types.csv'))
    
    print(f"\nData assessment results saved to {output_dir}/")


def analyze_data_characteristics(df, output_dir=None, save_files=False):
    """
    Analyze data characteristics to determine appropriate analysis approach
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe to analyze
    output_dir : str
        Directory to save analysis results (default: analyzed_results in project root)
    save_files : bool
        Whether to save individual result files (default: False)
    
    Returns:
    --------
    characteristics : dict
        Dictionary containing data characteristics
    """
    characteristics = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'numerical_columns': list(df.select_dtypes(include=[np.number]).columns),
        'categorical_columns': list(df.select_dtypes(include=['object']).columns),
        'datetime_columns': list(df.select_dtypes(include=['datetime64']).columns),
        'missing_values': df.isnull().sum().to_dict(),
        'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
    }
    
    print("\n" + "=" * 60)
    print("DATA CHARACTERISTICS")
    print("=" * 60)
    print(f"Total rows: {characteristics['total_rows']}")
    print(f"Total columns: {characteristics['total_columns']}")
    print(f"Numerical columns: {len(characteristics['numerical_columns'])}")
    print(f"Categorical columns: {len(characteristics['categorical_columns'])}")
    print(f"Datetime columns: {len(characteristics['datetime_columns'])}")
    print(f"Memory usage: {characteristics['memory_usage']:.2f} MB")
    
    # Save characteristics to file only if requested
    if save_files:
        save_characteristics(characteristics, output_dir)
    
    return characteristics


def save_characteristics(characteristics, output_dir):
    """
    Save data characteristics to file
    
    Parameters:
    -----------
    characteristics : dict
        Dictionary containing data characteristics
    output_dir : str
        Directory to save results
    """
    with open(os.path.join(output_dir, 'data_characteristics.txt'), 'w') as f:
        f.write("DATA CHARACTERISTICS\n")
        f.write("=" * 60 + "\n")
        f.write(f"Total rows: {characteristics['total_rows']}\n")
        f.write(f"Total columns: {characteristics['total_columns']}\n")
        f.write(f"Numerical columns: {len(characteristics['numerical_columns'])}\n")
        f.write(f"  {', '.join(characteristics['numerical_columns'])}\n")
        f.write(f"Categorical columns: {len(characteristics['categorical_columns'])}\n")
        f.write(f"  {', '.join(characteristics['categorical_columns'])}\n")
        f.write(f"Datetime columns: {len(characteristics['datetime_columns'])}\n")
        f.write(f"  {', '.join(characteristics['datetime_columns'])}\n")
        f.write(f"Memory usage: {characteristics['memory_usage']:.2f} MB\n")
    
    print(f"Data characteristics saved to {output_dir}/data_characteristics.txt")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Load and assess CSV data')
    parser.add_argument('file_path', type=str, help='Path to the CSV file')
    parser.add_argument('--output-dir', type=str, default='analyzed_results',
                       help='Directory to save analysis results (default: analyzed_results)')
    
    args = parser.parse_args()
    
    df = load_and_assess_data(args.file_path, args.output_dir)
    characteristics = analyze_data_characteristics(df, args.output_dir)