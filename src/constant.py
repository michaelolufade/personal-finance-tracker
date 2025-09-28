class ClassProperty:
    def __init__(self, f):
        self.f = f

    def __get__(self, obj, owner):
        return self.f(owner)
    
    
class BaseConstant:
    @ClassProperty
    def ALL(cls):
        return [value for name, value in vars(cls).items()
                if not name.startswith('_') and name.isupper()]


class TransactionType(BaseConstant):
    EXPENSES = "expenses"
    INCOME = "income"


class Command(BaseConstant):
    GENERATE_REPORT = "generate-report"
    ADD = "add"
    DELETE = "delete"

