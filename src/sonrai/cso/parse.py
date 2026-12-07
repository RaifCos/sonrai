from itertools import product
from math import prod

from sonrai.core.errors import UnexpectedResponseError

# Parse the CSO JSON Dataset into a single dictionary
def parse_dataset(doc: dict) -> list[dict]:

    # Data Parsing method (unique for each database?)
    try:
        ids, sizes = doc["id"], doc["size"]
        dims, values = doc["dimension"], doc["value"]
        axes = []
        for dim_id in ids:
            cat = dims[dim_id]["category"]
            labels = cat.get("label", {})
            index = cat.get("index")
            if index is None:
                codes = list(labels)
            elif isinstance(index, list):
                codes = index
            else:
                codes = sorted(index, key=index.get)
            axes.append([labels.get(c, c) for c in codes])
        names = [dims[i].get("label", i) for i in ids]

    # Input is not valid JSON
    except (KeyError, TypeError, AttributeError) as e:
        raise UnexpectedResponseError("Response is not a JSON dataset") from e

    # Catch data mismatch errors. 
    if [len(a) for a in axes] != list(sizes):
        raise UnexpectedResponseError("Dimension sizes do not match expected values")
    if isinstance(values, list) and len(values) != prod(sizes):
        raise UnexpectedResponseError("Actual entry count does not match expected table size")

    # Compile final dictionary of records
    records = []
    for pos, combo in enumerate(product(*axes)):
        v = values.get(str(pos)) if isinstance(values, dict) else values[pos]
        records.append({**dict(zip(names, combo)), "value": v})
    return records