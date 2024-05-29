import pandas as pd

# Load the data from the TSV file
file_path = '/Users/richardlei/Desktop/Modified/OrginalOTU_S_M.tsv'
df = pd.read_csv(file_path, sep='\t')

# Ensure all data that should be numeric is numeric
for col in df.columns[1:]:  # Assuming the first column is not numeric (like an ID or name)
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Extract the last row to use for normalization
normalization_factors = df.iloc[-1, 1:].values

# Normalize all data excluding the last row
normalized_data = df.iloc[:-1, 1:].div(normalization_factors)

# Include the non-numeric data (like IDs or names) and the last row
normalized_df = pd.concat([df.iloc[:-1, 0], normalized_data], axis=1)
normalized_df = pd.concat([normalized_df, df.iloc[[-1]]], axis=0)

# Output file path
output_path = '/Users/richardlei/Desktop/Modified/OrginalOTU_S_M_N.tsv'

# Save the normalized data to a new TSV file
normalized_df.to_csv(output_path, sep='\t', index=False)

print(f"Normalized file saved as: {output_path}")
