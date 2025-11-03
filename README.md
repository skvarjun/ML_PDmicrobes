---

# 🧬 Machine Learning Reveals Microbial Interactions Driving Plastic Degradation Across Plastisphere Environments

This repository contains code, data, and results from the study on **machine learning–based analysis of microbial interactions** between **plastic-degrading** and **non-degrading bacteria** across different aquatic environments.

---

## 📘 Project Overview

The study investigates **how microbial communities interact within the plastisphere** — the micro-ecosystems that form on plastic waste in water bodies. Using **correlation analysis**, **machine learning modeling**, and **dimensionality reduction techniques**, this work uncovers both **linear** and **nonlinear relationships** driving plastic degradation.

Key methods include:

* **Pearson correlation analysis** for identifying bacterial co-occurrence trends.
* **Random Forest regressors** for detecting non-linear dependencies.
* **Principal Component Analysis (PCA)** and **K-Nearest Neighbors (KNN)** for classifying microbial compositions across **ocean, surface, and wastewater** samples.

---

## 📊 Analytical Pipeline

### 1. Correlation Analysis

* Computed Pearson correlation coefficients between plastic-degrading (PDB) and non-degrading (NDB) bacteria.
* Visualized strong positive associations via **Sankey** and **chord diagrams**.
* Identified frequently interacting species such as *Uruburuella*, *Stenoxybacter*, and *Chitinivorax*.

### 2. Random Forest Modeling

* Used `RandomForestRegressor` from **Scikit-learn** to model PDB–NDB interactions.
* Iterative feature selection based on **Mean Absolute Deviation (MAD)** to reduce multicollinearity.
* Models with **R² > 0.6** retained for feature importance analysis.

### 3. Water Body Classification

* Applied **KNeighborsClassifier** for predicting microbial community origin (ocean, surface, or wastewater).
* Used **PCA** to reduce feature dimensions for clear visualization of clustering.
* Observed that both PDB and NDB signatures influence clustering patterns, with distinct variance trends per water body.

---

## 🧠 Tools & Libraries

| Task                     | Algorithm                | Library            |
| ------------------------ | ------------------------ | ------------------ |
| Correlation Analysis     | Pearson Coefficient      | NumPy, SciPy       |
| Feature Selection        | MAD Filtering            | Pandas             |
| Model Training           | Random Forest            | Scikit-learn       |
| Classification           | KNeighborsClassifier     | Scikit-learn       |
| Dimensionality Reduction | PCA                      | Scikit-learn       |
| Visualization            | Sankey, Chord, PCA Plots | Matplotlib, Plotly |

---

## 📁 Repository Structure

```
├── correlation_analaysis/
│   ├── plastic_degraders
│   │   └── {directories of platic degrading bacteria}
│   ├── feature_importance.py
│   ├── Correlation_analysis.py
│   ├──imp_features_analysis.py
│   ├──master.py
│   ├──posi_high_corr_non-degraders_to_PDB.py
│   ├──sankyplot.py
│   └──target_specific.py
│        
├── Modified/
│   └── Regular
        ├── OrginalOTU_S_M.tsv
│       ├── PlasticDegraderGenus_C_M.tsv
│       └── reframe.py
├── PDB_NDB_waterbody/
│   └── pca.py
├── plastic_degraders/
│   └── {directories of platic degrading bacteria}/
├── reformated/
│   ├── normalized/
│   └── original/
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/your-username/microbes-ml.git
cd microbes-ml

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # (use venv\Scripts\activate on Windows)

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

Run analysis scripts directly or explore the step-by-step Jupyter notebooks.

```bash
# Correlation analysis
python Correlation_analysis/master.py
```

---

## 📚 References

1. Pedregosa, F. et al. (2011). *Scikit-learn: Machine Learning in Python.* JMLR, 12, 2825–2830.
2. Abdi, H. & Williams, L. J. (2010). *Principal Component Analysis.* WIREs Comput. Stat., 2, 433–459.

---

## 👩‍🔬 Authors

**Machine Learning Reveals Microbial Interactions Driving Plastic Degradation Across Plastisphere Environments**

**Authors:**
Akib AI Mahir¹²┴, Arjun Sathyan Kulathuvayal³┴, Yunjian Lei⁴, Qijun Zhang⁵, Luguang Wang⁶, Yanqing Su³, and Liyuan Hou¹²⁶*

¹ Utah Water Research Laboratory, 1600 Canyon Road, Logan, UT 84321, USA
² Department of Civil and Environmental Engineering, Utah State University, Logan, UT 84322, USA
³ School of Aerospace and Mechanical Engineering, University of Oklahoma, Norman, OK 73019, USA
⁴ Computer Sciences Department, University of Wisconsin–Madison, Madison, WI 53706, USA
⁵ Department of Bacteriology, University of Wisconsin–Madison, Madison, WI 53706, USA
⁶ Department of Biological Engineering, Utah State University, Logan, UT 84322, USA

**Corresponding Author:**
Dr. Liyuan Hou — [liyuan.hou@usu.edu](mailto:liyuan.hou@usu.edu)
Department of Civil and Environmental Engineering, Utah State University, Logan, UT 84322, USA

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

Would you like me to add a **“Cite this work”** section with a formatted BibTeX or DOI-style reference entry (for future publication or preprint citation)?
