# submissions/<username>/task2.py

import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """
    Load a CSV and return a pandas DataFrame.
    Requirements:
    - Must read the file at `path` using pandas.
    - Ensure the 'healthy' column is boolean dtype.
    """
    data = pd.read_csv(path)

    if data['healthy'].dtype != 'bool':
        raise ValueError("Healthy column has to be bool type")
    
    return data

    #### End of TO-DO 4 ####


def count_by_species(df: pd.DataFrame) -> pd.Series:
    """
    Return counts per species.
    Requirements:
    - Index: species
    - Values: integer counts
    - Sort primarily by count (descending); ties handled consistently.
    """

    return df.species.value_counts()

    #### End of TO-DO 5 ####


def average_weight_by_species(df: pd.DataFrame) -> pd.Series:
    """
    Return mean weight (kg) per species.
    Requirements:
    - Index: species
    - Values: float means
    - Sort descending by mean weight.
    """
    grouped_data = df.groupby('species')['weight_kg'].mean()
    grouped_data = grouped_data.sort_values(ascending=False)

    return grouped_data

    #### End of TO-DO 6 ####


def heaviest_n(df: pd.DataFrame, n: int) -> pd.DataFrame:
    """
    Return the top-n heaviest rows by 'weight_kg'.
    Requirements:
    - If n < 0, raise ValueError
    - Sort descending by weight_kg, tie-break by id ascending
    - Return DataFrame with reset index
    """
    if n < 0:
        raise ValueError("n has to be >= 0")

    df = df.sort_values('weight_kg', ascending=False).reset_index(drop=True)

    top_n_rows = df.head(n)

    return top_n_rows

    #### End of TO-DO 7 ####
