"""
Basic Visualizations Script for Data Visualization
Create common chart types for data analysis
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


def setup_plot_style():
    """Set up consistent plot style"""
    plt.style.use('seaborn-v0_8-darkgrid')
    sns.set_palette("husl")


def create_histogram(df, column, bins=30, title=None, save_path=None):
    """
    Create histogram for a numerical column
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    column : str
        Column name to plot
    bins : int
        Number of bins
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.hist(df[column].dropna(), bins=bins, edgecolor='black', alpha=0.7)
    ax.set_xlabel(column, fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title(title or f'Distribution of {column}', fontsize=14, fontweight='bold')
    
    # Add mean line
    mean_val = df[column].mean()
    ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, 
               label=f'Mean: {mean_val:.2f}')
    ax.legend()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Histogram saved to {save_path}")
    
    return fig


def create_boxplot(df, x_col, y_col, title=None, save_path=None):
    """
    Create box plot for categorical vs numerical data
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    x_col : str
        Categorical column
    y_col : str
        Numerical column
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.boxplot(data=df, x=x_col, y=y_col, ax=ax)
    ax.set_xlabel(x_col, fontsize=12)
    ax.set_ylabel(y_col, fontsize=12)
    ax.set_title(title or f'{y_col} by {x_col}', fontsize=14, fontweight='bold')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Box plot saved to {save_path}")
    
    return fig


def create_scatter_plot(df, x_col, y_col, hue_col=None, title=None, save_path=None):
    """
    Create scatter plot
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    x_col : str
        X-axis column
    y_col : str
        Y-axis column
    hue_col : str, optional
        Column for color coding
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if hue_col:
        sns.scatterplot(data=df, x=x_col, y=y_col, hue=hue_col, ax=ax, s=80, alpha=0.7)
    else:
        ax.scatter(df[x_col], df[y_col], alpha=0.7, s=80)
    
    ax.set_xlabel(x_col, fontsize=12)
    ax.set_ylabel(y_col, fontsize=12)
    ax.set_title(title or f'{x_col} vs {y_col}', fontsize=14, fontweight='bold')
    
    # Add trend line
    z = np.polyfit(df[x_col].dropna(), df[y_col].dropna(), 1)
    p = np.poly1d(z)
    ax.plot(df[x_col], p(df[x_col]), "r--", alpha=0.8, linewidth=2, 
            label=f'Trend: y={z[0]:.2f}x+{z[1]:.2f}')
    ax.legend()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Scatter plot saved to {save_path}")
    
    return fig


def create_bar_plot(df, x_col, y_col=None, title=None, save_path=None):
    """
    Create bar plot
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    x_col : str
        X-axis column
    y_col : str, optional
        Y-axis column (if None, uses value counts)
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if y_col is None:
        # Use value counts
        value_counts = df[x_col].value_counts()
        ax.bar(value_counts.index, value_counts.values)
        ax.set_ylabel('Count', fontsize=12)
    else:
        ax.bar(df[x_col], df[y_col])
        ax.set_ylabel(y_col, fontsize=12)
    
    ax.set_xlabel(x_col, fontsize=12)
    ax.set_title(title or f'Bar Plot of {x_col}', fontsize=14, fontweight='bold')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Bar plot saved to {save_path}")
    
    return fig


def create_correlation_heatmap(df, columns=None, title=None, save_path=None):
    """
    Create correlation heatmap
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    columns : list, optional
        List of numerical columns to include
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    corr_matrix = df[columns].corr()
    
    fig, ax = plt.subplots(figsize=(12, 10))
    
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, ax=ax, cbar_kws={'shrink': 0.8},
                fmt='.2f', linewidths=0.5)
    
    ax.set_title(title or 'Correlation Matrix', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Correlation heatmap saved to {save_path}")
    
    return fig


def create_pie_chart(df, column, title=None, save_path=None):
    """
    Create pie chart for categorical data
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataframe containing the data
    column : str
        Categorical column
    title : str, optional
        Plot title
    save_path : str, optional
        Path to save the plot
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    setup_plot_style()
    
    value_counts = df[column].value_counts()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    colors = sns.color_palette('husl', len(value_counts))
    wedges, texts, autotexts = ax.pie(value_counts.values, labels=value_counts.index,
                                        autopct='%1.1f%%', startangle=90,
                                        colors=colors, explode=[0.05]*len(value_counts))
    
    # Enhance text
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
    
    ax.set_title(title or f'Distribution of {column}', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Pie chart saved to {save_path}")
    
    return fig

def load_and_assess_data(file_path):
    """
    Load CSV file and perform initial data assessment
    
    Parameters:
    -----------
    file_path : str
        Path to the CSV file
    
    Returns:
    --------
    df : pandas.DataFrame
        Loaded dataframe
    """
    # Load the CSV file
    df = pd.read_csv(file_path)
    
    return df

if __name__ == "__main__":
    import argparse
    import sys
    import os
    # Add parent directories to path for imports
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

    parser = argparse.ArgumentParser(description='Create basic visualizations from CSV data')
    parser.add_argument('file_path', type=str, help='Path to the CSV file')
    parser.add_argument('--output-dir', type=str, default=None,
                       help='Directory to save visualizations (default: analyzed_results in current working directory)')
    parser.add_argument('--histogram', action='store_true', help='Create histogram')
    parser.add_argument('--boxplot', action='store_true', help='Create box plot')
    parser.add_argument('--scatter', action='store_true', help='Create scatter plot')
    parser.add_argument('--heatmap', action='store_true', help='Create correlation heatmap')
    parser.add_argument('--pie', action='store_true', help='Create pie chart')
    parser.add_argument('--all', action='store_true', help='Create all visualizations')
    
    args = parser.parse_args()
    
    # Set default output directory to analyzed_results in project root
    if args.output_dir is None:
        # Get the absolute path of the CSV file and find the project root
        csv_abs_path = os.path.abspath(args.file_path)
        csv_dir = os.path.dirname(csv_abs_path)
        args.output_dir = os.path.join(csv_dir, 'analyzed_results')
        print(args.output_dir)
    # Create output directory if it doesn't exist
    os.makedirs(args.output_dir, exist_ok=True)
    
    df = load_and_assess_data(args.file_path)

    # Create visualizations
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    categorical_cols = df.select_dtypes(include=['object']).columns

    if args.all or args.histogram:
        if len(numerical_cols) > 0:
            create_histogram(df, numerical_cols[0], save_path=f'{args.output_dir}/histogram.png')

    if args.all or args.boxplot:
        if len(categorical_cols) > 0 and len(numerical_cols) > 0:
            create_boxplot(df, categorical_cols[0], numerical_cols[0], save_path=f'{args.output_dir}/boxplot.png')

    if args.all or args.scatter:
        if len(numerical_cols) >= 2:
            create_scatter_plot(df, numerical_cols[0], numerical_cols[1], save_path=f'{args.output_dir}/scatter.png')

    if args.all or args.heatmap:
        if len(numerical_cols) >= 2:
            create_correlation_heatmap(df, save_path=f'{args.output_dir}/correlation.png')

    if args.all or args.pie:
        if len(categorical_cols) > 0:
            create_pie_chart(df, categorical_cols[0], save_path=f'{args.output_dir}/pie_chart.png')