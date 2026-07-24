# dashboard.py
import matplotlib.pyplot as plt


class Dashboard:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def get_metrics(self):

        metrics = {}

        metrics["rows"] = self.df.shape[0]
        metrics["columns"] = self.df.shape[1]
        metrics["missing"] = self.df.isnull().sum().sum()
        metrics["duplicates"] = self.df.duplicated().sum()

        return metrics

    def numeric_columns(self):

        return list(
            self.df.select_dtypes(include=["number"]).columns
        )

    def bar_chart(self, column):

        fig, ax = plt.subplots(figsize=(8,5))

        self.df[column].value_counts().head(10).plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(column)

        return fig

    def histogram(self, column):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.hist(self.df[column], bins=20)

        ax.set_title(column)

        return fig