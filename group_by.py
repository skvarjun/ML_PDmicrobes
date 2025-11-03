# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
pd.set_option('display.max_columns', 6)
pd.set_option('display.width', 10000)
font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [8, 6]


def PLasticGenus():
    PDB_df = pd.read_csv("Modified/Regular/PlasticDegraderGenus_C_M.tsv", sep='\t', low_memory=False)
    otu_id = PDB_df.columns

    PDB_list = PDB_df.OTU_ID.str.capitalize().to_list()


    all_genus_df = pd.read_csv("genus_regular.csv")

    PDB_df = all_genus_df[all_genus_df['Genus'].isin(PDB_list + ['Sum'])].reset_index(drop=True)



    PDB_df.to_csv("PDB_genus_regular.csv", index=False)
    for col in PDB_df.columns[1:]:
        PDB_df[col] = pd.to_numeric(PDB_df[col], errors='coerce')

    normalization_factors = PDB_df.iloc[-1, 1:].values
    normalized_data = PDB_df.iloc[:-1, 1:].div(normalization_factors)
    normalized_data = pd.concat([PDB_df.iloc[0:-1, ]['Genus'], normalized_data], axis=1)
    normalized_data.columns = ['Genus'] + ['give water body details here as list']
    normalized_data.to_csv("PDB_genus_normalized.csv", index=False)



def Genus():
    df = pd.read_csv("reformated/normalized/Genus.csv", low_memory=False)
    df_with_out_sum_row = df.iloc[0:-1,]

    grouped_df_with_out_sum_row = df_with_out_sum_row.groupby('Genus').sum().reset_index()
    data = pd.concat([grouped_df_with_out_sum_row, df.iloc[-1].to_frame().T], axis=0, ignore_index=True)
    data.to_csv("genus_regular.csv", index=False)
    for col in data.columns[1:]:
        data[col] = pd.to_numeric(data[col], errors='coerce')

    normalization_factors = data.iloc[-1, 1:].values
    normalized_data = data.iloc[:-1, 1:].div(normalization_factors)
    normalized_data = pd.concat([data.iloc[0:-1,]['Genus'], normalized_data], axis=1)
    normalized_data.to_csv("genus_normalized.csv", index=False)


def Transpose_and_labeling():
    all_genus_df = pd.read_csv("genus_normalized.csv", header=0)
    all_genus_df_trans_df = all_genus_df.transpose()
    all_genus_df_trans_df.columns = all_genus_df_trans_df.iloc[0]
    all_genus_df_trans_df = all_genus_df_trans_df[1:].reset_index()
    all_genus_df_trans_df.rename(columns={'index': 'water-body'}, inplace=True)
    all_genus_df_trans_df['water-body'] = all_genus_df_trans_df['water-body'].str.replace(r'[0-9\.]', '', regex=True)
    all_genus_df_trans_df['water-body'] = all_genus_df_trans_df['water-body'].replace({'Ocean': 0, 'Waste': 1, 'Surface': 2})

    PDB_genus_df = pd.read_csv("PDB_genus_normalized.csv", header=0)
    PDB_genus_df.columns = PDB_genus_df.columns.str.replace(r'[0-9\.]', '', regex=True)
    PDB_genus_df.rename(columns={'Ocean': 0, 'Waste': 1, 'Surface': 2}, inplace=True)
    NPD_DF = all_genus_df_trans_df.drop(columns=PDB_genus_df.Genus)

    for index, row in PDB_genus_df.iterrows():
        eachPlaBac = PDB_genus_df['Genus'][index]

        master_df = NPD_DF.copy()
        master_df[eachPlaBac] = row.iloc[1:,].to_list()
        os.makedirs(f"plastic_degraders/{eachPlaBac}", exist_ok=True)
        master_df.to_csv(f"plastic_degraders/{eachPlaBac}/{eachPlaBac}.csv", index=False)



if __name__ == "__main__":
    #Genus()
    PLasticGenus()
    #Transpose_and_labeling()

