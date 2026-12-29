# Théorie de la commande automatique

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[**Kim Phuc Tran**](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Édition étudiante en anglais (251 pages)** · [Lire en ligne](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf) · [Télécharger le PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Automatic_Control_Theory_Student.pdf)
- **Édition étudiante en vietnamien (259 pages)** · [Lire en ligne](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Télécharger le PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)

[Explorer les travaux pratiques](https://kimphuctran.github.io/automatic-control-theory/?lang=fr) · [Simulateur de stabilité](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=fr) · [Télécharger les TP](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Faites une prédiction, lancez la simulation et modifiez une hypothèse. Dans votre compte rendu, distinguez démonstration, vérification numérique et observation.

## Commande des robots · 21 / 24

Prolongement des TP 21 et 24. Modifiez la période, la charge et la limite de couple d’un bras de manutention. Testez ensuite la récupération de l’équilibre lorsque chaque pas dure 10 ms de plus. Comparez les pôles locaux à la simulation avec saturation et déterminez la frontière du bassin d’attraction.

[**Bras industriel**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=fr&case=arm) · [**Équilibre humanoïde**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=fr&case=humanoid)  
Cours · [PDF EN](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_EN.pdf) · [PDF VI](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_VI.pdf) · [Python](robotics/robot_control.py) · [Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/robotics/Robot_Control.ipynb) · [Jupyter](robotics/Robot_Control.ipynb)

## Enseignement, rédaction et révision du manuel

De 2009 à 2018, j’ai enseigné les matières suivantes à l’université Phan Chau Trinh (PCT) et à l’université Dong A (UDA).

- Mathématiques pour l’ingénieur
- Théorie des circuits
- Théorie de la commande automatique
- Dispositifs de commande automatique dans l’industrie
- Traitement numérique du signal et télécommunications (y compris la théorie de l’information)

**2009 · Premières notes de cours**

En 2009, j’ai rédigé mes premières notes pour le cours de *Théorie de la commande automatique*.

**2009–2012 · Enseignement**

J’ai assuré ce cours de 2009 à 2012. Une question d’automatique classique traverse encore le manuel. Comment savoir si un système dont la réponse paraît satisfaisante restera stable lorsque le gain, la charge ou la période d’échantillonnage change ?

**2014–2018 · Révision et achèvement du cours**

De 2014 à août 2018, j’ai révisé et achevé les supports pédagogiques fondamentaux du cours.

**Décembre 2026 · Dernière révision, mises à jour ciblées et diffusion publique**

En décembre 2026, j’ai révisé le manuscrit, actualisé plusieurs exemples et publié les versions anglaise et vietnamienne du manuel.

Les deux éditions comportent 40 chapitres et 160 exercices. Elles partagent les mêmes programmes et 40 carnets Jupyter.

J’ai élaboré les fondements de ce cours de 2009 à août 2018 et les ai publiés après de légères corrections. Les nouveaux chapitres prolongent ce travail par des études de conception et des expériences numériques.

**31–35 · Commande numérique et prédictive**  
Transformée en Z et mémoire · Placement de pôles RST · PID numérique et quantification · De la variance minimale à la MPC · MPC multivariable sans erreur statique

**36–40 · Commande floue, modes glissants et robustesse**  
Commande floue de Mamdani · Stabilité de Takagi–Sugeno · Commande par mode glissant · Mode glissant échantillonné et super-twisting · MPC à tubes et erreurs bornées

[Pôles et retard](https://kimphuctran.github.io/automatic-control-theory/digital.html?lang=fr)


## Perspectives de recherche

Les nouveaux chapitres de recherche et les expériences Python rendent compte de mes travaux ultérieurs. La sixième partie relie les limites des actionneurs, la surveillance statistique des procédés et la commande décentralisée à Human-Centered Learning Mechanics (HCLM). Une politique ramène le nombre d’erreurs de 78 à 45 mais introduit six erreurs en visibilité réduite. Dans quelles conditions peut-on l’adopter ?

**La prochaine boucle de rétroaction** · [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=234) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=241)

Dans le texte de clôture, je retrace le chemin qui mène des erreurs de mesure et des cartes de contrôle aux mises à jour que les ingénieurs peuvent évaluer, limiter ou suspendre.

Projets de recherche  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Parcours d’enseignement](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Exécuter les 40 expériences](run_all.py)

## Expériences avec Python

Utilisez Python 3.12. Extrayez l’archive et ouvrez un terminal dans le dossier contenant le fichier des dépendances. Créez et activez un environnement virtuel. Exécutez les commandes suivantes.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Chaque script enregistre un PDF dans le dossier figures. Pour ouvrir les carnets, installez et lancez JupyterLab avec les deux dernières commandes dans le même environnement. Les données sont simulées. Les programmes ne pilotent aucun actionneur réel.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | PDF | Question | Code | Carnet |
|---|---|---|---|---|
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=10) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=10) | **Régulation thermique** · Quand les pertes augmentent de 4 W, de combien chaque température d’équilibre varie-t-elle ? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=14) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=14) | **Boucle de retour** · Quelle entrée d’essai révèle une inversion du signe du bruit de mesure dans l’équation de sortie ? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=19) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=19) | **Zéros et dépassement** · Comment le déplacement du zéro de −4 à +4 modifie-t-il le mouvement initial ? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=23) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=24) | **Lieu des racines** · Combien de pôles passent dans le demi-plan droit lorsque K passe de 5,9 à 6,1 ? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=28) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=30) | **Nyquist et retard** · Quel retard annule la marge de phase à la pulsation de coupure à 0 dB ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=33) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=35) | **Saturation de l’intégrateur** · Pourquoi le régulateur PI classique maintient-il la pleine puissance après la baisse de consigne à 12 s ? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=39) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=41) | **Placement de pôles** · Comment évolue la force maximale en valeur absolue quand les pôles passent de −3 et −2 à −6 et −4 ? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=43) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=46) | **Échantillonnage et stabilité** · Pourquoi le comportement du chariot change-t-il entre les périodes d’échantillonnage de 0,35 s et de 0,45 s ? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=51) | **Estimation de la vitesse** · De combien le filtre de Kalman réduit-il la racine de l’erreur quadratique moyenne sur la vitesse par rapport aux différences arrière ? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=56) | **Analyse locale de Lyapunov** · Pour un rayon de 1,5, quelle borne de décroissance de la fonction de Lyapunov déduit-on de la matrice P ? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=62) | **Retour optimal** · Quel écart sépare le coût minimal sur la grille de gains de la solution de Riccati ? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=67) | **Commande prédictive sous contraintes** · En partant de l’état 3, pourquoi les quatre commandes de la première séquence optimale valent-elles −1 ? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=69) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=74) | **Régulation thermique numérique** · Pour une période d’échantillonnage de 1 s, quel gain place le pôle discret en −1 ? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=74) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **Grilles de fréquences** · Un retard de 0,45 s dépasse-t-il le premier retard critique calculé à partir de la marge de phase ? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=78) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=83) | **Commande prédictive avec CVXPY** · Pourquoi une séquence de quatre commandes est-elle réalisable depuis 3 mais pas depuis 3,5 ? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=83) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Identification de systèmes** · Comment le passage de l’amplitude d’excitation de 0 à 0,3 modifie-t-il le rang de la matrice de données et l’erreur de validation ? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=87) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Retour par réseau de neurones** · Comment le pôle local évolue-t-il si la constante de Lipschitz de la correction est majorée par 0,35 ? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=91) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=96) | **Itération sur les politiques** · Avec un gain initial de 0,3, quel écart reste-t-il entre le gain appris et le gain LQR après six mises à jour ? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=95) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Systèmes à commutation** · Comment le rayon spectral du produit sur deux pas évolue-t-il quand le coefficient hors diagonale passe de 0,4 à 0,8 ? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=100) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Filtrage des commandes** · Pour des perturbations bornées en valeur absolue par 0,08, quel est l’effet d’un facteur de contraction de 0,8 sur la valeur absolue de l’état final ? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=105) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Frottement d’une articulation robotique** · Pourquoi la compensation du frottement estimé augmente-t-elle l’énergie de l’articulation en l’absence de limitation ? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=110) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Ordonnancement en usine** · Comment la norme de l’erreur évolue-t-elle si chaque mode d’ordonnancement est maintenu pendant trois périodes ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=115) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Suivi de trajectoire d’un véhicule** · Pour un déplacement de 3 m par échantillon, quel effet un retard d’image d’un pas a-t-il sur le rayon spectral ? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=120) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Équilibre d’un robot humanoïde** · Avec une portée de 0,30 m, pourquoi les écarts initiaux de 0,20 m et de 0,21 m conduisent-ils à des résultats différents ? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=125) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=131) | **Réapprovisionnement** · Comment la variance des commandes évolue-t-elle quand on remplace une prévision nulle par la prévision issue du modèle ajusté ? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=131) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=137) | **Séchage sous contrainte de temps** · Une réserve de débit sur la vanne de pulvérisation aide-t-elle à sécher le tissu en cinq pas ? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=138) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=144) | **Surveillance en boucle fermée** · Des mesures identiques peuvent-elles masquer un écart de température de 1 K entre deux échantillons ? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=145) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=151) | **Commande décentralisée** · Pourquoi éloigner une pièce de sa cible pour aider le poste suivant ? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=152) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=158) | **HCLM et stabilité** · Comment une mise à jour qui réduit la perte peut-elle rapprocher les pôles de la limite de stabilité en présence de retard ? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=158) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=164) | **Justifier l’autonomie** · Accepteriez-vous de passer de 78 à 45 erreurs si six nouvelles erreurs surviennent en visibilité réduite ? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
| 31 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=165) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=172) | **Transformée en Z et mémoire** · Pourquoi la mesure filtrée peut-elle culminer un échantillon après la fin d’une impulsion ? | [Python](labs/lab31.py) | [Jupyter](notebooks/notebook31.ipynb) |
| 32 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=173) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=180) | **Placement de pôles RST** · Que deviennent les pôles imposés si le processeur ajoute un retard d’un pas ? | [Python](labs/lab32.py) | [Jupyter](notebooks/notebook32.ipynb) |
| 33 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=181) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=188) | **PID numérique et quantification** · Pourquoi la sortie se stabilise-t-elle à 0,40 alors que la commande admet 0,45 ? | [Python](labs/lab33.py) | [Jupyter](notebooks/notebook33.ipynb) |
| 34 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=187) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=194) | **De la variance minimale à la MPC** · Comment la limite de variation de la commande modifie-t-elle les deux premières décisions ? | [Python](labs/lab34.py) | [Jupyter](notebooks/notebook34.ipynb) |
| 35 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=194) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=201) | **MPC multivariable sans erreur statique** · Comment annuler l’erreur statique de deux boucles qui partagent leurs actionneurs ? | [Python](labs/lab35.py) | [Jupyter](notebooks/notebook35.ipynb) |
| 36 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=201) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=208) | **Commande floue de Mamdani** · Comment le recouvrement des règles et la défuzzification modifient-ils la commande près de l’équilibre ? | [Python](labs/lab36.py) | [Jupyter](notebooks/notebook36.ipynb) |
| 37 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=208) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=215) | **Stabilité de Takagi–Sugeno** · Quels termes croisés faut-il vérifier dans le test de Lyapunov commun à deux lois interpolées ? | [Python](labs/lab37.py) | [Jupyter](notebooks/notebook37.ipynb) |
| 38 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=214) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=221) | **Commande par mode glissant** · Quelle borne sur la perturbation garantit la convergence vers la surface de glissement ? | [Python](labs/lab38.py) | [Jupyter](notebooks/notebook38.ipynb) |
| 39 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=221) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=228) | **Mode glissant échantillonné et super-twisting** · Quelle garantie subsiste si la commande est maintenue entre deux mesures ? | [Python](labs/lab39.py) | [Jupyter](notebooks/notebook39.ipynb) |
| 40 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=228) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=235) | **MPC à tubes et erreurs bornées** · Comparez les commandes PI, floue, glissante et prédictive sur un même actionneur à 41 niveaux. Quelles limites pouvez-vous garantir ? | [Python](labs/lab40.py) | [Jupyter](notebooks/notebook40.ipynb) |
