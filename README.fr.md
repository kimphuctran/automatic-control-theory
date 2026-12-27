# Théorie de la commande automatique

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Édition étudiante en anglais (177 pages)** · [Lire en ligne](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf) · [Télécharger le PDF](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Automatic_Control_Theory_Student.pdf)
- **Édition étudiante en vietnamien (185 pages)** · [Lire en ligne](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Télécharger le PDF](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)

[Explorer les travaux pratiques](https://kimphuctran.github.io/automatic-control-theory/?lang=fr) · [Simulateur de stabilité](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=fr) · [Télécharger les TP](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Faites une prédiction, lancez la simulation et modifiez une hypothèse. Dans votre compte rendu, distinguez démonstration, vérification numérique et observation.

## Enseignement, rédaction et révision du manuel

Ces cours s’inscrivent dans les enseignements que j’ai élaborés de 2009 à août 2018, avant de rejoindre l’ENSAIT en septembre 2018. Après avoir enseigné la commande des systèmes et l’automatisation industrielle au Vietnam, j’ai enseigné Python et l’apprentissage automatique à l’Université Bretagne Sud. [Bilan des enseignements, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Premières notes de cours**

En 2009, alors que j’enseignais à l’université Phan Chau Trinh, dans la province de Quang Nam au Vietnam, j’ai rédigé mes premières notes pour le cours *Lý thuyết điều khiển tự động* (Théorie de la commande automatique).

**2009–2012 · Enseignement**

J’ai assuré ce cours de 2009 à 2012. Une question d’automatique classique traverse encore le manuel. Comment savoir si un système dont la réponse paraît satisfaisante restera stable lorsque le gain, la charge ou la période d’échantillonnage change ?

**2014–2018 · Révision et achèvement du cours**

Entre 2014 et 2018, j’ai révisé et achevé les supports pédagogiques fondamentaux du cours.

**2018–2024 · De l’automatique au calcul scientifique**

En 2018, j’ai rejoint l’ENSAIT à l’Université de Lille. Dans mes cours en cycle ingénieur, les élèves utilisent Python et l’apprentissage automatique pour prendre des décisions de production et de gestion des stocks. À Lille, j’enseigne *Machine Learning with Python* à l’école doctorale MADIS depuis 2023 et *Using Python for Research* à l’école doctorale ENGSYS depuis 2024.

**Décembre 2026 · Dernière révision, mises à jour ciblées et diffusion publique**

En décembre 2026, j’ai apporté les dernières retouches éditoriales, actualisé certains exemples à la lumière des connaissances actuelles et rendu publiques les deux éditions destinées aux étudiants. Les expériences en Python, les applications de l’IA et les chapitres de recherche sur HCLM relèvent de cette édition.

Les deux éditions comportent 30 chapitres et 120 exercices. Elles partagent les mêmes programmes et 30 carnets Jupyter.

## Perspectives de recherche

Les nouveaux chapitres de recherche et les expériences Python rendent compte de mes travaux ultérieurs. La sixième partie relie les limites des actionneurs, la surveillance statistique des procédés et la commande décentralisée à Human-Centered Learning Mechanics (HCLM). Une politique ramène le nombre d’erreurs de 78 à 45 mais introduit six erreurs en visibilité réduite. Dans quelles conditions peut-on l’adopter ?

**La prochaine boucle de rétroaction** · [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=162) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=169)

Dans le texte de clôture, je retrace le chemin qui mène des erreurs de mesure et des cartes de contrôle aux mises à jour que les ingénieurs peuvent évaluer, limiter ou suspendre.

Projets de recherche  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Parcours d’enseignement](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Exécuter les 30 expériences](run_all.py)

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
| 01 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Régulation thermique** · Quand les pertes augmentent de 4 W, de combien chaque température d’équilibre varie-t-elle ? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Boucle de retour** · Quelle entrée d’essai révèle une inversion du signe du bruit de mesure dans l’équation de sortie ? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Zéros et dépassement** · Comment le déplacement du zéro de −4 à +4 modifie-t-il le mouvement initial ? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Lieu des racines** · Combien de pôles passent dans le demi-plan droit lorsque K passe de 5,9 à 6,1 ? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=26) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=29) | **Nyquist et retard** · Quel retard annule la marge de phase à la pulsation de coupure à 0 dB ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=31) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=34) | **Saturation de l’intégrateur** · Pourquoi le régulateur PI classique maintient-il la pleine puissance après la baisse de consigne à 12 s ? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=37) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=40) | **Placement de pôles** · Comment évolue la force maximale en valeur absolue quand les pôles passent de −3 et −2 à −6 et −4 ? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=41) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=45) | **Échantillonnage et stabilité** · Pourquoi le comportement du chariot change-t-il entre les périodes d’échantillonnage de 0,35 s et de 0,45 s ? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=46) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=50) | **Estimation de la vitesse** · De combien le filtre de Kalman réduit-il la racine de l’erreur quadratique moyenne sur la vitesse par rapport aux différences arrière ? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=50) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=55) | **Analyse locale de Lyapunov** · Pour un rayon de 1,5, quelle borne de décroissance de la fonction de Lyapunov déduit-on de la matrice P ? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=55) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=61) | **Retour optimal** · Quel écart sépare le coût minimal sur la grille de gains de la solution de Riccati ? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=60) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=66) | **Commande prédictive sous contraintes** · En partant de l’état 3, pourquoi les quatre commandes de la première séquence optimale valent-elles −1 ? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=66) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=72) | **Régulation thermique numérique** · Pour une période d’échantillonnage de 1 s, quel gain place le pôle discret en −1 ? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=71) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=77) | **Grilles de fréquences** · Un retard de 0,45 s dépasse-t-il le premier retard critique calculé à partir de la marge de phase ? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=75) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=81) | **Commande prédictive avec CVXPY** · Pourquoi une séquence de quatre commandes est-elle réalisable depuis 3 mais pas depuis 3,5 ? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=80) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=86) | **Identification de systèmes** · Comment le passage de l’amplitude d’excitation de 0 à 0,3 modifie-t-il le rang de la matrice de données et l’erreur de validation ? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=84) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=90) | **Retour par réseau de neurones** · Comment le pôle local évolue-t-il si la constante de Lipschitz de la correction est majorée par 0,35 ? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=88) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=94) | **Itération sur les politiques** · Avec un gain initial de 0,3, quel écart reste-t-il entre le gain appris et le gain LQR après six mises à jour ? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=92) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=99) | **Systèmes à commutation** · Comment le rayon spectral du produit sur deux pas évolue-t-il quand le coefficient hors diagonale passe de 0,4 à 0,8 ? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=97) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=104) | **Filtrage des commandes** · Pour des perturbations bornées en valeur absolue par 0,08, quel est l’effet d’un facteur de contraction de 0,8 sur la valeur absolue de l’état final ? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=102) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=109) | **Frottement d’une articulation robotique** · Pourquoi la compensation du frottement estimé augmente-t-elle l’énergie de l’articulation en l’absence de limitation ? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=107) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=114) | **Ordonnancement en usine** · Comment la norme de l’erreur évolue-t-elle si chaque mode d’ordonnancement est maintenu pendant trois périodes ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=112) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=119) | **Suivi de trajectoire d’un véhicule** · Pour un déplacement de 3 m par échantillon, quel effet un retard d’image d’un pas a-t-il sur le rayon spectral ? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=117) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=124) | **Équilibre d’un robot humanoïde** · Avec une portée de 0,30 m, pourquoi les écarts initiaux de 0,20 m et de 0,21 m conduisent-ils à des résultats différents ? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=122) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=129) | **Réapprovisionnement** · Comment la variance des commandes évolue-t-elle quand on remplace une prévision nulle par la prévision issue du modèle ajusté ? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=128) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=135) | **Séchage sous contrainte de temps** · Une réserve de débit sur la vanne de pulvérisation aide-t-elle à sécher le tissu en cinq pas ? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=135) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=142) | **Surveillance en boucle fermée** · Des mesures identiques peuvent-elles masquer un écart de température de 1 K entre deux échantillons ? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=142) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=149) | **Commande décentralisée** · Pourquoi éloigner une pièce de sa cible pour aider le poste suivant ? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=149) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=156) | **HCLM et stabilité** · Comment une mise à jour qui réduit la perte peut-elle rapprocher les pôles de la limite de stabilité en présence de retard ? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=155) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=162) | **Justifier l’autonomie** · Accepteriez-vous de passer de 78 à 45 erreurs si six nouvelles erreurs surviennent en visibilité réduite ? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
