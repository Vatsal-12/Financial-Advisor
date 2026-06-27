import os
import pandas as pd
import numpy as np


def compute_covariance_and_correlation(folder_path):
    returns_dict = {}
    for file in os.listdir(folder_path):
        if file.endswith('.csv'):
            stock_name = file.replace('.csv', '')
            file_path = os.path.join(folder_path, file)

            # Read CSV
            df = pd.read_csv(file_path)

            # Skip if 'Open' column missing
            if 'Open' not in df.columns:
                print(f"Skipping {stock_name} — 'Open' not found.")
                continue

            # Compute daily return
            df['Daily Return'] = df['Open'].pct_change()

            # Drop NaNs from return calc
            df = df.dropna(subset=['Daily Return'])

            # Drop duplicate dates if any
            if df.index.duplicated().any():
                print(f"Duplicate dates found in {stock_name}. Removing duplicates.")
                df = df[~df.index.duplicated(keep='first')]

            # Skip if empty
            if df.empty:
                print(f"Skipping {stock_name} — empty after return calc.")
                continue

            # Add cleaned return series to dictionary
            returns_dict[stock_name] = df['Daily Return']

    # Combine all stock returns into one DataFrame
    returns_df = pd.DataFrame(returns_dict)

    # Drop any dates where one or more stocks have missing data
    returns_df = returns_df.dropna()

    # Compute and print covariance matrix
    cov_matrix = returns_df.cov()

    # Compute and print correlation matrix
    corr_matrix = returns_df.corr()

        
    return cov_matrix, corr_matrix
