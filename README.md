<div align="center">

<img src="assets/banner.svg" alt="Shopper Spectrum Banner" width="100%" />

<br/>

### Customer Segmentation & Product Recommendations in E-Commerce

[![Live Dashboard](https://img.shields.io/badge/🚀_Live_Streamlit_Dashboard-Open_App-10B981?style=for-the-badge)](https://akshay-notfound-shopper-spectrum-app-vdbly0.streamlit.app/)

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.65-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.9-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.3-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.4-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Plotly](https://img.shields.io/badge/Plotly-6.8-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11-11557C?style=for-the-badge)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0?style=for-the-badge)](https://seaborn.pydata.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)

<br/>

![Transactions](https://img.shields.io/badge/Cleaned_Transactions-392%2C692-6366F1?style=flat-square)
![Customers](https://img.shields.io/badge/Customers_Segmented-4%2C338-10B981?style=flat-square)
![Products](https://img.shields.io/badge/Catalog_SKUs-3%2C866-F59E0B?style=flat-square)
![Revenue](https://img.shields.io/badge/Total_Revenue-%C2%A38.89M-3B82F6?style=flat-square)
![Silhouette](https://img.shields.io/badge/Silhouette_Score-0.3375-EC4899?style=flat-square)

</div>

---

## Overview

> **Live Dashboard Output:** **[Shopper Spectrum Live App →](https://akshay-notfound-shopper-spectrum-app-vdbly0.streamlit.app/)**

**Shopper Spectrum** is an end-to-end E-Commerce & Retail Analytics platform built on **541,909** raw online retail transactions (`392,692` cleaned records across `37` countries). It combines:

1. **RFM Customer Segmentation** — Unsupervised **K-Means (`k=4`)** clustering on `log1p`-transformed & standardized Recency, Frequency, and Monetary features, evaluated against Agglomerative Clustering and DBSCAN.
2. **Item-Based Collaborative Filtering** — Cosine similarity engine across a `4,338 × 3,866` customer–product interaction matrix delivering Top-N similar product recommendations.
3. **Interactive Streamlit Web App** — Animated, theme-adaptive UI featuring an Executive Analytics Dashboard, Real-Time RFM Segment Predictor with persona presets & radar comparison, and an interactive Product Recommender with smart token matching.

---

## Pipeline Architecture

```mermaid
flowchart LR
    A["Raw Dataset<br/>(541,909 rows)"] --> B["Data Cleaning<br/>Drop null CustomerID, 'C' invoices,<br/>Qty/Price <= 0, duplicates"]
    B --> C["Cleaned Data<br/>(392,692 rows | £8.89M)"]
    C --> D["RFM Feature Engineering<br/>Recency, Frequency, Monetary"]
    C --> E["Customer × Product<br/>Quantity Matrix (4,338 × 3,866)"]
    D --> F["Log1p + StandardScaler<br/>K-Means (k=4) | Sil: 0.3375"]
    E --> G["Item-to-Item<br/>Cosine Similarity"]
    F --> H["Exported Models<br/>(./models/)"]
    G --> H
    H --> I["Streamlit Web App<br/>Home • Clustering • Recommendation"]
```

---

## Key Results & Visual Outputs

### 1. Customer Segments (K-Means, `k=4` on Log-RFM)

| Cluster | Segment | Customers | Share | Avg Recency | Avg Frequency | Avg Monetary | Recommended Strategy |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | **High-Value** | 713 | 16.44% | 12.2 days | 13.75 | £8,088.02 | VIP loyalty rewards & early product launches |
| **3** | **Regular** | 1,166 | 26.88% | 71.6 days | 4.08 | £1,801.78 | Upsell & cross-sell product bundles |
| **2** | **Occasional** | 837 | 19.29% | 17.7 days | 2.19 | £557.32 | Second-purchase incentives & follow-ups |
| **1** | **At-Risk** | 1,622 | 37.39% | 181.5 days | 1.32 | £341.00 | Win-back & reactivation campaigns |

<details>
<summary><b>View Visual Outputs from Executed Notebook</b></summary>

<br/>

| Monthly & Weekly Purchase Trends | Elbow Curve & Silhouette Evaluation |
| :---: | :---: |
| <img src="assets/eda_monthly_trends.png" alt="Monthly Trends" width="100%"/> | <img src="assets/elbow_silhouette.png" alt="Elbow and Silhouette" width="100%"/> |

| RFM Customer Clusters (2D & Distribution) | Item-to-Item Cosine Similarity Heatmap |
| :---: | :---: |
| <img src="assets/rfm_clusters_2d.png" alt="RFM Clusters" width="100%"/> | <img src="assets/similarity_heatmap.png" alt="Similarity Heatmap" width="100%"/> |

</details>

### 2. Sample Product Recommendation Output

Query: **`GREEN VINTAGE SPOT BEAKER`**

| Rank | Recommended Product | Cosine Similarity |
| :---: | :--- | :---: |
| **1** | `BLUE VINTAGE SPOT BEAKER` | **0.9977** |
| **2** | `PINK VINTAGE SPOT BEAKER` | **0.9976** |
| **3** | `POTTING SHED CANDLE CITRONELLA` | **0.9957** |
| **4** | `POTTING SHED ROSE CANDLE` | **0.9957** |
| **5** | `PANTRY CHOPPING BOARD` | **0.9951** |

---

## Project Structure

```text
Shopper-Spectrum/
├── app.py                              # Interactive Streamlit web application
├── Shopper_Spectrum.ipynb              # Executed notebook (EDA, RFM, Clustering, CF)
├── online_retail.csv                   # Raw e-commerce transaction dataset
├── requirements.txt                    # Python dependencies
├── README.md                           # Project documentation
├── assets/
│   ├── banner.svg                      # Animated SVG header banner
│   ├── eda_monthly_trends.png          # Monthly revenue & weekday order trends
│   ├── elbow_silhouette.png            # Cluster selection metrics
│   ├── rfm_clusters_2d.png             # 2D RFM cluster projections
│   └── similarity_heatmap.png          # Top-12 item cosine similarity matrix
└── models/
    ├── rfm_scaler.joblib               # Fitted StandardScaler (log1p RFM)
    ├── kmeans_model.joblib             # Fitted KMeans (k=4) model
    ├── cluster_metadata.json           # Segment labels, profiles & descriptions
    ├── product_recommendations.json    # Precomputed Top-10 similar items per SKU
    ├── rfm_segmented.csv               # Segmented customer RFM table
    └── eda_summary.json                # Precomputed KPIs & trends for dashboard
```

---

## Quickstart

1. **Clone the repository**
   ```bash
   git clone https://github.com/Akshay-Notfound/Shopper-Spectrum.git
   cd Shopper-Spectrum
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application**
   ```bash
   python -m streamlit run app.py
   ```

4. *(Optional)* **Re-execute the Jupyter Notebook**
   ```bash
   python -m nbconvert --to notebook --execute --inplace Shopper_Spectrum.ipynb
   ```
