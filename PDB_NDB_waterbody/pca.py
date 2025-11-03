# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os, re
from mpl_toolkits import mplot3d
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

pd.set_option('display.max_columns', 16)
pd.set_option('display.width', 10000)
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler, MinMaxScaler

font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [8, 6]


def imporant_contributer_in_PC_direct_PC_calc(incoming_df, B_type, evr):
    no_components = 2
    cov_vehicles = incoming_df.cov().to_numpy()
    A = incoming_df.to_numpy()
    [eigv, pcs] = np.linalg.eig(cov_vehicles)
    sorted_index = np.argsort(eigv)[::-1]
    eigv = eigv[sorted_index]
    pcs = pcs[:, sorted_index]
    # print(eigv)
    M = (A - np.mean(A.T, axis=1)).T
    projected_vehicles = np.dot(pcs.T, M).T
    projected_vehicles = pd.DataFrame(projected_vehicles[:, :no_components], columns=['PC1', 'PC2'])
    print(projected_vehicles)

    attrib = list(incoming_df)
    fig, axes = plt.subplots(2, 1, figsize=(10, 16))
    for i in range(2):
        pcdata = pd.Series(pcs[:, i], index=attrib)
        pcdata.plot(kind='barh', ax=axes[i], color='k', alpha=1)
        axes[i].set_title(r'{}st PC | Variance {:.2f}%'.format(i + 1, evr[i]), size='small')
    plt.suptitle(f"Important contributers in 1st and 2nd PC of {B_type}\n", fontweight='bold')
    plt.tight_layout()
    plt.savefig(f"{B_type}_impo_contributer.png")
    plt.close()

    return eigv, pcs


def PC_ana(PDB_df, NDB_df):
    y = PDB_df['water-body'].to_numpy()
    NDB = NDB_df.to_numpy()

    #NDB = MinMaxScaler().fit_transform(NDB)
    #NDB = StandardScaler().fit_transform(NDB)
    pca_NDB = PCA().fit(NDB)
    projected_features_of_NDB_as_PCs = pca_NDB.fit_transform(NDB) #projected_features_as_PCs[:, 0:2] => first 2 PC basis
    first_three_PCs_of_NDB = [i * 100 for i in pca_NDB.explained_variance_ratio_]
    print(f"NDB's explained variance in % - first 3 PC : {first_three_PCs_of_NDB[0:3]}%, for data cols ")
    coeff = np.transpose(pca_NDB.components_[0:2, :]) #component of each feature in 1st and 2nd PC as ex:16th feature; (np.array(coeff[16, 0], coeff[16, 1]))
    num_features_of_NDB = coeff.shape[0] #num. of features
    print("Number of features in PC of NDB is: ", num_features_of_NDB)




    PDB = PDB_df.drop(columns=['water-body']).to_numpy()
    #PDB = MinMaxScaler().fit_transform(PDB)
    #PDB = StandardScaler().fit_transform(PDB)
    pca_PDB = PCA().fit(PDB)
    projected_features_of_PDB_as_PCs = pca_PDB.fit_transform(PDB)  # projected_features_as_PCs[:, 0:2] => first 2 PC basis
    first_three_PCs_of_PDB = [i * 100 for i in pca_PDB.explained_variance_ratio_]
    print(f"PDB's explained variance in % - first 3 PC : {first_three_PCs_of_PDB[0:3]}%, for data cols ")
    coeff = np.transpose(pca_PDB.components_[0:2, :])  # component of each feature in 1st and 2nd PC as ex:16th feature; (np.array(coeff[16, 0], coeff[16, 1]))
    num_features_of_PDB = coeff.shape[0]  # num. of features
    print("Number of features in PC of NDB is: ", num_features_of_PDB)


    # imporant_contributer_in_PC_direct_PC_calc(NDB_df, B_type="NDB", evr=first_three_PCs_of_NDB)
    # imporant_contributer_in_PC_direct_PC_calc(PDB_df.drop(columns=['water-body']), B_type="PDB", evr=first_three_PCs_of_PDB)

    #X = pd.DataFrame({'PC1_of_NDB':projected_features_of_NDB_as_PCs[:, 0], 'PC1_of_PDB':projected_features_of_PDB_as_PCs[:, 0]}).to_numpy()

    X = np.concatenate((projected_features_of_NDB_as_PCs, projected_features_of_PDB_as_PCs), axis=1)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

    model = KNeighborsClassifier(n_neighbors=3, weights='distance', metric='chebyshev')
    model.fit(X_train, y_train)

    y_score = model.predict_proba(X_test)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print("Accuracy:", accuracy)

    wb_labels = {'Ocean': 0, 'Waste': 1, 'Surface': 2}
    probability = []
    water_body = []
    for row in y_score:
        max_index = np.argmax(row)
        probability.append(max(row))
        water_body.append(list(wb_labels.keys())[max_index])

    i = 0
    j = 30
    sc = plt.scatter(X_test[:, i], X_test[:, j], c=[wb_labels[item] for item in water_body])
    plt.xlabel(f"PC1 of NDB that  that captured {first_three_PCs_of_NDB[i]:.4g}% variance of NDB")
    plt.ylabel(f"PC1 of PDB that captured {first_three_PCs_of_PDB[j-30]:.4g}% variance of PDB")
    plt.colorbar(sc, pad=0.1)
    plt.xlim(-0.010, 0.02)
    plt.ylim(-0.000004, 0.000002)
    plt.legend(handles=sc.legend_elements()[0], labels=['Ocean', 'Waste', 'Surface'])
    plt.title(f"Model: KNeighborsClassifier | Accuracy :{accuracy:.2f}")
    plt.grid()
    plt.tight_layout()
    plt.savefig("2d.png", dpi=300)
    plt.savefig("2d.pdf")
    plt.close()
    # exit()

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    scatter = ax.scatter(X_test[:, i], X_test[:, j], X_test[:, j+1], c=[wb_labels[item] for item in water_body], cmap='viridis')
    color_bar = fig.colorbar(scatter, ax=ax, shrink=0.5, aspect=5)
    color_bar.set_label('Value')
    ax.set_xlabel('PC1 from NDB')
    ax.set_ylabel('PC1 from PDB')
    ax.set_zlabel('PC2 from PDB')
    ax.set_xlim(-0.015, 0.02)
    ax.set_ylim(-0.000004, 0.000002)
    ax.set_zlim(-0.032, 0.035)
    plt.savefig('3d.png', dpi=300)
    plt.savefig('3d.pdf')
    plt.show()

    print(pd.DataFrame([X_test[:, i], X_test[:, j], X_test[:, j+1], water_body, probability, [wb_labels[item] for item in water_body]]))



if __name__ == "__main__":
    pdb_genus_df = pd.read_csv('../PDB_genus_normalized.csv')
    plastic_genus_df = pdb_genus_df.iloc[0:-1, ].T
    plastic_genus_df.columns = plastic_genus_df.iloc[0]
    plastic_genus_df = plastic_genus_df[1:].reset_index(drop=True).fillna(0)
    plastic_genus_df['water-body'] = pdb_genus_df.drop(columns=['Genus']).columns.T
    plastic_genus_df['water-body'] = plastic_genus_df['water-body'].str.replace(r'[0-9\.]', '', regex=True)
    plastic_genus_df['water-body'] = plastic_genus_df['water-body'].replace({'Ocean': 0, 'Waste': 1, 'Surface': 2})


    NDB_genus_df = pd.read_csv('../correlation_analysis/NDBs_whose_PC1_include_75.15_variance.csv')
    # ND_gen_df = pd.read_csv('../genus_normalized.csv')
    # all_genus_df = ND_gen_df.iloc[0:-1, ].T
    # all_genus_df.columns = all_genus_df.iloc[0]
    # NDB_genus_df = all_genus_df[1:].reset_index(drop=True).fillna(0).drop(columns=plastic_genus_df.iloc[:, :-1].columns)

    PC_ana(plastic_genus_df, NDB_genus_df)