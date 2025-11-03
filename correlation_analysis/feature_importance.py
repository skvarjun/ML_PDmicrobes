# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

from matplotlib.font_manager import FontProperties
from sklearn import metrics
from lolopy.learners import RandomForestRegressor as LoLoRF
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
pd.set_option('display.max_columns', 9)
pd.set_option('display.width', 10000)
font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [6, 6]
from pathlib import Path

def FI_plot(fi_df, folder):
    fi_df = fi_df[fi_df['importances'] >= 0.01]

    fig, ax1 = plt.subplots()

    ax1.bar(fi_df['feature'].str.replace('_', ' ').str.capitalize(), fi_df['importances'], yerr=fi_df['std_dev'], capsize=5, alpha=0.7, color='skyblue')
    plt.setp(ax1.get_xticklabels(), fontproperties=FontProperties(style='italic'))
    ax1.set_title(f"FI | {folder}")
    ax1.set_ylabel("Mean accuracy decrease")
    ax1.tick_params(axis='x', labelrotation=0, labelsize=10)
    ax1.tick_params(axis='x', bottom=False, top=False, right=False, rotation=90)
    ax1.tick_params(axis='y', direction='in')
    #ax1.set_ylim(0, 0.15)
    #ax2 = ax1.twinx()
    #ax2.plot(range(0, len(feature_names)), df.drop(['D'], axis=1).std().tolist(), '--o', color="#2E4068", label="Standard deviation")
    #ax2.set_ylabel("Standard deviation")
    #ax2.tick_params(axis='x', labelrotation=0, labelsize=10)
    # ax2.tick_params(direction='in')
    fig.tight_layout()
    plt.savefig(f'plastic_degraders/{folder}/Feature_importances.pdf')
    plt.close()
    #plt.show()


def Feature_importances_LoLo_RF(df, PDB):
    y = df[PDB].to_numpy()
    X = df.drop([PDB], axis=1).to_numpy()

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LoLoRF()
    model.fit(X_train, y_train)
    LoLo_y_pred, LoLo_y_uncer = model.predict(X_test, return_std=True)
    result = permutation_importance(model, X_test, y_test, n_repeats=3, random_state=42)

    feature_names = df.drop([PDB], axis=1).columns.tolist()
    forest_importances = pd.DataFrame(data={'feature': feature_names, 'importances': result.importances_mean, 'std_dev': result.importances_std})
    forest_importances.to_csv(f'plastic_degraders/{PDB}/feature_importance.csv')

    FI_plot(forest_importances, PDB)
    return print(f"Task done : {PDB}")


if __name__ == '__main__':
    # plastic_genus_df = pd.read_csv('genus_plastic_norma_minmax.csv')
    # platic_Degs = plastic_genus_df.columns.str.lower().to_list()

    plastic_genus_df = pd.read_csv('PDB_genus_regular.csv')
    platic_Degs = plastic_genus_df.iloc[0:-1,].Genus.to_list()


    folders_without_file = []
    for folder in Path("/home/skvarjun/CMEE/Hao_project/sum_based_normalization/plastic_degraders").iterdir():
        if folder.is_dir():
            if not (folder / "feature_importance.csv").exists():
                folders_without_file.append(folder.name)

    for eachPDB in folders_without_file:
        PDB_df = pd.read_csv(f'plastic_degraders/{eachPDB}/{eachPDB}.csv', nrows=25)
        Feature_importances_LoLo_RF(PDB_df, PDB=eachPDB)

