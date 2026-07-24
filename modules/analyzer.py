import pandas as pd


class DataAnalyzer:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def analyze(self):

        report = {}

        numeric_df = self.df.select_dtypes(include=["number"])

        report["shape"] = self.df.shape

        report["numeric_columns"] = list(numeric_df.columns)

        report["categorical_columns"] = list(
            self.df.select_dtypes(exclude=["number"]).columns
        )

        if not numeric_df.empty:

            report["mean"] = numeric_df.mean()
            report["median"] = numeric_df.median()
            report["std"] = numeric_df.std()
            report["min"] = numeric_df.min()
            report["max"] = numeric_df.max()
            report["correlation"] = numeric_df.corr()

        else:

            report["mean"] = pd.Series(dtype=float)
            report["median"] = pd.Series(dtype=float)
            report["std"] = pd.Series(dtype=float)
            report["min"] = pd.Series(dtype=float)
            report["max"] = pd.Series(dtype=float)
            report["correlation"] = pd.DataFrame()

        return report

    def correlation(self):

        numeric_df = self.df.select_dtypes(include=["number"])

        if numeric_df.empty:
            return pd.DataFrame()

        return numeric_df.corr()

    def generate_insights(self):

        insights = []

        numeric_df = self.df.select_dtypes(include=["number"])

        if numeric_df.empty:
            insights.append("No numeric columns found.")
            return insights

        for column in numeric_df.columns:

            insights.append(
                f"{column}: Average = {round(numeric_df[column].mean(), 2)}"
            )

            insights.append(
                f"{column}: Maximum = {numeric_df[column].max()}"
            )

            insights.append(
                f"{column}: Minimum = {numeric_df[column].min()}"
            )

        return insights