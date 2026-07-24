# sql_generator.py
class SQLGenerator:

    def generate(self, question):

        question = question.lower()

        if "all" in question:
            return "SELECT * FROM table_name;"

        elif "count" in question:
            return "SELECT COUNT(*) FROM table_name;"

        elif "average" in question or "avg" in question:
            return "SELECT AVG(column_name) FROM table_name;"

        elif "maximum" in question or "max" in question:
            return "SELECT MAX(column_name) FROM table_name;"

        elif "minimum" in question or "min" in question:
            return "SELECT MIN(column_name) FROM table_name;"

        elif "sum" in question:
            return "SELECT SUM(column_name) FROM table_name;"

        elif "salary" in question and "greater" in question:
            return (
                "SELECT * FROM table_name "
                "WHERE salary > value;"
            )

        elif "order by" in question:
            return (
                "SELECT * FROM table_name "
                "ORDER BY column_name;"
            )

        elif "group by" in question:
            return (
                "SELECT column_name, COUNT(*) "
                "FROM table_name "
                "GROUP BY column_name;"
            )

        else:
            return (
                "-- Unable to generate SQL.\n"
                "-- Please ask a SQL-related question."
            )