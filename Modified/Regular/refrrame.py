import pandas as pd

df = pd.read_csv('OrginalOTU_S_M.tsv', sep='\t', low_memory=False)

df_ = df.iloc[1:, 1:].reset_index(drop=True)

df_ = df_.fillna(0)
df_ = df_.astype(int)
df_.loc['summed_value'] = df_.sum(numeric_only=True)
df_.to_csv('OrginalOTU_S_M__.tsv.tsv', sep='\t', index=False)