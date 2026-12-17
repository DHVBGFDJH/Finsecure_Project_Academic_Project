# Pitch FinSecure Bank : le texte à dire (8 minutes)

Réunion de lancement du 18 décembre 2026 · Darickson Gbaguidi (partie technique) et Pierre-Louis Thenaisy (partie management).
Chiffres calculés sur les 20 098 transactions du 4e trimestre avec les 4 modèles du code de Darickson (validation croisée en 5 parties, seuil d’alerte 0,20). Dans le pitch, la touche **N** ouvre ce texte avec un chronomètre. Les ❓ sont des questions posées au public : laisser quelques secondes pour répondre.

Répartition : Pierre-Louis 4:15, Darickson 3:45, total 8:00.

## 1. Ouverture · 0:35 (fin visée à 0:35)

**Pierre-Louis** (0:35) : Bonjour à tous, et merci de nous recevoir. Pierre-Louis Thenaisy, et voici Darickson Gbaguidi : nous allons construire avec vous votre nouveau système antifraude. Notre promesse tient en une phrase : bloquer le voleur, pas le client. Regardez cette carte : un nouveau téléphone, un mot de passe changé la veille, un achat de 404,01 euros à 17 h. Note de risque : 97 sur 100. Paiement bloqué, client prévenu. En huit minutes, voici comment nous allons y arriver.

## 2. L’enjeu · 0:45 (fin visée à 1:20)

**Pierre-Louis** (0:45) : Commençons par l’enjeu. Sur le dernier trimestre, vos données comptent 271 fraudes confirmées, pour 100 365 euros en jeu : 370 euros en moyenne par fraude, que la banque rembourse. Et 35 autres sont encore en enquête. Derrière chaque fraude, il y a aussi un client qui doute, et parfois qui part. Et votre système actuel repose sur des règles fixes, que les fraudeurs ont appris à contourner. [Pause] ❓ Question pour vous : selon vous, qu’est-ce qui coûte le plus cher à FinSecure Bank : une fraude qui passe, ou un bon client bloqué à tort ? [Laisser répondre] Gardez votre réponse en tête : c’est elle qui fixera nos réglages.

## 3. Les données · 0:50 (fin visée à 2:10)

**Darickson** (0:50) : Côté données, nous avons travaillé sur 20 098 transactions du quatrième trimestre, près de 4 000 clients et 29 colonnes, dont 18 variables utiles au modèle : profil, canal, marchand, appareil, pays de connexion, authentification 3-D Secure. Premier constat technique : les classes sont très déséquilibrées, à peine 1,3 % de fraudes. Deuxième constat : il n’y a pas une fraude, mais six familles, du test de carte à moins d’un euro jusqu’à la prise de contrôle de compte. Enfin, les données sont imparfaites : 692 pays de connexion manquants, 60 doublons d’export, et 35 fraudes encore en cours d’enquête, donc étiquetées normales pour l’instant. Je remplis les valeurs manquantes, je retire les doublons, puis je mets les variables à la même échelle et j’encode les catégories avant tout entraînement.

## 4. Les signaux · 0:45 (fin visée à 2:55)

**Darickson** (0:45) : Quelles variables trahissent une fraude ? Le rapport entre le montant et le panier habituel du client passe de 1,8 à 6,2. Un nouvel appareil apparaît dans 49 % des fraudes, contre 4 % des paiements normaux. Un mot de passe changé récemment est près de quatorze fois plus fréquent. À l’inverse, l’échec du 3-D Secure n’apporte rien : 7 % dans les deux cas. C’est pour ça qu’on n’écrit pas de règles à la main : le modèle apprend lui-même quelles variables comptent, et comment elles se combinent.

## 5. Quatre modèles · 0:55 (fin visée à 3:50)

**Darickson** (0:55) : J’ai entraîné et comparé quatre modèles : régression logistique, arbre de décision, KNN et Random Forest. Je les compare au même seuil, 0,20, et sur l’AUC, qui mesure à quel point un modèle sépare les fraudes des paiements normaux. Le piège, c’est l’exactitude : un système qui ne détecte rien a déjà 98,7 % d’exactitude, donc tous mes modèles sont au-dessus de 98 %, et ça ne départage rien. Ce qui compte, c’est le rappel et la précision. Le KNN trouve 81 % des fraudes, mais 59 % de ses alertes sont fausses. La régression logistique est précise, mais n’en trouve que 69 %. Le Random Forest gagne sur tout : AUC de 0,97, 86 % des fraudes trouvées, et 82 % de ses alertes sont justes. [Pause] ❓ Question pour vous : si vous deviez choisir maintenant, lequel prendriez-vous ?

## 6. Démo en direct · 1:10 (fin visée à 5:00)

**Darickson** (0:35) : Voici la démonstration : les 20 098 transactions du trimestre, rejouées dans l’ordre, en accéléré. Chaque paiement reçoit la probabilité de fraude donnée par mon Random Forest. Sous 0,20, il est accepté. Dès 0,20, c’est mon seuil d’alerte : le client confirme dans son appli. Au-dessus de 0,50, le modèle est presque sûr : le paiement est bloqué et vérifié par un analyste. Les carrés rouges sont les vraies fraudes. Vous pouvez changer de modèle en haut à droite, et régler les seuils.

**Pierre-Louis** (0:35) : Ce qu’il faut retenir pour la banque : 86 % des fraudes arrêtées, soit 91 518 euros de pertes évitées sur le trimestre. Et 99,7 % de vos clients honnêtes ne voient rien : seulement 52 paiements honnêtes dérangés sur près de 20 000, dont 17 bloqués, qu’un analyste libère. Les seuils, c’est vous qui les choisirez : plus de sécurité, ou moins de gêne. C’est une décision métier, pas technique.

## 7. Les angles morts · 1:00 (fin visée à 6:00)

**Darickson** (0:40) : Maintenant, les angles morts, parce qu’un bon partenaire vous les montre. Les cartes volées, les tests de carte et les prises de contrôle sont arrêtés à 100 %. Mais deux familles résistent. Les fraudes amicales : 0 détectée sur 23, car c’est le vrai client qui paie, avec son téléphone, depuis chez lui. Et la vague d’hameçonnage qui commence le 8 décembre : seulement 22 sur 35 arrêtées. C’est une dérive des données : un type de fraude nouveau, que le modèle a peu vu. Enfin, pendant les fêtes, les fausses alertes montent : 39 clients dérangés sur les deux dernières semaines, contre moins d’un par semaine avant. [Pause] ❓ Question pour vous : à votre avis, pourquoi ces fraudes de décembre passent-elles sous le radar ?

**Pierre-Louis** (0:20) : La réponse : les victimes valident elles-mêmes le paiement, depuis leur propre téléphone. C’est pour cela que notre offre inclut un suivi mensuel avec réentraînement du modèle, et un « mode fêtes » pour les périodes d’achats inhabituels.

## 8. Recommandation · 0:45 (fin visée à 6:45)

**Pierre-Louis** (0:45) : Notre recommandation tient en quatre engagements. Un : le Random Forest de Darickson, au seuil de 0,20 : 86 % des fraudes arrêtées, pour 0,26 % de fausses alertes. Deux : trois réponses graduées, accepter, faire confirmer, bloquer, et jamais un blocage sans vérification humaine. Trois : un suivi mensuel, et un réentraînement dès qu’une nouvelle fraude apparaît. Quatre : un mode fêtes, avec des seuils ajustés pendant les pics d’achats. Et une limite à connaître : les fraudes amicales, quand un client conteste un achat qu’il a vraiment fait, ne se voient pas dans les données. Elles relèvent de votre procédure de contestation.

## 9. Le projet · 0:30 (fin visée à 7:15)

**Pierre-Louis** (0:30) : Côté calendrier, sept mois. En janvier, le cadrage et les données. En février et mars, la construction et les tests sur vos données. D’avril à juin, un pilote sans risque : le détecteur tourne à côté de votre système actuel, sans rien bloquer, et on compare. En juillet, il prend le relais, avec ce suivi mensuel.

## 10. Qui fait quoi · 0:25 (fin visée à 7:40)

**Pierre-Louis** (0:25) : Pour réussir, il nous faut de votre côté un sponsor, votre équipe antifraude et votre équipe données. Et quatre éléments : vos transactions sur douze mois, un interlocuteur antifraude, vos règles de blocage, et le coût réel d’une fraude ratée et d’un client bloqué à tort.

## 11. On lance ? · 0:20 (fin visée à 8:00)

**Pierre-Louis** (0:20) : Nous vous proposons donc de lancer le projet aujourd’hui, avec ce périmètre et ce calendrier. ❓ Question pour vous : quelle est votre plus grande crainte sur ce projet ? C’est par là que nous aimerions commencer la discussion.
