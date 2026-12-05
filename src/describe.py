"""Helpers for describing the size and structure of the raw data files."""

import pandas as pd

TRANSACTION_MEANING = {
    "DATE": "Date of the transaction",
    "STORE_NBR": "Store where the transaction took place",
    "LYLTY_CARD_NBR": "Loyalty card number of the customer",
    "TXN_ID": "Transaction identifier",
    "PROD_NBR": "Product number",
    "PROD_NAME": "Product name, including the pack size",
    "PROD_QTY": "Number of packs bought in the record",
    "TOT_SALES": "Dollars spent on the record",
}

CUSTOMER_MEANING = {
    "LYLTY_CARD_NBR": "Loyalty card number, used to join the two files",
    "LIFESTAGE": "Life stage of the customer (7 groups)",
    "PREMIUM_CUSTOMER": "Customer tier: Budget, Mainstream or Premium",
}


def column_kind(series: pd.Series) -> str:
    """Return a plain-language type for a column.

    Parameters
    ----------
    series : pd.Series
        The column to classify.

    Returns
    -------
    str
        One of "date", "integer", "decimal" or "text".
    """
    if pd.api.types.is_datetime64_any_dtype(series):
        return "date"
    if pd.api.types.is_integer_dtype(series):
        return "integer"
    if pd.api.types.is_float_dtype(series):
        return "decimal"
    return "text"


def variable_table(df: pd.DataFrame, meaning: dict) -> pd.DataFrame:
    """Build a table listing each column's type and meaning.

    Parameters
    ----------
    df : pd.DataFrame
        The data file to describe.
    meaning : dict
        Maps each column name to a short description.

    Returns
    -------
    pd.DataFrame
        One row per column, indexed by variable name, with the columns
        "Type in file" and "Meaning".

    Raises
    ------
    ValueError
        If the columns of `df` do not match the keys of `meaning`.
    """
    if list(df.columns) != list(meaning):
        raise ValueError(
            f"Columns {list(df.columns)} do not match the described columns {list(meaning)}"
        )
    return pd.DataFrame(
        {
            "Variable": df.columns,
            "Type in file": [column_kind(df[c]) for c in df.columns],
            "Meaning": [meaning[c] for c in df.columns],
        }
    ).set_index("Variable")