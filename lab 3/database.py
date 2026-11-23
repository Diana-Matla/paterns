import copy

class Database():

    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance == None:
            cls._instance = super().__new__(cls) 
        return cls._instance

    def __init__(self, name: str):
        if not hasattr(self, "name"):
            self.name = name
            self.tables = {}
            self.database = None
            self.transaction_snapshot = None



    def create_table(self, table):

        if table.name in self.tables:
            raise ValueError(f"Table {table.name} already exists")

        for column_name, column in table.columns.items():
            if column.foreign_key is not None:

                referenced_table_name, referenced_column_name = column.foreign_key

                if referenced_table_name not in self.tables:
                    raise ValueError(
                        f"Table {referenced_table_name} does not exist"
                    )

                referenced_table = self.tables[referenced_table_name]

                if referenced_column_name not in referenced_table.columns:
                    raise ValueError(
                        f"Column {referenced_column_name} does not exist "
                        f"in table {referenced_table_name}"
                    )
        table.database = self
        self.tables[table.name] = table


    def get_table(self, table_name: str):
        if table_name not in self.tables:
            raise ValueError(f"Table {table_name} does not exist")

        return self.tables[table_name]

    def begin_transaction(self):
        if self.transaction_snapshot is not None:
            raise ValueError("Transaction is already active")

        self.transaction_snapshot = {
            table_name: {
                "rows": copy.deepcopy(table.rows),
                "next_id": table.next_id
            }
            for table_name, table in self.tables.items()
        }

    def commit(self):
        if self.transaction_snapshot is None:
            raise ValueError("There is no active transaction")

        self.transaction_snapshot = None

    def rollback(self):
        if self.transaction_snapshot is None:
            raise ValueError("There is no active transaction")

        for table_name, table_data in self.transaction_snapshot.items():
            table = self.tables[table_name]

            table.rows = table_data["rows"]
            table.next_id = table_data["next_id"]

        self.transaction_snapshot = None