from row import Row


class SimpleQuery:

    def __init__(self, table):
        self.table = table
        self.selected_columns = None
        self.filter_conditions = []
        self.sort_column = None
        self.sort_reverse = False

    def select(self, columns: list):
        for column in columns:
            if column not in self.table.columns:
                raise ValueError(f"There is no {column} column")

        self.selected_columns = columns.copy()
        return self

    def where(self, column, operator, value):
        if column not in self.table.columns:
            raise ValueError(f"There is no {column} column")

        if operator not in ["=", "!=", ">", "<", ">=", "<="]:
            raise ValueError(f"Unsupported operator: {operator}")

        self.filter_conditions.append((column, operator, value))
        return self

    def order_by(self, column, reverse=False):
        if column not in self.table.columns:
            raise ValueError(f"There is no {column} column")

        self.sort_column = column
        self.sort_reverse = reverse
        return self

    def execute(self):
        results = []

        for row in self.table.rows:
            matches_all_conditions = True

            for column, operator, value in self.filter_conditions:
                row_value = row.values.get(column)

                if operator == "=" and row_value != value:
                    matches_all_conditions = False

                elif operator == "!=" and row_value == value:
                    matches_all_conditions = False

                elif operator == ">" and not (
                    row_value is not None and row_value > value
                ):
                    matches_all_conditions = False

                elif operator == "<" and not (
                    row_value is not None and row_value < value
                ):
                    matches_all_conditions = False

                elif operator == ">=" and not (
                    row_value is not None and row_value >= value
                ):
                    matches_all_conditions = False

                elif operator == "<=" and not (
                    row_value is not None and row_value <= value
                ):
                    matches_all_conditions = False

                if not matches_all_conditions:
                    break

            if matches_all_conditions:
                results.append(row)

        if self.sort_column is not None:
            results.sort(
                key=lambda row: (
                    row.values.get(self.sort_column) is None,
                    row.values.get(self.sort_column)
                ),
                reverse=self.sort_reverse
            )

        if self.selected_columns is not None:
            selected_results = []

            for row in results:
                row_data = {}

                for column in self.selected_columns:
                    row_data[column] = row.values.get(column)

                selected_results.append(Row(row.id, row_data))

            return selected_results

        return results