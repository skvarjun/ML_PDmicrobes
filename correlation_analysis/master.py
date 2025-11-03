import numpy as np
import pandas as pd
from scipy.stats import pearsonr
from collections import defaultdict


class Corr:
    def __init__(self, ):
        plastic_genus_df = pd.read_csv('../PDB_genus_regular.csv')
        self.platic_Degs = plastic_genus_df.iloc[0:-1, ].Genus.to_list()
        all_genus_df = pd.read_csv('../genus_normalized.csv')
        self.all_genus = all_genus_df['Genus'].to_list()

    def pearson(self, threshold):
        corrCo = pearsonr()
        return corrCo

    def bac_list(self, b_type):
        if b_type == "NDB":
            ndb = [item for item in self.all_genus if item not in self.pearson()]
            return ndb
        elif b_type == "PDB":
            return self.platic_Degs
        else:
            return self.all_genus


def dictMake(keys, values):
    key_values = defaultdict(list)
    for key, value in zip(keys, values):
        key_values[key].append(value)

    complete_dict = dict(key_values)
    average_dict = {key: sum(values) / len(values) for key, values in key_values.items()}
    return average_dict, complete_dict


def freq_non_deg(NDB):
    max_length = max(len(v) for v in NDB.values())
    for k, v in NDB.items():
        if len(v) < max_length:
            NDB[k] = v + [np.nan] * (max_length - len(v))

    df = pd.DataFrame(NDB)
    result_dict = {}
    for col in df.columns:
        avg_value = df[col].mean()
        non_nan_count = df[col].count()
        result_dict[col] = (avg_value, non_nan_count)
    return result_dict