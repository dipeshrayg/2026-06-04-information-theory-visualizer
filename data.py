# -*- coding: utf-8 -*-

import pandas as pd

def load_data(file_path):
    """
    Load data from a CSV file into a Pandas DataFrame.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pd.DataFrame: A Pandas DataFrame containing the loaded data.
    """
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error loading data from {file_path}: {e}")
        return pd.DataFrame()

def preprocess_data(df):
    """
    Perform basic preprocessing on the input DataFrame.

    Args:
        df (pd.DataFrame): The original DataFrame.

    Returns:
        pd.DataFrame: A cleaned and preprocessed DataFrame.
    """
    try:
        # Drop rows with missing values
        df = df.dropna()
        
        # Convert categorical columns to category type, if any
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].astype('category')
        
        return df
    except Exception as e:
        print(f"Error preprocessing data: {e}")
        return pd.DataFrame()

def filter_data_by_entropy(df, entropy_threshold):
    """
    Filter the data based on an entropy threshold.

    Args:
        df (pd.DataFrame): Input data.
        entropy_threshold (float): The entropy threshold for filtering.

    Returns:
        pd.DataFrame: Filtered DataFrame.
    """
    try:
        if 'entropy' not in df.columns:
            raise ValueError("Column 'entropy' does not exist in the provided DataFrame.")
        
        filtered_df = df[df['entropy'] >= entropy_threshold]
        return filtered_df
    except Exception as e:
        print(f"Error filtering data by entropy: {e}")
        return pd.DataFrame()

def aggregate_data(df, group_by_column, value_column):
    """
    Aggregate data by a specified column.

    Args:
        df (pd.DataFrame): Input data.
        group_by_column (str): The column to group by.
        value_column (str): The column to aggregate.

    Returns:
        pd.DataFrame: Aggregated DataFrame.
    """
    try:
        aggregated_df = df.groupby(group_by_column)[value_column].sum().reset_index()
        return aggregated_df
    except Exception as e:
        print(f"Error aggregating data: {e}")
        return pd.DataFrame()

# Example usage (for testing purposes):
if __name__ == "__main__":
    # Example CSV file path
    file_path = "data/sample_data.csv"

    # Load data
    data = load_data(file_path)
    print("Loaded Data:")
    print(data)

    # Preprocess data
    processed_data = preprocess_data(data)
    print("Preprocessed Data:")
    print(processed_data)

    # Filter data
    filtered_data = filter_data_by_entropy(processed_data, 0.5)
    print("Filtered Data:")
    print(filtered_data)

    # Aggregate data
    aggregated_data = aggregate_data(processed_data, 'category', 'value')
    print("Aggregated Data:")
    print(aggregated_data)