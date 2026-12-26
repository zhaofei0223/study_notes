"""Create Presentation Script for Presentation Generator
Generate PowerPoint presentations from analysis results"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from datetime import datetime
import os
import re


def create_presentation(title="Data Analysis Report", width=10, height=5.625):
    """
    Create a new PowerPoint presentation
    
    Parameters:
    -----------
    title : str
        Presentation title
    width : float
        Slide width in inches (default: 10 for 16:9)
    height : float
        Slide height in inches (default: 5.625 for 16:9)
    
    Returns:
    --------
    prs : Presentation
        Presentation object
    """
    prs = Presentation()
    prs.slide_width = Inches(width)
    prs.slide_height = Inches(height)
    return prs


def add_title_slide(prs, title, subtitle=None):
    """
    Add title slide to presentation
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    subtitle : str, optional
        Slide subtitle
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_shape = slide.shapes.title
    subtitle_shape = slide.placeholders[1]
    
    title_shape.text = title
    if subtitle:
        subtitle_shape.text = subtitle
    
    return slide


def add_content_slide(prs, title, content_items, font_size=14):
    """
    Add content slide with bullet points
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    content_items : list
        List of bullet point strings
    font_size : int
        Font size for bullet points (default: 14)
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title_shape = slide.shapes.title
    content_shape = slide.placeholders[1]
    
    title_shape.text = title
    
    text_frame = content_shape.text_frame
    text_frame.clear()
    
    for item in content_items:
        p = text_frame.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(font_size)
    
    return slide


def add_image_slide(prs, title, image_path, caption=None, img_width=7.5, caption_font_size=9):
    """
    Add slide with image
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    image_path : str
        Path to image file
    caption : str, optional
        Image caption
    img_width : float
        Image width in inches (default: 7.5)
    caption_font_size : int
        Font size for caption (default: 9)
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_shape = slide.shapes.title
    title_shape.text = title
    
    # Add image (centered)
    left = (10 - img_width) / 2
    slide.shapes.add_picture(image_path, Inches(left), Inches(1.5), width=Inches(img_width))
    
    # Add caption if provided
    if caption:
        left = Inches(0.5)
        top = Inches(5.0)
        width = Inches(9)
        height = Inches(0.5)
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.text = caption
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        tf.paragraphs[0].font.size = Pt(caption_font_size)
    
    return slide


def add_text_image_slide(prs, title, text_items, image_path, font_size=14, img_width=4.5):
    """
    Add slide with text on left and image on right
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    text_items : list
        List of bullet point strings
    image_path : str
        Path to image file
    font_size : int
        Font size for text items (default: 14)
    img_width : float
        Image width in inches (default: 4.5)
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_shape = slide.shapes.title
    title_shape.text = title
    
    # Add text box on left
    left = Inches(0.5)
    top = Inches(1.5)
    width = Inches(4)
    height = Inches(3.5)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    
    for item in text_items:
        p = tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(font_size)
    
    # Add image on right
    slide.shapes.add_picture(image_path, Inches(5), Inches(1.5), width=Inches(img_width))
    
    return slide


def add_table_slide(prs, title, data, headers, header_font_size=10, data_font_size=9):
    """
    Add slide with table
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    data : list of lists
        Table data (rows)
    headers : list
        Table headers
    header_font_size : int
        Font size for table headers (default: 10)
    data_font_size : int
        Font size for table data (default: 9)
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title_shape = slide.shapes.title
    content_shape = slide.placeholders[1]
    
    title_shape.text = title
    
    # Clear default content
    text_frame = content_shape.text_frame
    text_frame.clear()
    
    # Add table
    rows = len(data) + 1  # +1 for headers
    cols = len(headers)
    left = Inches(0.5)
    top = Inches(1.5)
    width = Inches(9)
    height = Inches(4)
    
    table = slide.shapes.add_table(rows, cols, left, top, width, height).table
    
    # Set headers
    for col, header in enumerate(headers):
        cell = table.cell(0, col)
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(header_font_size)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(200, 200, 200)
    
    # Add data
    for row_idx, row_data in enumerate(data, start=1):
        for col_idx, value in enumerate(row_data):
            table.cell(row_idx, col_idx).text = str(value)
            table.cell(row_idx, col_idx).text_frame.paragraphs[0].font.size = Pt(data_font_size)
    
    return slide


def add_multi_image_slide(prs, title, image_paths, layout=(2, 2)):
    """
    Add slide with multiple images
    
    Parameters:
    -----------
    prs : Presentation
        Presentation object
    title : str
        Slide title
    image_paths : list
        List of image file paths
    layout : tuple
        Layout as (rows, cols)
    
    Returns:
    --------
    slide : Slide
        Slide object
    """
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_shape = slide.shapes.title
    title_shape.text = title
    
    rows, cols = layout
    img_width = 9 / cols
    img_height = 3.5 / rows
    
    for idx, img_path in enumerate(image_paths):
        row = idx // cols
        col = idx % cols
        
        left = Inches(0.5 + col * img_width)
        top = Inches(1.5 + row * img_height)
        
        slide.shapes.add_picture(img_path, left, top, width=Inches(img_width))
    
    return slide


def parse_comprehensive_report(report_path):
    """
    Parse the comprehensive analysis report file
    
    Parameters:
    -----------
    report_path : str
        Path to the comprehensive_analysis_report.txt file
    
    Returns:
    --------
    report_data : dict
        Dictionary containing parsed report data
    """
    with open(report_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    report_data = {
        'data_overview': {},
        'statistical_summary': [],
        'data_quality_insights': [],
        'statistical_insights': [],
        'correlation_insights': [],
        'outlier_insights': [],
        'categorical_analysis': {},
        'recommendations': []
    }
    
    # Parse Data Overview
    overview_match = re.search(r'Total samples: (\d+)', content)
    if overview_match:
        report_data['data_overview']['total_samples'] = int(overview_match.group(1))
    
    overview_match = re.search(r'Total features: (\d+)', content)
    if overview_match:
        report_data['data_overview']['total_features'] = int(overview_match.group(1))
    
    overview_match = re.search(r'Numerical features: (\d+)', content)
    if overview_match:
        report_data['data_overview']['numerical_features'] = int(overview_match.group(1))
    
    overview_match = re.search(r'Categorical features: (\d+)', content)
    if overview_match:
        report_data['data_overview']['categorical_features'] = int(overview_match.group(1))
    
    overview_match = re.search(r'Memory usage: ([\d.]+) MB', content)
    if overview_match:
        report_data['data_overview']['memory_usage'] = float(overview_match.group(1))
    
    # Parse Numerical columns
    num_cols_match = re.search(r'Numerical columns: (.+)', content)
    if num_cols_match:
        report_data['data_overview']['numerical_columns'] = [c.strip() for c in num_cols_match.group(1).split(',')]
    
    # Parse Categorical columns
    cat_cols_match = re.search(r'Categorical columns: (.+)', content)
    if cat_cols_match:
        report_data['data_overview']['categorical_columns'] = [c.strip() for c in cat_cols_match.group(1).split(',')]
    
    # Parse Statistical Summary
    stats_section = re.search(r'STATISTICAL SUMMARY\s*={80}(.+?)={80}', content, re.DOTALL)
    if stats_section:
        stats_lines = stats_section.group(1).strip().split('\n')
        for line in stats_lines[1:]:  # Skip header
            if line.strip() and not line.startswith('Column'):
                parts = line.split()
                if len(parts) >= 12:
                    report_data['statistical_summary'].append({
                        'column': parts[0],
                        'mean': float(parts[2]),
                        'median': float(parts[3]),
                        'std': float(parts[4]),
                        'min': float(parts[5]),
                        'max': float(parts[9])
                    })
    
    # Parse Data Quality Insights
    quality_section = re.search(r'DATA QUALITY INSIGHTS\s*={80}(.+?)={80}', content, re.DOTALL)
    if quality_section:
        for line in quality_section.group(1).strip().split('\n'):
            if line.strip().startswith('?'):
                report_data['data_quality_insights'].append(line.strip())
    
    # Parse Statistical Insights
    stat_insights_section = re.search(r'STATISTICAL INSIGHTS\s*={80}(.+?)={80}', content, re.DOTALL)
    if stat_insights_section:
        for line in stat_insights_section.group(1).strip().split('\n'):
            if line.strip().startswith('?'):
                report_data['statistical_insights'].append(line.strip())
    
    # Parse Correlation Insights
    corr_insights_section = re.search(r'CORRELATION INSIGHTS\s*={80}(.+?)={80}', content, re.DOTALL)
    if corr_insights_section:
        for line in corr_insights_section.group(1).strip().split('\n'):
            if line.strip().startswith('?'):
                report_data['correlation_insights'].append(line.strip())
    
    # Parse Outlier Insights
    outlier_insights_section = re.search(r'OUTLIER INSIGHTS\s*={80}(.+?)={80}', content, re.DOTALL)
    if outlier_insights_section:
        for line in outlier_insights_section.group(1).strip().split('\n'):
            if line.strip().startswith('?'):
                report_data['outlier_insights'].append(line.strip())
    
    # Parse Categorical Data Analysis
    cat_section = re.search(r'CATEGORICAL DATA ANALYSIS\s*={80}(.+?)={80}', content, re.DOTALL)
    if cat_section:
        cat_content = cat_section.group(1).strip()
        cat_match = re.search(r'(\w+):\s+Unique values: (\d+)', cat_content)
        if cat_match:
            report_data['categorical_analysis']['column'] = cat_match.group(1)
            report_data['categorical_analysis']['unique_values'] = int(cat_match.group(2))
        
        # Parse value distribution
        dist_match = re.search(r'Value distribution:(.+)', cat_content, re.DOTALL)
        if dist_match:
            distribution = {}
            for line in dist_match.group(1).strip().split('\n'):
                if ':' in line:
                    key, value = line.split(':')
                    distribution[key.strip()] = int(value.strip())
            report_data['categorical_analysis']['distribution'] = distribution
    
    # Parse Recommendations
    rec_section = re.search(r'RECOMMENDATIONS\s*={80}(.+?)={80}', content, re.DOTALL)
    if rec_section:
        for line in rec_section.group(1).strip().split('\n'):
            if line.strip().startswith('?'):
                report_data['recommendations'].append(line.strip())
    
    return report_data


def get_visualizations_from_directory(directory):
    """
    Get all image files from the analyzed_results directory
    
    Parameters:
    -----------
    directory : str
        Path to the directory containing visualizations
    
    Returns:
    --------
    visualizations : list
        List of (image_path, title) tuples
    """
    visualizations = []
    image_extensions = ['.png', '.jpg', '.jpeg', '.gif', '.bmp']
    
    if not os.path.exists(directory):
        return visualizations
    
    for filename in sorted(os.listdir(directory)):
        if any(filename.lower().endswith(ext) for ext in image_extensions):
            image_path = os.path.join(directory, filename)
            # Create title from filename (remove extension and capitalize)
            title = os.path.splitext(filename)[0].replace('_', ' ').title()
            visualizations.append((image_path, title))
    
    return visualizations


def create_presentation_from_analyzed_results(output_path, title="Data Analysis Report"):
    """
    Create a complete PowerPoint presentation from analyzed_results directory
    
    Parameters:
    -----------
    output_path : str
        Path to save the presentation
    title : str
        Presentation title (default: "Data Analysis Report")
    
    Returns:
    --------
    prs : Presentation
        Presentation object
    """
    # Parse the comprehensive report
    analyzed_results_dir = os.path.join(os.getcwd(), 'analyzed_results')
    report_path = os.path.join(analyzed_results_dir, 'comprehensive_analysis_report.txt')
    if not os.path.exists(report_path):
        raise FileNotFoundError(f"Comprehensive analysis report not found at {report_path}")
    
    report_data = parse_comprehensive_report(report_path)
    
    # Get visualizations
    visualizations = get_visualizations_from_directory(analyzed_results_dir)
    
    # Create presentation
    prs = create_presentation()
    
    # 1. Title Slide
    add_title_slide(prs, 
                   title,
                   f"Comprehensive Data Analysis\n{datetime.now().strftime('%B %d, %Y')}")
    
    # 2. Data Overview
    overview_items = [
        f"? Total samples: {report_data['data_overview'].get('total_samples', 'N/A')}",
        f"? Total features: {report_data['data_overview'].get('total_features', 'N/A')}",
        f"? Numerical features: {report_data['data_overview'].get('numerical_features', 'N/A')}",
        f"? Categorical features: {report_data['data_overview'].get('categorical_features', 'N/A')}",
        f"? Memory usage: {report_data['data_overview'].get('memory_usage', 'N/A')} MB"
    ]
    add_content_slide(prs, "Data Overview", overview_items)
    
    # 3. Data Quality Insights
    if report_data['data_quality_insights']:
        add_content_slide(prs, "Data Quality Insights", report_data['data_quality_insights'])
    
    # 4. Statistical Summary
    stats_items = []
    for stat in report_data['statistical_summary'][:5]:  # Limit to first 5
        stats_items.append(f"\n{stat['column']}:")
        stats_items.append(f"  Mean: {stat['mean']:.2f}, Std: {stat['std']:.2f}")
        stats_items.append(f"  Min: {stat['min']:.2f}, Max: {stat['max']:.2f}")
    if stats_items:
        add_content_slide(prs, "Statistical Summary", stats_items)
    
    # 5. Statistical Insights
    if report_data['statistical_insights']:
        add_content_slide(prs, "Statistical Insights", report_data['statistical_insights'])
    
    # 6. Correlation Insights
    if report_data['correlation_insights']:
        add_content_slide(prs, "Correlation Insights", report_data['correlation_insights'])
    
    # 7. Outlier Insights
    if report_data['outlier_insights']:
        add_content_slide(prs, "Outlier Analysis", report_data['outlier_insights'])
    
    # 8. Categorical Data Analysis
    if report_data['categorical_analysis']:
        cat_items = []
        col = report_data['categorical_analysis'].get('column', 'N/A')
        unique = report_data['categorical_analysis'].get('unique_values', 'N/A')
        cat_items.append(f"? Column: {col}")
        cat_items.append(f"? Unique values: {unique}")
        
        distribution = report_data['categorical_analysis'].get('distribution', {})
        if distribution:
            cat_items.append("\n? Value distribution:")
            for key, value in distribution.items():
                cat_items.append(f"  - {key}: {value}")
        
        add_content_slide(prs, "Categorical Data Analysis", cat_items)
    
    # 9. Visualization Slides
    for img_path, img_title in visualizations:
        add_image_slide(prs, img_title, img_path)
    
    # 10. Recommendations
    if report_data['recommendations']:
        add_content_slide(prs, "Recommendations", report_data['recommendations'])
    
    # 11. Thank You Slide
    add_title_slide(prs, "Thank You", "Questions?\nContact: confluence.sec.samsung.net")
    
    # Save presentation
    prs.save(output_path)
    print(f"Presentation saved to {output_path}")
    
    return prs


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Create PowerPoint presentation from analyzed_results directory')
    parser.add_argument('--output', type=str, default='Data_Analysis_Report.pptx',
                       help='Path to save the presentation (default: Data_Analysis_Report.pptx)')
    parser.add_argument('--title', type=str, default='Data Analysis Report',
                       help='Presentation title (default: Data Analysis Report)')
    
    args = parser.parse_args()
    
    create_presentation_from_analyzed_results(
        args.output,
        args.title
    )