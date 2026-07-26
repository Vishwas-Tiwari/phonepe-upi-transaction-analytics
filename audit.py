import pandas as pd
import json
import numpy as np

files = [
    '/Users/vishwastiwari/Documents/DA_project/archive/upi_transaction_insights_dataset.csv',
    '/Users/vishwastiwari/Documents/DA_project/archive/upi_transactions_2024.csv'
]

out = {}

for f in files:
    try:
        df = pd.read_csv(f)
        file_name = f.split('/')[-1]
        
        info = {
            'Number of Rows': len(df),
            'Number of Columns': len(df.columns),
            'Column Names': list(df.columns),
            'Data Types': {k: str(v) for k, v in df.dtypes.items()},
            'Duplicate Rows': int(df.duplicated().sum()),
            'Columns': {}
        }
        
        for col in df.columns:
            col_data = df[col]
            missing_count = int(col_data.isna().sum())
            null_pct = round(missing_count / len(df) * 100, 2)
            unique_count = int(col_data.nunique())
            example_val = str(col_data.dropna().iloc[0]) if not col_data.dropna().empty else None
            
            # Simple outlier check for numeric
            outliers = None
            if pd.api.types.is_numeric_dtype(col_data):
                q1 = col_data.quantile(0.25)
                q3 = col_data.quantile(0.75)
                iqr = q3 - q1
                lower = q1 - 1.5 * iqr
                upper = q3 + 1.5 * iqr
                outliers = int(((col_data < lower) | (col_data > upper)).sum())
            
            info['Columns'][col] = {
                'Unique Values': unique_count,
                'Missing Values': missing_count,
                'Null Percentage': null_pct,
                'Example Value': example_val,
                'Outliers': outliers,
            }
        
        out[file_name] = info
    except Exception as e:
        out[f] = str(e)

with open('/Users/vishwastiwari/Documents/DA_project/archive/audit_out.json', 'w') as fh:
    json.dump(out, fh, indent=2)
