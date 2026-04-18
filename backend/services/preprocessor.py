import pandas as pd
import numpy as np

def preprocess_data(df: pd.DataFrame, target_column: str, sensitive_attributes: list) -> tuple[pd.DataFrame, list[str]]:
    log = []
    
    # 1. Validate columns
    missing_cols = [col for col in sensitive_attributes + [target_column] if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Columns not found in dataset: {missing_cols}")
        
    # 2. Drop rows where target is null
    initial_rows = len(df)
    df = df.dropna(subset=[target_column])
    dropped_rows = initial_rows - len(df)
    if dropped_rows > 0:
        log.append(f"Dropped {dropped_rows} rows with missing target values '{target_column}'")
        
    # 3. Fill missing values
    for col in df.columns:
        if col == target_column:
            continue
            
        missing_count = df[col].isnull().sum()
        if missing_count > 0:
            if pd.api.types.is_numeric_dtype(df[col]):
                median_val = df[col].median()
                df[col] = df[col].fillna(median_val)
                log.append(f"Filled {missing_count} missing values in numeric column '{col}' with median {median_val:.2f}")
            else:
                mode_val = df[col].mode()[0]
                df[col] = df[col].fillna(mode_val)
                log.append(f"Filled {missing_count} missing values in categorical column '{col}' with mode '{mode_val}'")
                
    # 4. Encode categorical columns (except sensitive attributes potentially)
    for col in df.columns:
        if col != target_column and col not in sensitive_attributes:
            if not pd.api.types.is_numeric_dtype(df[col]):
                df[col] = pd.Categorical(df[col]).codes
                log.append(f"Encoded categorical column '{col}' to numeric")
                
    return df, log
