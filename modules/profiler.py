"""
=========================================
AI DATA ANALYST
Data Profiling Module
=========================================
"""

import pandas as pd


class DataProfiler:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    # ------------------------------------
    # Generate Profile Report
    # ------------------------------------

    def profile(self):

        report = {}

        # Dataset Shape
        report["shape"] = self.df.shape
        report["rows"] = self.df.shape[0]
        report["columns"] = self.df.shape[1]

        # Duplicate Rows
        report["duplicate_rows"] = int(
            self.df.duplicated().sum()
        )

        # Missing Values
        report["missing_values"] = self.df.isnull().sum()

        # Data Types
        report["data_types"] = self.df.dtypes

        # Unique Values
        report["unique_values"] = self.df.nunique()

        # Memory Usage
        report["memory_usage_kb"] = round(
            self.df.memory_usage(deep=True).sum() / 1024,
            2
        )

        # Numeric Columns
        report["numeric_columns"] = list(
            self.df.select_dtypes(
                include=["number"]
            ).columns
        )

        # Categorical Columns
        report["categorical_columns"] = list(
            self.df.select_dtypes(
                exclude=["number"]
            ).columns
        )

        # Summary Statistics
        report["summary"] = (
            self.df.describe(include="all")
            .fillna("")
        )

        # Correlation Matrix
        numeric_df = self.df.select_dtypes(include=["number"])

        if not numeric_df.empty:
            report["correlation"] = numeric_df.corr()
        else:
            report["correlation"] = pd.DataFrame()

        return report

    # ------------------------------------
    # Column Summary
    # ------------------------------------

    def column_summary(self):

        summary = pd.DataFrame({

            "Column": self.df.columns,

            "Data Type": self.df.dtypes.astype(str),

            "Missing Values": self.df.isnull().sum().values,

            "Unique Values": self.df.nunique().values

        })

        return summary

    # ------------------------------------
    # Get Numeric Columns
    # ------------------------------------

    def get_numeric_columns(self):

        return list(

            self.df.select_dtypes(
                include=["number"]
            ).columns

        )

    # ------------------------------------
    # Get Categorical Columns
    # ------------------------------------

    def get_categorical_columns(self):

        return list(

            self.df.select_dtypes(
                exclude=["number"]
            ).columns

        )