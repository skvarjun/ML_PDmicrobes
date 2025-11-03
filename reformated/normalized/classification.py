# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import re
pd.set_option('display.max_columns', 18)
pd.set_option('display.width', 10000)
font = {'family': 'serif',
        'weight': 'normal',
        'size': 16}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [14, 10]


def Levels(eachLevel):
    df = pd.read_csv("../../Modified/Regular/OrginalOTU_S_M.tsv", sep='\t', low_memory=False)
    cat_df = pd.read_csv('classification.csv', header=0)
    cat_df.index = cat_df.index + 1
    pure_df = pd.concat([cat_df[eachLevel], df.iloc[1:-1, 1:]], axis=1)
    pure_df_NA_devoid = pure_df[~pure_df[eachLevel].str.contains('Not available', na=False)]
    pure_df_NA_devoid_numeric = pure_df_NA_devoid.apply(pd.to_numeric, errors='coerce')
    # print(pure_df_NA_devoid)
    # exit()
    sum_row = pure_df_NA_devoid_numeric.drop(columns=[eachLevel], axis=1).sum().to_frame().T
    # sum_row.insert(0, 'Sum', sum_row.to_list())
    # sum_row.Genus = ['Sum']
    # pure_df = pd.concat([df, sum_row])
    # df_new = main_df.groupby(eachLevel)[eachCol].sum()
    pure_df_NA_devoid_numeric = pure_df_NA_devoid_numeric.drop(columns=[eachLevel])
    final_df_with_summed_row = pd.concat([pure_df_NA_devoid_numeric, sum_row], axis=0)
    final_df_with_summed_row_with_genus = pd.concat([pure_df_NA_devoid[eachLevel], final_df_with_summed_row], axis=1)
    final_df = final_df_with_summed_row_with_genus.fillna('Sum').reset_index(drop=True)

    row_to_move = final_df.loc[0]
    final_df = final_df.drop(0)
    final_df = pd.concat([final_df, row_to_move.to_frame().T], ignore_index=True)

    final_df.to_csv(f'{eachLevel}.csv', index=False)
    print(f"{eachLevel} has been saved as '{eachLevel}.csv'")
    return True

def classification(norm_data):
    norm_data = norm_data.iloc[1:-1, 0:]
    norm_data.columns = range(1, len(norm_data.columns) + 1)


    d, p, c, o, f, g, s = [], [], [], [], [], [], []
    for index, row in norm_data[1].items():
        #row = row.strip().split()
        row = str(row).strip().split()
        Domain = [dom for dom in row if dom.startswith("d__")]
        Phylum = [phy for phy in row if phy.startswith("p__")]
        Class = [cls for cls in row if cls.startswith("c__")]
        Order = [ord for ord in row if ord.startswith("o__")]
        Family = [fam for fam in row if fam.startswith("f__")]
        Genus = [gen for gen in row if gen.startswith("g__")]
        Species = [sps for sps in row if sps.startswith("s__")]


        if not Domain:
            Domain = "Not available"
        else:
            Domain = Domain[0]
            Domain = Domain.replace("d__", "").replace("_", " ").replace(";", "").replace(",", "")
            Domain = re.sub('[  ]', '_', Domain)
        d.append(Domain)

        if not Phylum:
            Phylum = "Not available"
        else:
            Phylum = Phylum[0]
            Phylum = Phylum.replace("p__", "").replace("_", " ").replace(";", "").replace(",", "")
            Phylum = re.sub('[  ]', '_', Phylum)
        p.append(Phylum)

        if not Class:
            Class = "Not available"
        else:
            Class = Class[0]
            Class = Class.replace("c__", "").replace("_", " ").replace(";", "").replace(",", "")
            Class = re.sub('[  ]', '_', Class)
        c.append(Class)

        if not Order:
            Order = "Not available"
        else:
            Order = Order[0]
            Order = Order.replace("o__", "").replace("_", " ").replace(";", "").replace(",", "")
            Order = re.sub('[  ]', '_', Order)
        o.append(Order)

        if not Family:
            Family = "Not available"
        else:
            Family = Family[0]
            Family = Family.replace("f__", "").replace("_", " ").replace(";", "").replace(",", "")
            Family = re.sub('[  ]', '_', Family)
        f.append(Family)

        if not Genus:
            Genus = "Not available"
        else:
            Genus = Genus[0]
            Genus = Genus.replace("g__", "").replace("_", " ").replace(";", "").replace(",", "")
            Genus = re.sub('[  ]', '_', Genus)
        g.append(Genus)

        if not Species:
            Species = "Not available"
        else:
            Species = Species[0]
            Species = Species.replace("s__", "").replace("_", " ").replace(";", "").replace(",", "")
            Species = re.sub('[  ]', '_', Species)
        s.append(Species)

    # d = [None] + d[1:]
    # p = [None] + p[1:]
    # c = [None] + c[1:]
    # o = [None] + o[1:]
    # f = [None] + f[1:]
    # g = [None] + g[1:]
    # s = [None] + s[1:]
    data = pd.DataFrame(dict(zip(['Domain', 'Phylum', 'Class', 'Order', 'Family', 'Genus', 'Species'], [d, p, c, o, f, g, s])))
    data.to_csv('classification.csv', index=False)


def Original():
    main_file_path = "../../Modified/Regular/OrginalOTU_S_M.tsv"
    df = pd.read_csv(main_file_path, sep='\t', low_memory=False, nrows=4400)
    df = df[~df.iloc[:, 0].astype(str).str.contains("d__Eukaryota")]


    data = df.drop(0).reset_index(drop=True)
    for col in data.columns[1:]:
        data[col] = pd.to_numeric(data[col], errors='coerce')

    normalization_factors = data.iloc[-1, 1:].values
    normalized_data = data.iloc[:-1, 1:].div(normalization_factors)

    # Include the non-numeric data (like IDs or names) and the last row
    normalized_df = pd.concat([data.iloc[:-1, 0], normalized_data], axis=1)
    normalized_df = pd.concat([df.iloc[[0]], normalized_df], axis=0)
    normalized_df = pd.concat([normalized_df, data.iloc[[-1]]], axis=0)
    normalized_df = normalized_df.fillna(0)

    normalized_df.to_csv("OrginalOTU_S_M_Normalized.csv", index=False)
    classification(normalized_df)

if __name__ == '__main__':
    Original()
    for each in ['Domain', 'Phylum', 'Class', 'Order', 'Family', 'Genus', 'Species']:
        Levels(each)



