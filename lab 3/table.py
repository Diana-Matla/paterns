
from column import Column
from row import Row


class Table:

    def __init__(self, name: str, columns: list):
        self.name = name
        self.columns = {column.name: column for column in columns}
        self.rows = []
        self.next_id = 1

    def insert(self, new_row: dict):

        # Знаходимо колонку первинного ключа
        primary_key_column = None

        for column_name, column in self.columns.items():
            if column.primary_key:
                if primary_key_column is not None:
                    raise ValueError("Table can have only one primary key")

                primary_key_column = column_name

        if primary_key_column is None:
            raise ValueError("Table must have a primary key")

        # Перевіряємо, чи всі передані колонки існують
        for key in new_row:
            if key not in self.columns:
                raise ValueError(f"There is no {key} column")

        # Перевіряємо, чи користувач не передав власний ID
        if primary_key_column in new_row:
            raise ValueError("Primary key is generated automatically")

        # Генеруємо ID
        new_row[primary_key_column] = self.next_id

        # Перевіряємо значення всіх колонок
        for column_name, column in self.columns.items():
            value = new_row.get(column_name)

            if not column.validate(value):
                raise ValueError(
                    f"Invalid value for column {column_name}: {value}"
                )
            
        self.validate_foreign_keys(new_row)
        # Створюємо об'єкт рядка
        new_row_object = Row(self.next_id, new_row.copy())

        self.next_id += 1
        self.rows.append(new_row_object)

        return new_row_object

    def select(self):
        return self.rows


    
    def update(self, key_value: int, new_values: dict):

        for column_name in new_values:
            if column_name not in self.columns:
                raise ValueError(f"There is no {column_name} column")

        for column_name, column in self.columns.items():
            if column.primary_key and column_name in new_values:
                raise ValueError("Primary key cannot be changed")

        for row in self.rows:
            if row.id == key_value:

                updated_values = row.values.copy()

                for column_name, value in new_values.items():
                    updated_values[column_name] = value

                for column_name, column in self.columns.items():
                    value = updated_values.get(column_name)

                    if not column.validate(value):
                        raise ValueError(
                            f"Invalid value for column {column_name}: {value}"
                        )
                    
                self.validate_foreign_keys(updated_values)
                row.values = updated_values
                return row

        raise ValueError(f"Row with id {key_value} does not exist")


    def delete(self, key_value: int):

        for row in self.rows:
            if row.id == key_value:
                self.rows.remove(row)
                return

        raise ValueError(f"Row with id {key_value} does not exist")


    def validate_foreign_keys(self, row_values):
        for column_name, column in self.columns.items():

            if column.foreign_key is not None:
                referenced_table_name, referenced_column_name = column.foreign_key

                referenced_table = self.database.get_table(referenced_table_name)

                value = row_values.get(column_name)

                if value is None:
                    continue

                value_exists = False

                for row in referenced_table.rows:
                    if row.values.get(referenced_column_name) == value:
                        value_exists = True
                        break

                if not value_exists:
                    raise ValueError(
                        f"Foreign key error: {value} does not exist "
                        f"in {referenced_table_name}.{referenced_column_name}"
                    )
