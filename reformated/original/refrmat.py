# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os, re

font = {'family': 'serif',
        'weight': 'normal',
        'size': 12}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [12, 8]


def Main():
    data = pd.read_csv("../../Modified/Regular/OrginalOTU_S_M.tsv", sep='\t', low_memory=False, skiprows=0, nrows=4436)
    data = data.drop(['OTU_ID'], axis=1)
    data.columns = data.columns.str.replace(r'\.\d+', '')
    data.to_csv('water_body.csv', index=False)


if __name__ == "__main__":
    Main()
