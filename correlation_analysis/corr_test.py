import numpy as np
import pandas as pd
from master import Corr, dictMake, freq_non_deg
from collections import defaultdict
from collections import Counter
import matplotlib.pyplot as plt
font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)


def most_frequent_non_degrader_related_to_PDB(NDB, c_type):
    res_dict = freq_non_deg(NDB)

    filtered_dict = {k: v for k, v in res_dict.items() if v[1] >= 4}
    top_keys = list({k: v for k, v in res_dict.items() if v[1] >= 5}.keys())
    keys = list(filtered_dict.keys())
    values = [v[0] for v in filtered_dict.values()]

    from matplotlib.patches import Patch
    plt.rcParams["figure.figsize"] = [12, 10]
    plt.xticks(rotation=90)
    plt.bar([r"$\it{" + s.replace('_', ' ').capitalize() + "}$" for s in keys], values, color=['#390099' if value in top_keys else '#ff5400' for value in keys])
    # plt.errorbar(keys, values, yerr=[df[i].std() for i in keys], fmt="o", markersize=3, color="grey")
    plt.xlabel('Frequent interacting non-degrading bacteria genus with their correlation with PDB')
    plt.ylabel(f'Average Pearson correlation coefficient')
    plt.title('NDB that shows frequently interacting with PDB (at least with five distinct PDB)')
    plt.xlim(left=-1, right=len(keys) - 0.15)
    plt.xticks(fontstyle='italic')
    plt.tight_layout()
    legend_elements = [
        Patch(facecolor='#390099', label='Related to 6 different PDB'),
        Patch(facecolor='#ff5400', label='Related to at least 5 different PDB')
    ]
    plt.legend(handles=legend_elements)
    plt.savefig(f"{c_type}_frequent_corr_non-degraders_to_PDB.png", dpi=300)
    plt.savefig(f"{c_type}_frequent_corr_non-degraders_to_PDB.pdf")
    plt.close()


def highly_correlated_non_degraders_to_PDB(NDB, c_type, corr=0.95):
    if c_type == "zero":
        filtered_pf = {key: value for key, value in NDB.items() if -0.01 <= value <= 0.01}
    else:
        filtered_pf = {key: value for key, value in NDB.items() if value >= corr}
    keys = list(filtered_pf.keys())
    values = list(filtered_pf.values())

    plt.rcParams["figure.figsize"] = [16, 10]
    plt.xticks(rotation=90, fontsize=10, fontstyle='italic')
    plt.bar([r"$\it{" + s.replace('_', ' ').capitalize() + "}$" for s in keys], values, color="#0077b6")
    # plt.errorbar(keys, values, yerr=[df[i].std() for i in keys], fmt="o", markersize=3, color="grey")
    plt.xlabel(r'Non-degrading bacteria genus that shows high correlation with PDB ($r > {}$)'.format(corr))
    plt.ylabel(f'Average Pearson correlation coefficient')
    plt.title(f'NDB that shows highest correlation to PDB | Total {len(keys)}')
    plt.xlim(left=-1, right=len(keys) - 0.15)
    plt.tight_layout()
    plt.savefig(f"{c_type}_high_corr_non-degraders_to_PDB.png", dpi=300)
    plt.savefig(f"{c_type}_high_corr_non-degraders_to_PDB.pdf")
    plt.close()


def correlation_bar(corrType):
    pdb = Corr().bac_list(b_type="PDB")
    features, correlation = [], []
    for i, eachPDB in enumerate(pdb):
        df = pd.read_csv(f"plastic_degraders/{eachPDB}/correlation.csv")
        df = df.iloc[1:, :]
        pos_features = df[f'{corrType}_features'].dropna().to_list()
        pos_corr = df[f'{corrType}_corr'].dropna().to_list()
        features.extend(pos_features)
        correlation.extend(pos_corr)


    high_corr_degraders, freq_features = dictMake(features, correlation)
    print(high_corr_degraders)
    print(freq_features)
    most_frequent_non_degrader_related_to_PDB(freq_features, corrType)
    highly_correlated_non_degraders_to_PDB(high_corr_degraders, corrType)


def which_pdb(corrType):
    pdb = Corr().bac_list(b_type="PDB")
    features, correlation = [], []
    for i, eachPDB in enumerate(pdb):
        df = pd.read_csv(f"plastic_degraders/{eachPDB}/correlation.csv")
        df__ = df.iloc[1:, :]
        pos_features = df__[f'{corrType}_features'].dropna().to_list()
        pos_corr = df__[f'{corrType}_corr'].dropna().to_list()
        features.extend(pos_features)
        correlation.extend(pos_corr)



    high_corr_degraders, freq_features = dictMake(features, correlation)
    res_dict = freq_non_deg(freq_features)
    filtered_dict = {k: v for k, v in res_dict.items() if v[1] >= 4}
    top_keys = list({k: v for k, v in res_dict.items() if v[1] >= 5}.keys())

    fetch_df = pd.DataFrame(columns=['NDB', 'PDB', 'Correlation'])
    for i, j in filtered_dict.items():
        for eachPDB in pdb:
            df = pd.read_csv(f"plastic_degraders/{eachPDB}/correlation.csv")
            df__ = df.iloc[1:, :]
            for index, row in df__.iterrows():
                if row['posi_features'] == i:
                    #print(row['posi_features'], row['posi_corr'], eachPDB)
                    ith_data = [row['posi_features'], eachPDB, row['posi_corr']]
                    fetch_df.loc[len(fetch_df)] = ith_data
    fetch_df.to_csv("PDB_NDB_corr.csv", index=False)



if __name__ == "__main__":
    correlation_bar(corrType="posi")
    which_pdb(corrType="posi")

