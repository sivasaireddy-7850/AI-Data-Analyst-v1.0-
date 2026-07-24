import streamlit as st
import os

from modules.upload import (
    save_uploaded_file,
    load_csv,
    preview_dataset,
    show_dataset_info
)

from modules.cleaner import DataCleaner
from modules.profiler import DataProfiler
from modules.analyzer import DataAnalyzer
from modules.visualization import DataVisualizer
from modules.dashboard import Dashboard
from modules.chatbot import DataChatBot
from modules.sql_generator import SQLGenerator
from modules.report_generator import ReportGenerator
from modules.recommendation import RecommendationEngine

# -------------------------------------
# Page Configuration
# -------------------------------------

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

# -------------------------------------
# Create Required Folders
# -------------------------------------

folders = [
    "uploads",
    "cleaned",
    "reports",
    "dashboards",
    "logs"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# -------------------------------------
# Sidebar
# -------------------------------------

st.sidebar.title("🤖 AI Data Analyst")
page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Upload Dataset",
        "Data Cleaning",
        "Data Profiling",
        "Analysis",
        "Visualization",
        "Dashboard",
        "Chat with AI",
        "SQL Generator",
        "Reports",
        "Recommendations"
    ]
)

# =====================================
# HOME
# =====================================

if page == "Home":

    st.title("🤖 AI Data Analyst")

    st.markdown("---")

    st.write("""
Welcome to AI Data Analyst.

This application automatically:

✅ Upload CSV

✅ Clean Data

✅ Analyze Data

✅ Generate Insights

✅ Build Dashboard

✅ Generate SQL

✅ Export Reports

    """)
    # =====================================
# UPLOAD DATASET
# =====================================

elif page == "Upload Dataset":

    st.title("📂 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        st.success("Dataset Uploaded Successfully")

        st.divider()

        show_dataset_info(df)

        preview_dataset(df)

        st.divider()

        st.header("🧹 Automatic Data Cleaning")

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        report = cleaner.get_report()

        cleaner.save()

        st.success("Cleaning Completed")

        col1, col2 = st.columns(2)

        col1.metric(
            "Duplicates Removed",
            report["duplicates_removed"]
        )

        col2.metric(
            "Columns Renamed",
            report["columns_renamed"]
        )

        st.subheader("Cleaned Dataset")

        st.dataframe(
            cleaned_df.head(10),
            use_container_width=True
        )

# =====================================
# DATA CLEANING
# =====================================

elif page == "Data Cleaning":

    st.title("🧹 Data Cleaning")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="cleaning_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        report = cleaner.get_report()

        st.success("Cleaning Completed Successfully")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Duplicates Removed",
            report["duplicates_removed"]
        )

        col2.metric(
            "Columns Renamed",
            report["columns_renamed"]
        )

        col3.metric(
            "Missing Filled",
            report["missing_values_filled"]
        )

        st.subheader("Cleaned Dataset")

        st.dataframe(
            cleaned_df,
            use_container_width=True
        )
        # =====================================
# DATA PROFILING
# =====================================

elif page == "Data Profiling":

    st.title("📋 Data Profiling")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="profiling_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        profiler = DataProfiler(cleaned_df)

        profile = profiler.profile()

        st.success("Data Profiling Completed")

        st.subheader("Dataset Shape")
        st.write(profile["shape"])

        st.subheader("Missing Values")
        st.dataframe(profile["missing_values"])

        st.subheader("Data Types")
        st.dataframe(profile["data_types"])

        st.subheader("Summary Statistics")
        st.dataframe(profile["summary"])


# =====================================
# ANALYSIS
# =====================================

elif page == "Analysis":

    st.title("📈 Data Analysis")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="analysis_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        analyzer = DataAnalyzer(cleaned_df)

        st.success("Analysis Completed")

        st.subheader("Correlation Matrix")

        st.dataframe(
            analyzer.correlation()
        )


# =====================================
# VISUALIZATION
# =====================================

elif page == "Visualization":

    st.title("📊 Data Visualization")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="visualization_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        visualizer = DataVisualizer(cleaned_df)

        numeric = visualizer.numeric_columns()

        if numeric:

            column = st.selectbox(
                "Select Numeric Column",
                numeric
            )

            st.pyplot(
                visualizer.histogram(column)
            )
            # Continue Visualization

        categorical = list(
            cleaned_df.select_dtypes(
                exclude=["number"]
            ).columns
        )

        if categorical:

            column = st.selectbox(
                "Select Category Column",
                categorical
            )

            st.pyplot(
                visualizer.bar_chart(column)
            )


# =====================================
# DASHBOARD
# =====================================

elif page == "Dashboard":

    st.title("📊 Dashboard")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="dashboard_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        dashboard = Dashboard(cleaned_df)

        metrics = dashboard.get_metrics()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Rows",
            metrics["rows"]
        )

        col2.metric(
            "Columns",
            metrics["columns"]
        )

        col3.metric(
            "Missing",
            metrics["missing"]
        )

        col4.metric(
            "Duplicates",
            metrics["duplicates"]
        )

        st.divider()

        numeric = dashboard.numeric_columns()

        if numeric:

            column = st.selectbox(
                "Select Numeric Column",
                numeric
            )

            st.pyplot(
                dashboard.histogram(column)
            )

        categorical = list(
            cleaned_df.select_dtypes(
                exclude=["number"]
            ).columns
        )

        if categorical:

            column = st.selectbox(
                "Select Category Column",
                categorical
            )

            st.pyplot(
                dashboard.bar_chart(column)
            )
            # =====================================
# CHAT WITH AI
# =====================================

elif page == "Chat with AI":

    st.title("🤖 Chat with AI")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="chat_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        bot = DataChatBot(cleaned_df)

        question = st.text_input(
            "Ask a question about your data"
        )

        if question:

            answer = bot.answer(question)

            st.subheader("Answer")

            st.write(answer)


# =====================================
# SQL GENERATOR
# =====================================

elif page == "SQL Generator":

    st.title("🗄 SQL Generator")

    st.write("Generate SQL queries using plain English.")

    generator = SQLGenerator()

    question = st.text_input(
        "Enter your question"
    )

    if question:

        sql = generator.generate(question)

        st.subheader("Generated SQL")

        st.code(sql, language="sql")


# =====================================
# REPORTS
# =====================================

elif page == "Reports":

    st.title("📄 Reports")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="report_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        report = ReportGenerator(cleaned_df)

        summary = report.summary()

        st.subheader("Dataset Summary")

        st.write(summary)

        csv = cleaned_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇ Download Cleaned Dataset",
            data=csv,
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )


# =====================================
# RECOMMENDATIONS
# =====================================

elif page == "Recommendations":

    st.title("💡 AI Recommendations")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"],
        key="recommendation_upload"
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        df = load_csv(file_path)

        cleaner = DataCleaner(df)

        cleaned_df = cleaner.clean()

        engine = RecommendationEngine(cleaned_df)

        recommendations = engine.generate()

        st.success("Recommendations Generated")

        st.subheader("AI Suggestions")

        for recommendation in recommendations:

            st.info(recommendation)