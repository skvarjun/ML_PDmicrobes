# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os, re
font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [8, 6]


def main(PDB):
    NPD, corr_with_PDB = [], []
    for eachPDB in PDB:
        df = pd.read_csv(f"plastic_degraders/{eachPDB}/correlation.csv")
        for index, row in df.iterrows():
            if row.iloc[0] == "Gemmobacter":
                NPD.append(eachPDB)
                corr_with_PDB.append(row.iloc[1])

    plt.rcParams["figure.figsize"] = [8, 6]
    plt.xticks(rotation=90, fontsize=12)
    plt.bar([r"${}$".format(s.replace('_', ' ').capitalize()) for s in NPD], corr_with_PDB, color="#0077b6")
    plt.xlabel(r'Plastic degrading bacteria genus that shows high correlation with PDB')
    plt.ylabel(f'Pearson correlation coefficient')
    plt.title(r'Correlation of $Gemmobacter$ and PDBS')
    plt.xlim(left=-1, right=len(NPD) - 0.15)
    plt.tight_layout()
    plt.savefig("corre_of_Gemmobacter_with_PDB.png", dpi=300)
    plt.show()



if __name__ == "__main__":
    plastic_genus_df = pd.read_csv('PDB_genus_regular.csv')
    platic_Degs = plastic_genus_df.iloc[0:-1, ].Genus.to_list()
    main(platic_Degs)
