# 🏦 FineSecure Bank
### AI-Powered Banking Fraud Detection — Experimental Machine Learning Project

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Backend](https://img.shields.io/badge/Backend-Flask-black?logo=flask)
![Status](https://img.shields.io/badge/Status-Experimental%20Prototype-yellow)

## 📌 Overview

**FineSecure Bank** is an academic project exploring how Machine Learning can help identify potentially fraudulent banking transactions.

The system analyzes transaction, customer, device, authentication, and merchant information to estimate the probability of fraud.

The project is organized around three components:

- **Machine Learning:** two Random Forest models, Neutral and Pro.
- **Backend:** a Flask API that preprocesses transaction data and returns model predictions.
- **Frontend:** a web interface for submitting transactions and displaying the API results.

FineSecure Bank is an experimental academic prototype. It has not been validated for production banking use.

---

## 🎯 Project Objectives

- Explore Machine Learning techniques for banking fraud detection.
- Compare two trained models: Neutral and Pro.
- Study how decision thresholds affect classification results.
- Analyze the trade-offs between Precision, Recall, and False Positive Rate.
- Expose predictions through a Flask REST API.
- Build an interface that communicates with the API.

---

## 🧠 Machine Learning

### Models

FineSecure currently exposes two Random Forest models:

| Model | Model file | Decision threshold |
|---|---|---:|
| Neutral | `Finsecure_Bankmodel.joblib` | **0.20** |
| Pro | `Finsecure_Bankmodel_Pro.joblib` | **0.14** |

The selected model is specified in the API request through the `model_version` field.

- `model_version: "Neutral"` selects the Neutral model.
- `model_version: "Pro"` selects the Pro model.

The decision threshold is applied by the Flask backend. A transaction is classified as potentially fraudulent when its predicted fraud probability is greater than or equal to the selected model's threshold.

**Thresholds are model-specific:** Neutral uses 0.20 (20%), while Pro uses 0.14 (14%).

### Input Features

The prediction request contains 18 features.

**Numerical features**
- `age_client`
- `anciennete_compte_mois`
- `montant_eur`
- `montant_vs_panier_moyen`
- `distance_domicile_km`
- `tentatives_echec_24h`
- `nb_transactions_1h`

**Binary features**
- `nouvel_appareil`
- `nouveau_marchand`
- `changement_mdp_7j`

**Categorical features**
- `jour_semaine`
- `segment_client`
- `type_carte`
- `canal`
- `categorie_marchand`
- `pays_marchand`
- `pays_ip`
- `authentification_3ds`

### Preprocessing

The Flask server uses the fitted preprocessing objects saved with Joblib:

| Component | Purpose |
|---|---|
| `StandardScaler` | Scales numerical features |
| `OneHotEncoder` | Encodes categorical features |
| `Joblib` | Loads the trained models and preprocessing objects |

Categorical values sent by the frontend must match categories supported by the fitted OneHotEncoder, including spelling, accents, and capitalization.

---

## 📊 Model Evaluation

### Evaluation setup

The comparison below uses the available 5,000-transaction evaluation results, consisting of 2,500 legitimate transactions and 2,500 fraudulent transactions.

The Neutral results are reported at threshold **0.20**. The Pro results are reported at threshold **0.14**.

These are results on a generated experimental dataset; they should not be interpreted as expected performance on real banking transactions.

### Neutral model — threshold 0.20

| Metric | Result |
|---|---:|
| TN | 1,476 |
| FP | 1,024 |
| FN | 446 |
| TP | 2,054 |
| Accuracy | **70.60%** |
| Precision | **66.73%** |
| Recall | **82.16%** |
| Specificity | **59.04%** |
| False Positive Rate (FPR) | **40.96%** |
| False Negative Rate (FNR) | **17.84%** |
| F1-score | **73.65%** |
| ROC-AUC | **78.73%** |

**Interpretation**

At the 0.20 threshold, the Neutral model detects 2,054 of the 2,500 fraudulent transactions. It misses 446 fraud cases and incorrectly flags 1,024 legitimate transactions.

### Pro model — threshold 0.14

| Metric | Result |
|---|---:|
| TN | 1,401 |
| FP | 1,099 |
| FN | 623 |
| TP | 1,877 |
| Accuracy | **65.56%** |
| Precision | **63.07%** |
| Recall | **75.08%** |
| Specificity | **56.04%** |
| False Positive Rate (FPR) | **43.96%** |
| False Negative Rate (FNR) | **24.92%** |
| F1-score | **68.55%** |
| ROC-AUC | **73.14%** |

**Interpretation**

At the 0.14 threshold, the Pro model detects 1,877 of the 2,500 fraudulent transactions. It misses 623 fraud cases and incorrectly flags 1,099 legitimate transactions.

The Pro threshold of 0.14 is a threshold-selection result from the evaluated prediction probabilities. It is not a guarantee that the Pro model will perform better than Neutral.

### Neutral vs. Pro

| Metric | Neutral (0.20) | Pro (0.14) |
|---|---:|---:|
| Accuracy | **70.60%** | 65.56% |
| Precision | **66.73%** | 63.07% |
| Recall | **82.16%** | 75.08% |
| Specificity | **59.04%** | 56.04% |
| FPR | **40.96%** | 43.96% |
| FNR | **17.84%** | 24.92% |
| F1-score | **73.65%** | 68.55% |
| ROC-AUC | **78.73%** | 73.14% |

**Reading the results**

- On these reported 5,000-transaction results, Neutral has higher Accuracy, Precision, Recall, Specificity, and F1-score.
- Neutral also has a lower FPR and FNR in this comparison.
- ROC-AUC measures the models' ability to rank positive and negative examples across thresholds; it is not determined by the selected decision threshold.
- A threshold changes the final class predictions, so Precision, Recall, FPR, FNR, and the confusion matrix can change when the threshold changes.

The comparison is only meaningful as a direct model comparison if both sets of predictions were produced on the same held-out transactions with the same labels and evaluation procedure. The generated dataset is balanced and synthetic, so these metrics do not establish real-world banking performance.

### Earlier 500-transaction experiment

An earlier experiment recorded the following results:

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

This is retained as a historical experiment and should not be compared directly with the 5,000-transaction results unless the datasets and evaluation procedures are confirmed to be equivalent.

---

## ⚖️ Strengths and Limitations

### Strengths

- Analysis of multiple customer and transaction characteristics.
- Two model versions that can be selected through the API.
- Fraud probability output through `predict_proba`.
- Model-specific decision thresholds.
- Separate frontend, Flask backend, preprocessing, and model artifacts.
- Evaluation using confusion matrices and multiple classification metrics.

### Limitations

- False positive rates remain high in the reported 5,000-transaction experiments.
- Some fraudulent transactions are missed.
- Results depend on the quality and representativeness of the data.
- The evaluation dataset is synthetic and balanced; real banking fraud prevalence is generally different.
- Performance has not been validated in a real banking environment.
- Backend security, monitoring, and robustness require further work before any production deployment.

**Important:** Accuracy alone is not sufficient to evaluate a fraud detection system. Precision, Recall, Specificity, FPR, FNR, F1-score, ROC-AUC, and the confusion matrix should be considered together.

---

## 🏗️ System Architecture

```text
                    USER
                      |
                      v
                WEB INTERFACE
                      |
                      | HTTP POST + JSON
                      v
                  FLASK API
                      |
                      v
                 DATA PREPROCESSING
                  /             \
                 v               v
          StandardScaler    OneHotEncoder
                  \             /
                   \           /
                    v         v
                  MODEL SELECTION
                  /             \
                 v               v
              NEUTRAL            PRO
             threshold 0.20   threshold 0.14
                  \             /
                   \           /
                    v         v
                 FRAUD PROBABILITY
                      |
                      v
                THRESHOLD DECISION
                      |
                      v
                JSON API RESPONSE
                      |
                      v
                 WEB INTERFACE
```

---

## 🔌 Flask API

The backend exposes one prediction endpoint for both models.

```http
POST /Finsecure_predict_systeme
```

Local development URL:

```text
http://127.0.0.1:5000/Finsecure_predict_systeme
```

The frontend must send a JSON body containing the 18 input features and the model selector.

Example model selector:

```json
{
  "model_version": "Neutral"
}
```

For the Pro model:

```json
{
  "model_version": "Pro"
}
```

These snippets show the model selector only; a valid prediction request must also include all 18 required transaction features.

### Response fields

The Flask API returns:

| Field | Meaning |
|---|---|
| `model_version` | Model version used for the prediction |
| `decision_threshold` | Threshold applied by the backend |
| `prediction` | `0` for legitimate classification, `1` for potential fraud |
| `classes` | Class order used by the model |
| `probabilites` | Probability values corresponding to `classes` |
| `probabilite_fraude` | Probability assigned to the fraud class |

Example response shape:

```json
{
  "model_version": "Pro",
  "decision_threshold": 0.14,
  "prediction": 1,
  "classes": [0, 1],
  "probabilites": [0.12, 0.88],
  "probabilite_fraude": 0.88
}
```

The response values above are illustrative. The frontend must display the actual values returned by Flask and must not generate its own prediction.

---

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Scikit-learn | Preprocessing and Machine Learning |
| Joblib | Model and preprocessing serialization |
| Flask | REST API |
| Flask-CORS | Cross-origin request handling |
| Matplotlib / Seaborn | Data visualization |
| React / TypeScript or HTML / CSS / JavaScript | Frontend interface, depending on implementation |

---

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FineSecure-Bank.git
cd FineSecure-Bank
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Ubuntu/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn flask flask-cors joblib
```

### 4. Start the Flask backend

From the directory containing the server file:

```bash
python finesecure_predict_server.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

Ensure that the following artifacts exist at the paths expected by the server:

- `Finsecure_Bankmodel.joblib`
- `Finsecure_Bankmodel_Pro.joblib`
- `Hot_encooder.joblib`
- `Scaler.joblib`

Configure the frontend API base URL to point to the running Flask server.

---

## 🔬 Future Improvements

- Evaluate both models on the same independent, representative test set.
- Validate thresholds on a validation set and report final metrics on a separate test set.
- Reduce false alerts while maintaining an acceptable fraud detection rate.
- Improve data quality, coverage, and representativeness.
- Optimize model hyperparameters.
- Add model explainability.
- Improve API validation, authentication, logging, and monitoring.
- Monitor model performance and data drift over time.

---

## ⚠️ Disclaimer

FineSecure Bank is an academic prototype developed for learning and experimentation.

The reported metrics are based on experimental data and do not guarantee the detection of real-world banking fraud. The project has not been validated for production use and must not be used to make real financial decisions.

---

## 👨‍💻 Authors

**Darickson GBAGUIDI and Pierre Louis Thenaisy**

Bachelor's students in Artificial Intelligence at the University of Technology of Troyes (UTT), France.

**Areas of interest:** Artificial Intelligence, Machine Learning, and software development.
