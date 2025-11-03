# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os, re
pd.set_option('display.max_columns', 20)
pd.set_option('display.width', 10000)
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [8, 6]
from collections import defaultdict


def main(PDB, NPD, eachCorr=0.5):
    corr_df = pd.DataFrame(columns=['plastic_degrader'] + NPD)

    for i, eachPBD in enumerate(PDB):
        df = pd.read_csv(f"plastic_degraders/{eachPBD}/{eachPBD}.csv")
        correlation_matrix = df.corr(method='pearson')[eachPBD].sort_values(ascending=False)
        corr_dict = correlation_matrix.to_dict()

        #filtered_data = {key: value for key, value in corr_dict.items() if value >= eachCorr or key == "water-body"}
        # df_corr_dict = corr_dict
        # if eachPBD in df_corr_dict:
        #     del df_corr_dict[eachPBD]
        #os.remove(f"plastic_degraders/{eachPBD}/{eachPBD}.png")

        selected_corr_features_df = pd.DataFrame()
        for eachCorr in [0.5, 0, -0.5]:
            if eachCorr == 0.5:
                plt.rcParams["figure.figsize"] = [8, 6]
                filtered_data = {key: value for key, value in corr_dict.items() if
                                 value >= eachCorr}
                c_type = "posi"
            elif eachCorr == 0:
                font = {'family': 'serif',
                        'weight': 'normal',
                        'size': 6}
                plt.rc('font', **font)
                plt.rcParams["figure.figsize"] = [14, 6]
                filtered_data = {key: value for key, value in corr_dict.items() if
                                 -0.010 <= value <= 0.010}
                c_type = "zero"
            elif eachCorr == -0.5:
                plt.rcParams["figure.figsize"] = [8, 6]
                filtered_data = {key: value for key, value in corr_dict.items() if
                                 value <= eachCorr}
                c_type = "nega"

            keys = list(filtered_data.keys())
            values = list(filtered_data.values())

            new_df = pd.DataFrame({f'{c_type}_features': keys, f'{c_type}_corr': values})
            selected_corr_features_df = pd.concat([selected_corr_features_df, new_df], axis=1)

            plt.xticks(rotation=90)
            plt.bar(keys, values, color="#219EBC")
            plt.errorbar(keys, values, yerr=[df[i].std() for i in keys], fmt="o", markersize=3, color="grey")
            plt.xlabel(r'Highly correlated non-degrading bacteria genus ($r > {}$)'.format(eachCorr))
            plt.ylabel(f'r of non-degraders\n with {eachPBD.capitalize()}')
            plt.title(r'Pearson correlation coefficient ($r$) PDB - {} and non-degraders'.format(eachPBD.capitalize()))
            plt.xlim(left=-1, right=len(keys) - 0.15)
            plt.tight_layout()
            plt.savefig(f"plastic_degraders/{eachPBD}/{c_type}_{eachPBD}.png", dpi=300)
            #plt.show()
            plt.close()

        selected_corr_features_df.to_csv(f"plastic_degraders/{eachPBD}/correlation.csv", index=False)
        corr_dict['plastic_degrader'] = eachPBD
        corr_df.loc[i] = corr_dict

    corr_df.to_csv("correlation_bw_PDB_and_NDs.csv", index=False)


def dictMake(keys, values):
    key_values = defaultdict(list)
    for key, value in zip(keys, values):
        key_values[key].append(value)

    complete_dict = dict(key_values)
    average_dict = {key: sum(values) / len(values) for key, values in key_values.items()}
    return average_dict, complete_dict


def most_frequent_non_degrader_related_to_PDB(NDB, c_type):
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

    filtered_dict = {k: v for k, v in result_dict.items() if v[1] >= 4}

    top_keys = list({k: v for k, v in result_dict.items() if v[1] >= 5}.keys())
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
    plt.xticks(rotation=90, fontsize=10)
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


def highly_correlated_non_degraders_to_PDB_and_PC(NDB):
    corrFrac, firstPC, datapoints = [0.1, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [], []
    data_avail = []
    for eachCorr in corrFrac:
        filtered_pf = {key: value for key, value in NDB.items() if value >= eachCorr}
        keys = list(filtered_pf.keys())
        values = list(filtered_pf.values())

        reg_df = pd.read_csv('../genus_normalized.csv')
        trans = reg_df.T
        trans.columns = trans.iloc[0]
        trans = trans[1:].reset_index(drop=True)
        trans['water-body'] = reg_df.drop(columns=['Genus']).columns.T
        trans['water-body'] = trans['water-body'].str.replace(r'[0-9\.]', '', regex=True)
        trans['water-body'] = trans['water-body'].replace({'Ocean': 0, 'Waste': 1, 'Surface': 2})
        trans = trans.drop(columns=[i for i in trans.columns if i not in keys] + ['water-body'])
        trans = trans.fillna(0)

        X = trans

        #data_rescaled = StandardScaler().fit_transform(X.to_numpy())
        data_nonscaled = X.to_numpy()
        pca = PCA().fit(data_nonscaled)
        projected_train_features = pca.transform(data_nonscaled)
        first_three = [i * 100 for i in pca.explained_variance_ratio_][0:1]
        print(f"Explained variance ratio in % - first PC : {first_three[0]:.4g}%, for data cols {len(X.columns)}")

        firstPC.append(first_three[0])
        datapoints.append(len(X.columns))
        zeros_count = (X == 0).sum().sum()
        non_zeros_count = (X != 0).sum().sum()
        data_avail.append((zeros_count / X.size) * 100)

        if first_three[0] > 70:
            X.to_csv(f"NDBs_whose_PC1_include_{first_three[0]:.4g}_variance.csv", index=False)
            score = projected_train_features[:, 0:2]
            coeff = np.transpose(pca.components_[0:2, :])
            #print(score)
            print(coeff)
    plt.plot(corrFrac, firstPC, '--o')
    for i, eachCorrFrac in enumerate(corrFrac):
        plt.text(corrFrac[i]-0.025, firstPC[i]+1.5, datapoints[i], c='r')
        plt.text(corrFrac[i], firstPC[i] - 2.5, f"{data_avail[i]:.4g}", c='b')
    plt.xlabel("Correlation")
    plt.ylabel("Variance of NDB included in first PC  (in %)")
    import matplotlib.patches as mpatches
    red_patch = mpatches.Patch(color='b', label='Percentage of zeros in data set')
    blue_patch = mpatches.Patch(color='r', label='Number of NDB in data set - columns')
    plt.legend(handles=[red_patch, blue_patch])
    plt.savefig(f"variance_included_in_first_PC_of_NDB.png", dpi=300)
    plt.savefig(f"variance_included_in_first_PC_of_NDB.pdf")
    #plt.show()


def CorrTrend(PDB, corr_type):
    features, correlation = [], []
    for i, eachPDB in enumerate(PDB):
        df = pd.read_csv(f"plastic_degraders/{eachPDB}/correlation.csv")
        features.extend(df.loc[df[f'{corr_type}_features'].notna() & (df[f'{corr_type}_features'] != eachPDB), f'{corr_type}_features'].tolist())
        correlation.extend(df.loc[df[f'{corr_type}_corr'].notna() & (df[f'{corr_type}_corr'] != eachPDB), f'{corr_type}_corr'].tolist())
    print(features)
    print(correlation)
    exit()
    high_corr_degraders, freq_features = dictMake(features, correlation)
    print(high_corr_degraders)
    print(freq_features)

    most_frequent_non_degrader_related_to_PDB(freq_features, corr_type)
    #highly_correlated_non_degraders_to_PDB(high_corr_degraders, corr_type)
    #highly_correlated_non_degraders_to_PDB_and_PC(high_corr_degraders)

    return print("Task done")


if __name__ == "__main__":
    plastic_genus_df = pd.read_csv('../PDB_genus_regular.csv')
    platic_Degs = plastic_genus_df.iloc[0:-1, ].Genus.to_list()
    all_genus_df = pd.read_csv('../genus_normalized.csv')
    all_genus = all_genus_df['Genus'].to_list()
    main(platic_Degs, all_genus)
    CorrTrend(platic_Degs, corr_type="posi")
