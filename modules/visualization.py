# visualization.py
import matplotlib.pyplot as plt


class DataVisualizer:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def numeric_columns(self):
        return list(
            self.df.select_dtypes(include=["number"]).columns
        )

    def categorical_columns(self):
        return list(
            self.df.select_dtypes(exclude=["number"]).columns
        )

    def bar_chart(self, column):

        fig, ax = plt.subplots(figsize=(8,5))

        self.df[column].value_counts().plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(f"Bar Chart - {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Count")

        return fig

    def pie_chart(self, column):

        fig, ax = plt.subplots(figsize=(7,7))

        self.df[column].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax
        )

        ax.set_ylabel("")
        ax.set_title(f"Pie Chart - {column}")

        return fig

    def histogram(self, column):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.hist(self.df[column], bins=20)

        ax.set_title(f"Histogram - {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        return fig

    def line_chart(self, column):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.plot(self.df[column])

        ax.set_title(f"Line Chart - {column}")

        return fig

    def box_plot(self, column):

        fig, ax = plt.subplots(figsize=(6,5))

        ax.boxplot(self.df[column])

        ax.set_title(f"Box Plot - {column}")

        return fig

    def scatter_plot(self, x_column, y_column):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.scatter(
            self.df[x_column],
            self.df[y_column]
        )

        ax.set_xlabel(x_column)
        ax.set_ylabel(y_column)
        ax.set_title(f"{x_column} vs {y_column}")

        return fig