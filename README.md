<!-- vitrine:debut -->
<p align="center">
  <img src="docs/vitrine/logo.png" width="200" alt="FinSecure Bank logo">
</p>

<h1 align="center">FinSecure Bank: machine-learning fraud detection for card payments</h1>

<p align="center"><b>Score every card payment, stop the frauds, and keep honest customers out of the way.</b></p>

<p align="center">
  Four classifiers compared on a quarter of card transactions; a Random Forest with a 0.20 decision threshold is served through a Flask API.<br>
  Academic project · Bachelor in Artificial Intelligence · UTT (Université de Technologie de Troyes).
</p>

<p align="center">
  <img src="docs/vitrine/badge-1.png" height="24" alt="Python: 3.x">
  <img src="docs/vitrine/badge-2.png" height="24" alt="scikit-learn: Random Forest">
  <img src="docs/vitrine/badge-3.png" height="24" alt="Flask: REST API">
  <img src="docs/vitrine/badge-4.png" height="24" alt="status: academic prototype">
</p>

<p align="center">
  <a href="#-overview">📌 Overview</a> ·
  <a href="#-machine-learning-approach">🧠 Machine Learning Approach</a> ·
  <a href="#-model-evaluation">📊 Model Evaluation</a> ·
  <a href="#-project-architecture">🏗️ Project Architecture</a> ·
  <a href="#-presentation-and-dataset">🎤 Presentation and Dataset</a> ·
  <a href="#-installation-and-execution">🚀 Installation and Execution</a>
</p>

<p align="center">
  <a href="presentation/"><img src="docs/vitrine/bouton-1.png" height="36" alt="Presentation"></a>
  <a href="#-installation-and-execution"><img src="docs/vitrine/bouton-2.png" height="36" alt="Installation"></a>
  <a href="data/"><img src="docs/vitrine/bouton-3.png" height="36" alt="Dataset"></a>
</p>

<p align="center">
  <img src="docs/vitrine/hero.png" width="100%" alt="ROC curves of the four models: the Random Forest separates frauds from normal payments best (AUC 0.95).">
</p>
<p align="center"><sub>ROC curves of the four models: the Random Forest separates frauds from normal payments best (AUC 0.95).</sub></p>
<!-- vitrine:fin -->

## 📌 Overview

**FineSecure Bank** is an academic project exploring the application of Machine Learning to banking fraud detection.

The objective is to develop a system capable of analyzing various financial transaction characteristics to estimate the probability of a transaction being fraudulent.

The project is built around three main components:

- **Machine Learning:** Training and implementation of a Random Forest model.
- **Backend:** A Flask API responsible for processing prediction requests.
- **Frontend:** An interactive interface for simulating transactions and displaying prediction results.

This project is an experimental and educational prototype. It is not a production-ready banking fraud detection solution.

---

## 🎯 Objectives

- Explore the application of Machine Learning to fraud detection.
- Compare several classification algorithms.
- Study the impact of the decision threshold on model performance.
- Analyze the trade-offs between Precision, Recall, and False Positive Rate.
- Develop an API capable of communicating with a trained model.
- Build an interface to test and visualize predictions.

---

## 🧠 Machine Learning Approach

### 1. Algorithms Studied

Several classification algorithms have been explored:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

The model currently used for predictions is a **Random Forest Classifier**.

### 2. Features Used

The model uses 18 explanatory features divided into three categories.

**Numerical features:**
- `age_client`
- `anciennete_compte_mois`
- `montant_eur`
- `montant_vs_panier_moyen`
- `distance_domicile_km`
- `tentatives_echec_24h`
- `nb_transactions_1h`

**Binary features:**
- `nouvel_appareil`
- `nouveau_marchand`
- `changement_mdp_7j`

**Categorical features:**
- `jour_semaine`
- `segment_client`
- `type_carte`
- `canal`
- `categorie_marchand`
- `pays_marchand`
- `pays_ip`
- `authentification_3ds`

### 3. Data Preprocessing

Two main preprocessing techniques are used:

| Technique | Purpose |
|---|---|
| StandardScaler | Standardization of numerical features |
| OneHotEncoder | Encoding of categorical features |

Missing values are handled and duplicate records are removed during data preparation.

### 4. Decision Threshold

The current decision threshold is **0.20**.

The classification process works as follows:

- Fraud probability below 0.20: the transaction is classified as legitimate.
- Fraud probability equal to or above 0.20: the transaction is classified as fraudulent.

This threshold prioritizes fraud detection, but it can also increase the number of false alerts.

---

## 📊 Model Evaluation

Several experiments have been conducted to evaluate the model's behavior on different transaction samples.

The results are presented transparently to illustrate the model's performance and its limitations.

### Experiment 1: 500 Transactions

| Metric | Result |
|---|---:|
| TN | 148 |
| FP | 67 |
| FN | 39 |
| TP | 165 |
| Accuracy | 74.70% |
| Precision | 71.12% |
| Recall | 80.88% |
| Specificity | 68.84% |
| FPR | 31.16% |
| FNR | 19.12% |
| F1-score | 75.69% |
| ROC-AUC | 82.10% |

**Observation:**

Out of 204 fraudulent transactions, the model correctly detects 165 and misses 39.

Among the 282 legitimate transactions, 67 are incorrectly classified as fraudulent.

### Experiment 2: 5,000 Transactions — Initial Results

| Metric | Result |
|---|---:|
| TN | 1,436 |
| FP | 1,064 |
| FN | 451 |
| TP | 2,049 |
| Accuracy | 69.70% |
| Precision | 65.82% |
| Recall | 81.96% |
| Specificity | 57.44% |
| FPR | 42.56% |
| FNR | 18.04% |
| F1-score | 73.01% |
| ROC-AUC | 79.18% |

**Observation:**

Out of 2,500 fraudulent transactions, the model detects 2,049 and misses 451.

Among the 2,500 legitimate transactions, it correctly identifies 1,436 but incorrectly flags 1,064 as fraudulent.

### Experiment 3: 5,000 Transactions — Updated Model Results

Following an adjustment to the Random Forest configuration, a new experiment was conducted on 5,000 transactions.

| Metric | Result |
|---|---:|
| TN | 1,476 |
| FP | 1,024 |
| FN | 446 |
| TP | 2,054 |
| Accuracy | 70.60% |
| Precision | 66.73% |
| Recall | 82.16% |
| Specificity | 59.04% |
| FPR | 40.96% |
| FNR | 17.84% |
| F1-score | 73.65% |
| ROC-AUC | 78.73% |

**Observation:**

Out of 2,500 fraudulent transactions, the model correctly detects 2,054 and misses 446.

Among the 2,500 legitimate transactions, it correctly identifies 1,476 and incorrectly flags 1,024.

Compared with the previous 5,000-transaction experiment:

- 40 fewer false positives.
- 5 additional correctly detected fraudulent transactions.
- Accuracy increased from 69.70% to 70.60%.
- Recall increased from 81.96% to 82.16%.
- F1-score increased from 73.01% to 73.65%.
- ROC-AUC decreased slightly from 79.18% to 78.73%.

The updated configuration improves most classification metrics at the current decision threshold, although its ROC-AUC is slightly lower.

### Comparison: 500 vs. 5,000 Transactions (Updated Results)

| Metric | 500 Transactions | 5,000 Transactions |
|---|---:|---:|
| Accuracy | 74.70% | 70.60% |
| Precision | 71.12% | 66.73% |
| Recall | 80.88% | 82.16% |
| Specificity | 68.84% | 59.04% |
| FPR | 31.16% | 40.96% |
| FNR | 19.12% | 17.84% |
| F1-score | 75.69% | 73.65% |
| ROC-AUC | 82.10% | 78.73% |

**Overall Analysis:**

The results show that the model maintains a relatively stable Recall, around 81–82%.

However, the 5,000-transaction experiment shows lower Precision and Specificity, alongside a higher False Positive Rate.

This means that the model detects a large proportion of fraudulent transactions but also incorrectly classifies a significant number of legitimate transactions.

These experiments alone are not sufficient to demonstrate reliable generalization under real-world conditions. Further analysis of the datasets and testing conditions is required.

---

## ⚖️ Strengths and Limitations

### Strengths

- Simultaneous analysis of multiple transaction characteristics.
- Use of an algorithm capable of modeling non-linear relationships.
- Generation of prediction probabilities.
- Configurable decision threshold.
- Architecture separating the model, backend, and frontend.
- Ability to compare several evaluation metrics to understand model behavior.

### Limitations

- High false alert rate, particularly in the 5,000-transaction experiments.
- Some fraudulent transactions remain undetected.
- Model performance depends on data quality and representativeness.
- No validation in a real banking environment.
- Hyperparameter optimization remains an area for further study.
- Backend security and robustness need improvement before any real-world deployment.
- Preprocessing and evaluation procedures require further methodological validation.

**Important:** A high Accuracy score alone is not enough to demonstrate the effectiveness of a fraud detection system. Recall, Precision, FPR, FNR, and the confusion matrix must be considered together.

---

## 🏗️ Project Architecture

The general workflow is:

```text
              USER
                |
                v
          WEB INTERFACE
                |
                | HTTP POST Request
                v
            FLASK API
                |
                v
          PREPROCESSING
           /          \
          v            v
   StandardScaler   OneHotEncoder
          \            /
           \          /
            v        v
            RANDOM FOREST
                |
                v
           PROBABILITIES
                |
                v
          DECISION THRESHOLD
                |
                v
          FINAL PREDICTION
                |
                v
          WEB INTERFACE
```

### Prediction Endpoint

The API exposes the following route:

```http
POST /Finsecure_predict_systeme
```

Example local address:

```text
http://127.0.0.1:5000/Finsecure_predict_systeme
```

The API receives transaction features in JSON format and returns a prediction.

Example response:

```json
{
    "prediction": 0,
    "classes": [0, 1],
    "probabilites": [0.85, 0.15]
}
```

Interpretation:

- `0`: Transaction classified as legitimate.
- `1`: Transaction classified as fraudulent.
- `probabilites`: Probabilities associated with each class, following the order specified in `classes`.

---

## 🎤 Presentation and Dataset

The kick-off meeting presentation (in French) and the dataset used to train the models are in this repository:

| Folder | Content |
|---|---|
| [`presentation/`](presentation/) | interactive pitch (`index.html`, open it in a browser), the 8-minute speaker script, and how every figure was computed from this code |
| [`data/`](data/) | `transactions_finsecure_T4_2026.csv`: 20,098 synthetic card transactions (Q4 2026), with the column dictionary |

Headline figures, recomputed from `finsecure_advanced_version_2.py` with 5-fold cross-validation on the whole quarter: the **Random Forest** reaches a ROC-AUC of **0.969** and, at the **0.20** threshold, stops **86 %** of known frauds (234 of 271) with **0.26 %** false alerts on legitimate payments.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Scikit-learn | Data preprocessing and Machine Learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model serialization and loading |
| Flask | API development |
| Flask-CORS | Cross-origin request handling |
| HTML / CSS / JavaScript | Web interface |

---

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/FineSecure-Bank.git
cd FineSecure-Bank
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

On Ubuntu/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn flask flask-cors joblib
```

### 4. Start the Backend

From the directory containing the Flask server:

```bash
python finesecure_predict_server.py
```

The API will be available locally at:

```text
http://127.0.0.1:5000
```

**Note:** The trained model and saved preprocessing files (`.joblib`) must be available at the locations expected by the server.

The frontend must also be configured to send requests to the API address.

---

## 🔬 Future Improvements

FineSecure Bank is designed as an evolving project.

Potential future improvements include:

- Random Forest hyperparameter optimization.
- Further study of decision threshold selection.
- Reduction of the false alert rate.
- Improvement of the model's generalization capabilities.
- Evaluation on additional datasets.
- API security improvements.
- Integration of model explainability techniques.
- Monitoring of model performance over time.

---

## ⚠️ Disclaimer

FineSecure Bank is an academic prototype developed for learning and experimentation purposes.

The results presented do not guarantee the detection of real-world banking fraud.

The project has not been validated for production use and must not be used to make real financial decisions.

---

## 👨‍💻 Author

**Darickson GBAGUIDI and Pierre Louis Thenaisy**

Bachelor's student in Artificial Intelligence at the University of Technology of Troyes (UTT), France.

Areas of interest:
- Artificial Intelligence
