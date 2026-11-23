from data_types import DataType

class Column():
    def __init__(self, name:str, datatype:DataType, nullable:bool = True, primary_key:bool = False, foreign_key: tuple | None = None):
        self.name = name
        self.datatype = datatype 
        self.nullable = nullable
        self.primary_key = primary_key
        self.foreign_key = foreign_key

    def validate(self, value):
        if value is None:
            return self.nullable

        return self.datatype.validate(value)