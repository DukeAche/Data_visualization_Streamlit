# 📊 Data Profiling and Visualization Webapp

A Streamlit-based web application that allows users to upload CSV data files and get comprehensive data profiling reports and interactive visualizations.

## Features

- **📁 File Upload**: Simple CSV file upload interface
- **📊 Data Profiling**: Comprehensive statistical analysis using YData Profiling
- **🎯 Interactive Visualization**: Create custom charts and explore data with PyGWalker
- **📋 Data Preview**: Quick overview of uploaded data with basic statistics
- **📱 Responsive Design**: Modern, user-friendly interface

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

3. **Upload a CSV file** using the file uploader

4. **Explore your data**:
   - View basic statistics and data preview
   - Generate comprehensive profiling reports
   - Create interactive visualizations with PyGWalker

## Supported File Formats

- **CSV files only** (comma-separated values)

## Dependencies

- `streamlit`: Web app framework
- `pandas`: Data manipulation and analysis
- `pygwalker`: Interactive data visualization
- `ydata-profiling`: Automated data profiling reports
- `numpy`: Numerical computing

## How It Works

1. **File Upload**: Users upload CSV files through the Streamlit interface
2. **Data Processing**: The app reads and validates the CSV data
3. **Data Profiling**: Generates comprehensive statistical reports using Pandas Profiling
4. **Interactive Visualization**: Provides PyGWalker interface for custom chart creation
5. **User Experience**: Clean, tabbed interface for easy navigation between features

## Troubleshooting

- **Large Files**: For very large datasets, the profiling report may take some time to generate
- **Memory Issues**: Ensure your system has sufficient RAM for large datasets
- **File Format**: Make sure your CSV file is properly formatted and encoded

## License

This project is open source and available under the MIT License. 