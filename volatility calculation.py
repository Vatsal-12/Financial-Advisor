import os
import pandas as pd
import numpy as np
from sectors_list import sectors

output_dict = {}

for sector in sectors:
    folder_path=f"dataset/{sector}"
    for filename in os.listdir(folder_path):
        if filename.endswith(".csv"):
            filepath = os.path.join(folder_path, filename)
            stock_name = filename.replace(".csv", "")
            df = pd.read_csv(filepath, parse_dates=True, index_col=0)


            if df.empty or df['Open'].shape[0] < 2:
                print(f"{stock_name} skipped — not enough data after cleaning.")
                continue

            # Compute returns
            df['Daily Return (%)'] = df['Open'].pct_change() * 100
            df['Log Return (%)'] = np.log(df['Open'] / df['Open'].shift(1)) * 100
            # Volatility
            daily_vol = df['Daily Return (%)'].std()
            yearly_vol = daily_vol * np.sqrt(250)

            print(f"{stock_name} → Daily Vol: {daily_vol:.2f}%, Yearly Vol: {yearly_vol:.2f}%")

            output_dict[stock_name] = {
                'Daily Volatility (%)': daily_vol,
                'Yearly Volatility (%)': yearly_vol
            }

# Summary
summary_df = pd.DataFrame(output_dict).T
summary_df.to_csv("volatility_summary.csv")
