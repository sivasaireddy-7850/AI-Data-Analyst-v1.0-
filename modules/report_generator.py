# report_generator.py
import pandas as pd


class ReportGenerator:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def summary(self):

        report = {
            "Rows": self.df.shape[0],
            "Columns": self.df.shape[1],
            "Missing Values": self.df.isnull().sum().sum(),
            "Duplicate Rows": self.df.duplicated().sum()
        }

        return report

    def excel_data(self):

        return self.df