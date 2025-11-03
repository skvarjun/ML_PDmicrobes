# Author: Arjun S Kulathuvayal. Intellectual property. Copyright strictly restricted
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import re
# pd.set_option('display.max_columns', 9)
# pd.set_option('display.width', 10000)
font = {'family': 'serif',
        'weight': 'normal',
        'size': 16}
plt.rc('font', **font)
plt.rcParams["figure.figsize"] = [14, 10]


def categorization(path):
    cats = ['Domain', 'Phylum', 'Class', 'Order', 'Family', 'Genus', 'Species']
    cat_data = pd.read_csv('classification.csv')
    for each in cats:
        df = pd.read_csv(path, sep='\t', low_memory=False, nrows=4399)
        df = df[~df.iloc[:, 0].astype(str).str.contains("d__Eukaryota")]
        df = df.drop(df.columns[0], axis=1)
        df.insert(loc=0, column=each, value=cat_data[each])
        df.to_csv(f'{each}.csv', index=False)


def Main(df):
    df.columns = range(1, len(df.columns) + 1)
    d, p, c, o, f, g, s = [], [], [], [], [], [], []
    for index, row in df[1].items():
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

    d = [None] + d[1:]
    p = [None] + p[1:]
    c = [None] + c[1:]
    o = [None] + o[1:]
    f = [None] + f[1:]
    g = [None] + g[1:]
    s = [None] + s[1:]
    data = pd.DataFrame(dict(zip(['Domain', 'Phylum', 'Class', 'Order', 'Family', 'Genus', 'Species'], [d, p, c, o, f, g, s])))
    data.to_csv('classification.csv', index=False)


if __name__ == '__main__':
    #main_file_path = "../OTU/regular/OrginalOTU.tsv"
    main_file_path = "../../Modified/Regular/OrginalOTU_S_M.tsv"
    data = pd.read_csv(main_file_path, sep='\t', low_memory=False, nrows=4399)

    data = data[~data.iloc[:, 0].astype(str).str.contains("d__Eukaryota")]
    Main(data)
    categorization(main_file_path)

