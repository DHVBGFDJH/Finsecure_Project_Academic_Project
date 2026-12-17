# Dataset: FinSecure Bank, Q4 2026 (synthetic)

`transactions_finsecure_T4_2026.csv`: **20,098 card transactions** from 1 October to 31 December 2026, about 4,000 customers.
Everything is synthetic: no real customer or bank data.

The training script (`finsecure_advanced_version_2.py`) reads it as `transactions_finsecure_T4_2026(1).csv`: copy or rename the file next to the script before running it.

## Columns

| Column | Content |
|---|---|
| `transaction_id` | identifier (TX000000…) |
| `date_heure`, `jour_semaine` | date, time and weekday of the payment |
| `client_id`, `segment_client` | customer and segment (Particulier, Premium, Étudiant, Professionnel) |
| `age_client`, `anciennete_compte_mois` | customer profile (some values missing) |
| `type_carte` | Débit, Crédit, Virtuelle |
| `canal` | Magasin, Sans contact, Retrait DAB, En ligne, Paiement mobile |
| `categorie_marchand`, `marchand_id`, `pays_marchand` | where the payment happened |
| `pays_ip` | country of the connection (empty for in-store payments, or missing) |
| `montant_eur`, `montant_vs_panier_moyen` | amount, and how many times the customer's usual spending it represents |
| `distance_domicile_km` | distance from the customer's home |
| `nouvel_appareil`, `nouveau_marchand` | 1 the first time a device or merchant is used |
| `authentification_3ds` | Réussie, Échouée, Non demandée, Non applicable |
| `tentatives_echec_24h`, `nb_transactions_1h` | failed attempts in 24 h, payments in the last hour |
| `changement_mdp_7j` | password changed in the last 7 days |
| `score_regression_logistique`, `score_random_forest`, `score_xgboost` | pre-computed scores shipped with the file. **Not used**: the training script drops them and trains its own models |
| `fraude` | target: 1 = fraud **known so far** |
| `statut_etiquette` | Normale, Fraude confirmée, En cours d'enquête (dropped before training) |
| `type_fraude_connu` | fraud type when confirmed (dropped before training: it would leak the answer) |
| `perte_potentielle_eur` | amount lost if the fraud goes through (dropped before training) |

## What to know before training

- **Very imbalanced:** 271 known frauds out of 20,098 (1.35 %). A model that never flags anything already reaches 98.65 % accuracy, so look at recall, precision and the false-positive rate.
- **Late labels:** 35 frauds from late December are still "En cours d'enquête" and labelled 0.
- **Dirty data:** 692 `pays_ip`, 385 `age_client` and 314 `anciennete_compte_mois` missing; 60 duplicated rows (export bug, only the identifier differs).
- **Six fraud families:** card testing, stolen card, account takeover, a December phishing wave, cards stolen at a hacked merchant, and friendly fraud (a customer disputing a purchase they really made).
