# sonrai

sonrai (from the irish word Sonraí) is an open source Python package that allows programmers and developers to easily access and retrieve data from various, publically available, Irish datasets. 

## Setup
TBA - first version to be published!

## Usage
TBA - Need to decide on a set foundation for all databases

## Example
```python
from sonrai import cso

DATASET = "Private Vehicles"

# Get Central Statistics Office (CSO) Table Code for DATASET
matches = cso.get_table_code(DATASET)
code = matches[0]["code"]

# Use CSO Table Code to retrieve data
df = cso.retrieve_table(code)
print(df.head)
```
