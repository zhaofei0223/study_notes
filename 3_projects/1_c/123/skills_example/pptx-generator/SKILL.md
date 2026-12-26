---
name: pptx-generator
description: Create professional PowerPoint presentations from analysis results and visualizations with automated slide generation. When user needs to create a PowerPoint presentation from analysis results and visualizations, use this skill
---

# Presentation Generator

Instructions to create professional, publication-ready PowerPoint presentations from analyzed data and visualizations.

## Usage

Use this skill when you need to:
- Create PowerPoint presentations from analyzed_results directory
- Generate presentation slides with visualizations
- Compile analysis findings into a structured presentation
- Create automated reports in PowerPoint format
- Design professional presentations for business or academic purposes

## Steps

### Prerequisites

Do not create additional script files unless necessary.
Use predefined scripts defined inside `./scripts/*` to automate the process.

- `.cline/skills/generating-presentation/scripts/create_presentation.py`

### 1. Prepare Presentation Content

Before creating the presentation, ensure you have:
- **analyzed_results directory**: Must exist in the current working directory
- **comprehensive_analysis_report.txt**: Analysis report file in analyzed_results directory
- **Visualizations**: Image files (PNG, JPG, JPEG, GIF, BMP) in analyzed_results directory

The script automatically:
- Parses the comprehensive analysis report for insights
- Collects all visualization images from the directory
- Generates a complete presentation with all findings

### 2. Presentation Structure

The script automatically generates a presentation with the following structure:

1. **Title Slide**
   - Presentation title (customizable)
   - Subtitle with date

2. **Data Overview**
   - Total samples
   - Total features
   - Numerical features
   - Categorical features
   - Memory usage

3. **Data Quality Insights**
   - Bullet points from the analysis report

4. **Statistical Summary**
   - Key statistics for numerical columns (mean, median, std, min, max)

5. **Statistical Insights**
   - Bullet points from the analysis report

6. **Correlation Insights**
   - Bullet points from the analysis report

7. **Outlier Analysis**
   - Bullet points from the analysis report

8. **Categorical Data Analysis**
   - Column information
   - Unique values
   - Value distribution

9. **Visualization Slides**
   - One slide per image file in analyzed_results directory
   - Image title derived from filename

10. **Recommendations**
    - Bullet points from the analysis report

11. **Thank You Slide**
    - Closing slide with contact information

### 3. Create PowerPoint Presentation

Use the `./scripts/create_presentation.py` script for comprehensive presentation generation.

**Command-Line Arguments:**

The `create_presentation.py` script supports the following command-line arguments:
- `--output`: Path to save the presentation (default: Data_Analysis_Report.pptx)
- `--title`: Presentation title (default: Data Analysis Report)

**Usage Examples:**

```bash
# Create a presentation with default settings
python .cline/skills/generating-presentation/scripts/create_presentation.py

# Create a presentation with custom title and output path
python .cline/skills/generating-presentation/scripts/create_presentation.py --title "Sales Analysis" --output "sales_report.pptx"

# Create a presentation with custom title only
python .cline/skills/generating-presentation/scripts/create_presentation.py --title "Q4 Analysis Report"