import pandas as pd


def load_data(file_path):
    """
    Load a tabular dataset from CSV.
    """
    df = pd.read_csv(file_path)
    return df


def explore_data(df):
    """
    Display basic information about the dataset.
    """
    print("\n========== DATASET INFORMATION ==========")
    print(df.info())

    print("\n========== FIRST 5 ROWS ==========")
    print(df.head())

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATE ROWS ==========")
    print(df.duplicated().sum())


def remove_duplicates(df):
    """
    Remove duplicate rows.
    """
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]

    print(f"\nDuplicates Removed: {before - after}")

    return df


def separate_features_target(df, target_col=None):
    """
    Separate features and target variable dynamically.
    Uses target_col if provided; otherwise defaults to 'Survived' if present,
    or falls back to the last column in the DataFrame.
    """
    if target_col is None:
        target_col = "Survived" if "Survived" in df.columns else df.columns[-1]

    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in dataset columns: {list(df.columns)}")

    X = df.drop(target_col, axis=1)
    y = df[target_col]

    return X, y
