
from column import Column
from table import Table


class TableBuilder:

    def __init__(self, name: str):
        self.name = name
        self.columns = []

    def add_column(
        self,
        name: str,
        datatype,
        nullable: bool = True,
        primary_key: bool = False,
        foreign_key: tuple | None = None
    ):

        column = Column(
            name,
            datatype,
            nullable,
            primary_key,
            foreign_key
        )

        self.columns.append(column)

        return self

    def build(self):
        return Table(self.name, self.columns)
