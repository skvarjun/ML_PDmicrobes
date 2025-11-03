import plotly.graph_objects as go

A = {
    "mle1-8": [["Aestuariibacter"], [0.9723133171003182]],
    "Candidatus_Lloydbacteria": [["Chitinophaga"], [0.9566617201907774]],
    "Proteus": [["Lysinibacillus"], [0.958749384537442]],
    "Malonomonas": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9999999999999984, 0.999999999999999, 1.0000000000000002]],
    "Eisenbergiella": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9999999999999988, 0.9999999999999988, 1.0000000000000002]],
    "Micrococcus": [["Micrococcus"], [1.0]],
    "MSBL8": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9999999999999988, 0.9999999999999992, 1.0]],
    "Mucispirillum": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9999999999999996, 1.0, 0.9999999999999992]],
    "Macrococcus": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9999999999999996, 1.0, 0.9999999999999992]],
    "type_III": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [1.0, 1.0, 0.9999999999999988]],
    "Lachnospiraceae_UCG-001": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.9787347546001256, 0.978734754600126, 0.9787347546001276]],
    "Candidatus_Staskawiczbacteria": [["Pelosinus"], [0.9964356801037804]],
    "Clostridium_sensu_stricto_5": [["Schlegelella", "Pseudonocardia", "Micrococcus"], [0.999999999999999, 0.9999999999999992, 1.0000000000000024]]
}

# Extracting the keys and the first list in the values
sources = list(A.keys())
targets = list(set([item for sublist in A.values() for item in sublist[0]]))

fig = go.Figure(go.Sankey(
    arrangement='snap',
    node=dict(
        label=sources + targets,  # Combine source and target labels
        pad=2,
        thickness=20,
        align='left'
    ),
    link=dict(
        arrowlen=15,
        source=[sources.index(src) for src in sources for _ in A[src][0]],
        target=[len(sources) + targets.index(tgt) for src in sources for tgt in A[src][0]],
        value=[val for src in A.values() for val in src[1]]
    )
))
fig.update_layout(width=500, height=800,
    margin=dict(l=10, r=10, t=10, b=10)
)

fig.write_image("fig1.pdf")