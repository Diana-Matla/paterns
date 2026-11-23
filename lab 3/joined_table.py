class JoinedTable:

    def __init__(self, left_table, right_table, left_column, right_column):
        self.left_table = left_table
        self.right_table = right_table
        self.left_column = left_column
        self.right_column = right_column

    def execute(self):
        results = []

        for left_row in self.left_table.rows:
            left_value = left_row.values.get(self.left_column)

            for right_row in self.right_table.rows:
                right_value = right_row.values.get(self.right_column)

                if left_value == right_value:
                    joined_row = {}

                    for column, value in left_row.values.items():
                        joined_row[f"{self.left_table.name}.{column}"] = value

                    for column, value in right_row.values.items():
                        joined_row[f"{self.right_table.name}.{column}"] = value

                    results.append(joined_row)

        return results