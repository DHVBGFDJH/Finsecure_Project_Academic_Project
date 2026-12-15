from sklearn.metrics import (confusion_matrix,precision_score,recall_score,accuracy_score,f1_score,RocCurveDisplay,PrecisionRecallDisplay)
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import RandomizedSearchCV
import warnings
import joblib
warnings.filterwarnings("ignore")
warnings.simplefilter("ignore")
df = pd.read_csv("transactions_finsecure_T4_2026(1).csv")
print(df.head())
print(df.columns.tolist())
#Definition des differents model
models = {
    "Log_reg":LogisticRegression(),
     "RandomForest": RandomForestClassifier(random_state=42),
    "DecisionTree":DecisionTreeClassifier(),
    "KNeighborsClassifier":KNeighborsClassifier(),
}
#Traitement des données
colonnes_drop = [
    'transaction_id',
    'client_id',
    'marchand_id',
    'score_regression_logistique',
    'score_random_forest',
    'score_xgboost',
    'statut_etiquette',
    'type_fraude_connu',
    'perte_potentielle_eur',
    "score_regression_logistique",
    "score_random_forest",
    "score_xgboost",
    "date_heure"

]
df = df.drop(columns=colonnes_drop)
print(df.isna().sum())
df.anciennete_compte_mois = df.anciennete_compte_mois.fillna(df.anciennete_compte_mois.median())
df.age_client = df.age_client.fillna(df.age_client.median())
df.pays_ip = df.pays_ip.fillna(df.pays_ip.mode()[0])
print(df.isna().sum())
print("Nombre de ligne dupliqué: ",df.duplicated().sum())
df = df.drop_duplicates()
#Afficher la distribution entre les données
plt.plot(df.fraude[df.fraude==0],marker='o',color='red')
plt.plot(df.fraude[df.fraude==1],marker='o',color='blue')
plt.xlabel('Individus')
plt.ylabel('Fraude')
#plt.show()
#Faire le prétraitement de mes données
#Encoder les variables qualitatives
y = df['fraude']
object_column = df.select_dtypes(include=["str","bool"]).columns.tolist()
number_column = df.select_dtypes(include="number").columns.tolist()
index_fraude = number_column.index('fraude')
number_column.pop(index_fraude)
hot_encoder = OneHotEncoder(handle_unknown='ignore')
scaler = StandardScaler()
scaled = scaler.fit_transform(df[number_column])
encoded = hot_encoder.fit_transform(df[object_column])
scaled_df = pd.DataFrame(scaled, columns=number_column,index=df.index)
hot_encoded_df = pd.DataFrame(encoded.toarray(),columns=hot_encoder.get_feature_names_out(),index=df.index)
#SAVE DATA
joblib.dump(hot_encoder,"Hot_encooder.joblib")
joblib.dump(scaler,"Scaler.joblib")
df = pd.concat([scaled_df,hot_encoded_df,y],axis=1)
print(df.columns)

#Une fois que tout les données sont encoder et qu'on a verifier la distribution on peut definir les differents ensembles
X = df.drop(columns=["fraude"])
seuils = np.arange(0.05,1,0.05)
xtrain,xtest,ytrain,ytest = train_test_split(X,y,test_size=0.2,random_state=42)
resultat = {}
for model in models:
    model_1 = models[model]
    model_1.fit(xtrain, ytrain)
    y_pred_prob = model_1.predict_proba(xtest)
    resultat[model] = {}
    for seuil in seuils:
        y_pred = (y_pred_prob[:, 1] >= seuil).astype(int)
        TN, FP, FN, TP = confusion_matrix(ytest, y_pred).ravel()
        recall = recall_score(ytest, y_pred, zero_division=0)
        precision = precision_score(ytest, y_pred, zero_division=0)
        Accuracy = accuracy_score(ytest, y_pred)
        FPR = FP / (FP + TN) if (FP + TN) != 0 else 0
        FNR = 1-recall


        f1 = f1_score(ytest, y_pred, zero_division=0)
        resultat[model][float(seuil)] = {
            "Recall": recall,
            "Precision": precision,
            "Accuracy": Accuracy,
            "FPR": FPR,
            "FNR":FNR,
            "F1": f1,
        }



print(resultat)

fig, axes = plt.subplots(1, 5, figsize=(18, 5))

for nom in resultat.keys():
    seuils = list(resultat[nom].keys())
    recall = [resultat[nom][s]["Recall"] for s in seuils]
    precision = [resultat[nom][s]["Precision"] for s in seuils]
    accuracy = [resultat[nom][s]["Accuracy"] for s in seuils]
    FPR = [resultat[nom][s]["FPR"] for s in seuils]
    FNR = [resultat[nom][s]["FNR"] for s in seuils]

    axes[0].plot(seuils, recall, marker="o", label=nom)
    axes[1].plot(seuils, precision, marker="o", label=nom)
    axes[2].plot(seuils, accuracy, marker="o", label=nom)
    axes[3].plot(seuils, FPR, marker="o", label=nom)
    axes[4].plot(seuils, FNR, marker="o", label=nom)

axes[0].set_title("Recall selon le seuil")
axes[1].set_title("Precision selon le seuil")
axes[2].set_title("Accuracy selon le seuil")
axes[3].set_title("FPR selon le seuil")
axes[4].set_title("FNR selon le seuil")



for ax in axes:
    ax.set_xlabel("Seuil de décision")
    ax.set_ylabel("Score")
    ax.legend()
    ax.grid()

plt.tight_layout()
plt.show()

#courbe ROC
# 2. Tracer chaque modèle sur le même axe (ax=ax)
fig, ax = plt.subplots(figsize=(8, 6))
for model_name, model in models.items():
    model.fit(xtrain, ytrain)
    RocCurveDisplay.from_estimator(
        model,
        xtest,
        ytest,
        name=model_name,
        ax=ax,  # <-- Force le dessin sur le graphique unique
    )

# 3. Tracer la diagonale aléatoire UNE SEULE FOIS en dehors de la boucle
ax.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Modèle aléatoire (AUC = 0.50)")

# 4. Personnaliser et afficher le graphique final
ax.set_title("Courbe ROC - Détection de Fraude")
ax.legend(loc="lower right")
ax.grid()
plt.show()


#Courbe Precision Recall Display
fig, ax = plt.subplots(figsize=(8, 6))
for model_name, model in models.items():
    model.fit(xtrain, ytrain)
    PrecisionRecallDisplay.from_estimator(
        model,
        xtest,
        ytest,
        name=model_name,
        ax=ax,  # <-- Force le dessin sur le graphique unique
    )

# 3. Tracer la diagonale aléatoire UNE SEULE FOIS en dehors de la boucle
baseline = ytest.mean()
ax.axhline(baseline, linestyle="--", color="gray", label=f"Aléatoire (AP = {baseline:.2f})")

# 4. Personnaliser et afficher le graphique final
ax.set_title("Courbe ROC - Détection de Fraude")
ax.legend(loc="lower right")
ax.grid()
plt.show()

#INTERPRETATION DES RESULTATS
model_to_save = models['RandomForest']
params = {
    "n_estimators": [200, 300, 500, 700, 900],

    "max_depth": [10, 20, 30, 40, 50, None],

    "min_samples_split": [2, 5, 10, 15, 20],

    "min_samples_leaf": [1, 2, 3, 4, 6, 8],

    "max_features": ["sqrt", "log2", 0.5],

    "criterion": ["gini", "entropy"],

    "bootstrap": [True],

    "class_weight": [
        "balanced",
        "balanced_subsample"
    ]
}
grid_search = RandomizedSearchCV(
    estimator=model_to_save,
    param_distributions=params,
    n_iter=30,
    cv=3,
    scoring="f1",
    n_jobs=2,
    verbose=2,
    random_state=42
)
grid_search.fit(xtrain, ytrain)
best_params = grid_search.best_params_
best_model = grid_search.best_estimator_
best_score = grid_search.best_score_
best_model_pred = best_model.predict(xtest)
print("Recall best model:",recall_score(ytest, best_model_pred))
print("Precision best model:",precision_score(ytest,best_model_pred))
print("Accuracy best model:",accuracy_score(ytest,best_model_pred))
plt.figure(figsize=(8, 6))
RocCurveDisplay.from_estimator(
    best_model,
    xtest,
    ytest,
    name='Best model ROC',
)
plt.show()
TN, FP, FN, TP = confusion_matrix(ytest, best_model_pred).ravel()
FPR_best_model = FP / (FP + TN) if (FP + TN) != 0 else 0
FNR_best_model = 1-recall_score(ytest, best_model_pred)
print("False Positive Rate best model:",FPR_best_model)
print("False Negative Rate best model:",FNR_best_model)

joblib.dump(models["RandomForest"],"Finsecure_Bankmodel.joblib")
joblib.dump(best_model,"Finsecure_Bankmodel_Pro.joblib")
"""
Nouvelle Interpretation
Recall actuelle : 71%
Precision : 100ù
FPR (False Positive Rate):
FNR (False Negative Rate):
"""
print(xtest.columns)
