from abc import ABC, abstractmethod
from datetime import date, datetime

class DataType(ABC):
    @abstractmethod
    def validate (self, value):
        pass

class IntegerType(DataType):
    def validate (self, value):
        return isinstance(value, int) and not isinstance(value, bool)

class StringType(DataType):
    def validate(self, value):
        return isinstance(value, str)

class BooleanType(DataType):
    def validate(self, value):
        return isinstance(value, bool)

class DateType(DataType):
    def validate(self, value):
        return isinstance(value, date) and not isinstance(value, datetime)