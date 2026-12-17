# Kick-off meeting presentation (in French)

Interactive pitch for the FinSecure Bank kick-off meeting (BC01, UTT, 18 December 2026), presented by Darickson GBAGUIDI (technical part) and Pierre-Louis Thenaisy (project management).

| File | Content |
|---|---|
| `index.html` | the presentation: one self-contained page, 11 full-screen scenes, works offline |
| `Script_pitch_8min.md` | what each speaker says, scene by scene (8 minutes, with questions for the audience) |
| `cover.png`, `demo.png` | screenshots |

**Open it:** download `index.html` and open it in a browser. ← → or Space to move between scenes, **N** to show the speaker notes with a timer.

<p align="center"><img src="cover.png" width="49%" alt="Cover scene"> <img src="demo.png" width="49%" alt="Live demo scene"></p>

## Where the figures come from

All model figures come from the code of this repository (`finsecure_advanced_version_2.py`), unchanged: same columns dropped, same missing-value handling, same scaling and one-hot encoding, same four models with default settings.
To score **every** transaction of the quarter, each model is evaluated with 5-fold stratified cross-validation (every transaction is scored by a model that did not see it during training) on `../data/transactions_finsecure_T4_2026.csv`, against the `fraude` label.

| Model (threshold 0.20) | ROC-AUC | Recall | Precision | Accuracy | Alerts |
|---|---|---|---|---|---|
| **Random Forest** | **0.969** | **86 %** | **82 %** | 99.6 % | 286 |
| Logistic regression | 0.951 | 69 % | 75 % | 99.3 % | 251 |
| Decision tree | 0.832 | 67 % | 67 % | 99.1 % | 270 |
| KNN | 0.901 | 81 % | 41 % | 98.2 % | 533 |

Recommended setting (Random Forest, alert from 0.20, block from 0.50): **234 of 271 frauds stopped (86 %)**, **€91,518** of €100,365 losses avoided, **52 false alerts** out of 19,827 legitimate payments (0.26 %), of which 17 blocked.

The live demo replays the 20,098 transactions with these Random Forest probabilities; the other three models and both thresholds can be switched on screen.

Known blind spots shown in the presentation: friendly fraud (0 of 23 detected), the December phishing wave (22 of 35), and more false alerts during the holidays.
