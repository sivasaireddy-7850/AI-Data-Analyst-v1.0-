# recommendation.py
class RecommendationEngine:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def generate(self):

        recommendations = []

        # Missing Values
        missing = self.df.isnull().sum()

        for column, value in missing.items():

            if value > 0:

                recommendations.append(
                    f"'{column}' has {value} missing values."
                )

        # Duplicate Rows
        duplicates = self.df.duplicated().sum()

        if duplicates > 0:

            recommendations.append(
                f"Dataset contains {duplicates} duplicate rows."
            )

        # Numeric Columns
        numeric = list(
            self.df.select_dtypes(include="number").columns
        )

        if len(numeric) >= 2:

            recommendations.append(
                "Use Scatter Plot to compare numeric columns."
            )

            recommendations.append(
                "Use Correlation Matrix for relationship analysis."
            )

        elif len(numeric) == 1:

            recommendations.append(
                "Use Histogram or Box Plot."
            )

        # Categorical Columns
        categorical = list(
            self.df.select_dtypes(exclude="number").columns
        )

        if categorical:

            recommendations.append(
                "Use Bar Chart or Pie Chart for categorical columns."
            )

        if len(recommendations) == 0:

            recommendations.append(
                "Dataset looks clean and ready for analysis."
            )

        return recommendations