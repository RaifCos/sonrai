from .errors import SonraiError

def to_dataframe(data):
    try:
        import pandas as pd
    except ImportError as e:
        raise SonraiError('Missing Package - You need pandas to use sonrai!') from e
    return pd.DataFrame.from_records(data)