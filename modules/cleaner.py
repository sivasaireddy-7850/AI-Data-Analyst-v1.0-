# cleaner.py

import os
import pandas as pd
import numpy as np

CLEANED_FOLDER = "cleaned"


class DataCleaner:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

        os.makedirs(CLEANED_FOLDER, exist_ok=True)

        self.report = {
            "duplicates_removed": 0,
            "missing_values_filled": 0,
            "columns_renamed": 0,
            "numeric_columns": 0,
            "date_columns": 0
        }

    # -----------------------------
    # Standardize Column Names
    # -----------------------------
    def standardize_column_names(self):

        self.df.columns = (
            self.df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
            .str.replace("-", "_", regex=False)
        )

        self.report["columns_renamed"] = len(self.df.columns)

    # -----------------------------
    # Remove Duplicates
    # -----------------------------
    def remove_duplicates(self):

        before = len(self.df)

        self.df.drop_duplicates(inplace=True)

        after = len(self.df)

        self.report["duplicates_removed"] = before - after

    # -----------------------------
    # Convert Numeric Columns
    # -----------------------------
    def convert_numeric_columns(self):

        for column in self.df.columns:

            if self.df[column].dtype == object:

                converted = pd.to_numeric(
                    self.df[column],
                    errors="coerce"
                )

                # Convert only if most values are numeric
                if converted.notna().sum() >= len(converted) * 0.5:
                    self.df[column] = converted
                    self.report["numeric_columns"] += 1

    # -----------------------------
    # Convert Date Columns
    # -----------------------------
    def convert_date_columns(self):

        for column in self.df.columns:

            if "date" in column.lower():

                try:

                    self.df[column] = pd.to_datetime(
                        self.df[column],
                        errors="coerce"
                    )

                    self.report["date_columns"] += 1

                except Exception:
                    pass

    # -----------------------------
    # Fill Missing Values
    # -----------------------------
    def fill_missing_values(self):

        missing_before = self.df.isna().sum().sum()

        for column in self.df.columns:

            if pd.api.types.is_numeric_dtype(self.df[column]):

                median = self.df[column].median()

                self.df[column].fillna(
                    median,
                    inplace=True
                )

            else:

                mode = self.df[column].mode()

                if not mode.empty:

                    self.df[column].fillna(
                        mode.iloc[0],
                        inplace=True
                    )

                else:

                    self.df[column].fillna(
                        "",
                        inplace=True
                    )

        missing_after = self.df.isna().sum().sum()

        self.report["missing_values_filled"] = int(
            missing_before - missing_after
        )

    # -----------------------------
    # Remove Extra Spaces
    # -----------------------------
    def remove_extra_spaces(self):

        object_columns = self.df.select_dtypes(
            include=["object"]
        ).columns

        for column in object_columns:

            self.df[column] = (
                self.df[column]
                .astype(str)
                .str.strip()
            )

    # -----------------------------
    # Main Cleaning Function
    # -----------------------------
    def clean(self):

        self.standardize_column_names()

        self.remove_duplicates()

        self.convert_numeric_columns()

        self.convert_date_columns()

        self.fill_missing_values()

        self.remove_extra_spaces()

        return self.df

    # -----------------------------
    # Save Cleaned Data
    # -----------------------------
    def save(self, filename="cleaned_data.csv"):

        path = os.path.join(
            CLEANED_FOLDER,
            filename
        )

        self.df.to_csv(
            path,
            index=False
        )

        return path

    # -----------------------------
    # Report
    # -----------------------------
    def get_report(self):

        return self.report