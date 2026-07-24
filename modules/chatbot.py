# chatbot.py
import pandas as pd


class DataChatBot:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    def answer(self, question):

        question = question.lower()

        # Rows
        if "row" in question:

            return f"Dataset contains {self.df.shape[0]} rows."

        # Columns
        elif "column" in question:

            return list(self.df.columns)

        # Missing values
        elif "missing" in question:

            return self.df.isnull().sum()

        # Describe
        elif "describe" in question:

            return self.df.describe(include="all")

        # Mean
        elif "average" in question or "mean" in question:

            numeric = self.df.select_dtypes(include="number")

            return numeric.mean()

        # Maximum
        elif "maximum" in question or "max" in question:

            numeric = self.df.select_dtypes(include="number")

            return numeric.max()

        # Minimum
        elif "minimum" in question or "min" in question:

            numeric = self.df.select_dtypes(include="number")

            return numeric.min()

        # Data types
        elif "datatype" in question or "data type" in question:

            return self.df.dtypes

        else:

            return (
                "I don't understand the question.\n\n"
                "Try:\n"
                "- How many rows?\n"
                "- Show columns\n"
                "- Average values\n"
                "- Missing values\n"
                "- Describe dataset"
            )