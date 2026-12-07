from .client import ClientCSO
from sonrai.core.errors import SonraiError
from sonrai.core.frames import to_dataframe

# Searching the CSO for the Table Code that matches the title given
def search(text):
    with ClientCSO() as c: 
        res = c.search(text)
        if not res:
            raise SonraiError(f"{text} is not a valid CSO dataset!")
        else:
            return res

# Retrieve data from a given CSO Tabe Code and format as a table
def table(code, *, as_dataframe=True, language="en"):
    with ClientCSO() as c:
        rows = c.table(code, language)
    return to_dataframe(rows) if as_dataframe else rows

# Return all Table Codes and corresponding labels
def collection():
    with ClientCSO() as c:
        return c.collection()