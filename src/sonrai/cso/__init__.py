from .client import ClientCSO
from sonrai.core.errors import SonraiError
from sonrai.core.frames import to_dataframe

# Use CSO Client to fetch dataset.
def fetch_table(code, *, as_dataframe=True, language="en"):
    with ClientCSO() as client:
        rows = client.fetch_table(code, language)
    return to_dataframe(rows) if as_dataframe else rows

# Use CSO Client to fetch a table code that matches a given label.
def get_table_code(label):
    with ClientCSO() as c: 
        res = c.get_table_code(label)
        if not res:
            raise SonraiError(f"{label} is not a valid CSO dataset!")
        else:
            return res

# Use CSO Client to fetch all table codes and their labels.
def get_all_table_codes():
    with ClientCSO() as client:
        return client.get_all_table_codes()