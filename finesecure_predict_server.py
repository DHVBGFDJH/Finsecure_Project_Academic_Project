import joblib
import pandas as pd
from flask import Flask,request,jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
model = joblib.load('../Finsecure_Bankmodel.joblib')
hot_encoder = joblib.load('Hot_encooder.joblib')
scaler = joblib.load('Scaler.joblib')
decisional_seuil = 0.20
@app.route('/Finsecure_predict_systeme',methods=['POST'])
def Finsecure_predict_systeme():
    try:
        json_data = request.get_json()
        model_version = json_data['model_version']
        new_data = pd.DataFrame([{
            # Variables numériques
            "age_client": json_data['age_client'],
            "anciennete_compte_mois": json_data['anciennete_compte_mois'],
            "montant_eur": json_data['montant_eur'],
            "montant_vs_panier_moyen": json_data['montant_vs_panier_moyen'],
            "distance_domicile_km": json_data['distance_domicile_km'],
            "tentatives_echec_24h": json_data['tentatives_echec_24h'],
            "nb_transactions_1h": json_data['nb_transactions_1h'],

            # Variables binaires
            "nouvel_appareil": json_data['nouvel_appareil'],
            "nouveau_marchand": json_data['nouveau_marchand'],
            "changement_mdp_7j": json_data['changement_mdp_7j'],

            # Variables catégorielles
            "jour_semaine": json_data['jour_semaine'],
            "segment_client": json_data['segment_client'],
            "type_carte": json_data['type_carte'],
            "canal": json_data['canal'],
            "categorie_marchand": json_data['categorie_marchand'],
            "pays_marchand": json_data['pays_marchand'],
            "pays_ip": json_data['pays_ip'],
            "authentification_3ds": json_data['authentification_3ds']
        }])

        numerical_column = scaler.feature_names_in_.tolist()
        object_column = hot_encoder.feature_names_in_.tolist()
        scale_data = scaler.transform(new_data[numerical_column])
        hot_encoded_data = hot_encoder.transform(new_data[object_column])
        scale_data_df = pd.DataFrame(
            scale_data,
            columns=numerical_column,
            index=new_data.index
        )
        hot_encoded_data_df = pd.DataFrame(
            hot_encoded_data.toarray(),
            columns=hot_encoder.get_feature_names_out(),
            index=new_data.index
        )
        final_data = pd.concat([scale_data_df, hot_encoded_data_df], axis=1)
        #predict
        if model_version == "Pro":
            model = joblib.load('../Finsecure_Bankmodel_Pro.joblib')
            decisional_seuil = 0.14

        predict_data = model.predict_proba(final_data)
        predict = (predict_data[:, 1] >= decisional_seuil).astype(int)

        print(predict[0])
        print("Probabilité non-fraude :", predict_data[0][0])
        print("Probabilité fraude :", predict_data[0][1])
        return jsonify({
            "model_version": model_version,
            "decision_threshold": decisional_seuil,
            "prediction": int(predict[0]),
            "classes": model.classes_.tolist(),
            "probabilites": predict_data[0].tolist(),
            "probabilite_fraude": float(predict_data[0][1])
        }), 200
    except Exception as e:
        return jsonify({"error":str(e)}),401

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
