# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os, re
from sklearn.preprocessing import LabelEncoder
font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [12, 8]
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def Main():
    classification_df = pd.read_csv("classification.csv", low_memory=False)
    degradation_df = pd.read_csv("water_body.csv", low_memory=False)

    # pdegraders = degradation_df.iloc[4] + degradation_df.iloc[5]
    # print(pdegraders)

    for index, row in classification_df.iterrows():
        if row['Phylum'] == "Aenigmarchaeota":
            print(row.Phylum, index+3)

def KM():
    df = pd.read_csv("phylum.csv")
    label_encoder = LabelEncoder()
    df['label_column_encoded'] = label_encoder.fit_transform(df['Phylum'])


def skv():
    data = pd.read_csv("phylum.csv", low_memory=False)
    data = data.dropna()
    print(data)
    #exit()
    # data = {
    #     'Phylum': ['A', 'B', 'C', 'D'],
    #     'Species_ID': [1, 2, 3, 4],
    #     'Ocean': [10, 20, 15, 30],
    #     'Surface': [5, 10, 8, 12],
    #     'Waste': [2, 4, 3, 6]
    # }
    df = pd.DataFrame(data)

    # Drop non-numeric columns like Phylum and Species_ID if needed
    numeric_df = df.drop(['Phylum'], axis=1)

    # Standardize the numeric features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(numeric_df)

    # Perform KMeans Clustering
    kmeans = KMeans(n_clusters=6)  # Adjust the number of clusters as needed
    df['cluster'] = kmeans.fit_predict(scaled_features)

    # Plotting
    plt.figure(figsize=(8, 6))

    # Plot each cluster separately
    for cluster_label in df['cluster'].unique():
        cluster_data = df[df['cluster'] == cluster_label]
        plt.scatter(cluster_data['Ocean'], cluster_data['Surface'], label=f'Cluster {cluster_label}')

    # Plot cluster centers
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], marker='x', s=100, c='red',
                label='Cluster Centers')

    plt.xlabel('Ocean Abundance')
    plt.ylabel('Surface Abundance')
    plt.title('Clustered Data')
    plt.legend()
    #plt.grid(True)
    plt.savefig("Clustered.png", dpi=300)

if __name__ == "__main__":
    #Main()
    #KM()
    skv()
