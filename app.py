
import streamlit as st
import pandas as pd
import pygwalker as pyg
from ydata_profiling import ProfileReport
import streamlit.components.v1 as components

# Set page configuration
st.set_page_config(
    page_title="Data Profiling & Visualization App",
    page_icon="📊",
    layout="wide"
)

# Main title
st.title("📊 Data Profiling and Visualization App")
st.markdown("Upload your CSV data and get instant profiling reports and interactive visualizations!")

# File uploader
uploaded_file = st.file_uploader(
    "Choose a CSV file", 
    type=['csv'],
    help="Upload a CSV file to get started"
)

# Main app logic
if uploaded_file is not None:
    try:
        # Read the CSV file
        df = pd.read_csv(uploaded_file)
        
        # Display success message and basic info
        st.success(f"✅ File uploaded successfully! Shape: {df.shape[0]} rows × {df.shape[1]} columns")
        
        # Show basic data info
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Rows", df.shape[0])
        with col2:
            st.metric("Columns", df.shape[1])
        with col3:
            st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB")
        
        # Display first few rows
        st.subheader("📋 Data Preview")
        st.dataframe(df.head(), use_container_width=True)
        
        # Create tabs for different features
        tab1, tab2 = st.tabs(["🔍 Pandas Profiling", "📈 Interactive Visualization"])
        
        with tab1:
            st.subheader("📊 Pandas Profiling Report")
            st.info("Generating comprehensive data profiling report... This may take a moment for large datasets.")
            
            # Generate profiling report
            profile_report = ProfileReport(df, explorative=True, minimal=True)
            st_html = profile_report.to_html()
            components.html(st_html, height=800, scrolling=True)
        
        with tab2:
            st.subheader("🎯 Interactive Visualization with PyGWalker")
            st.info("Use the interactive interface below to create custom visualizations and explore your data!")
            
            # PyGWalker visualization
            pyg_html = pyg.walk(df, return_html=True)
            components.html(pyg_html, height=800, scrolling=True)
            
    except Exception as e:
        st.error(f"❌ Error reading file: {str(e)}")
        st.info("Please make sure you've uploaded a valid CSV file.")
        
else:
    # Show welcome message when no file is uploaded
    st.info("👆 Please upload a CSV file to get started!")
    
    # Add some helpful information
    st.markdown("""
    ### What this app does:
    - **Data Profiling**: Generate comprehensive statistical reports about your dataset
    - **Interactive Visualization**: Create custom charts and explore data with PyGWalker
    - **Data Preview**: Quick overview of your uploaded data
    
    ### Supported formats:
    - CSV files only
    
    ### Features:
    - Automatic data type detection
    - Statistical summaries
    - Missing value analysis
    - Correlation analysis
    - Interactive charts and graphs
    """)


        