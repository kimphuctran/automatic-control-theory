# Théorie de la commande automatique

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

**[Anglais · PDF · 133 pages](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf)** · **[Vietnamien · PDF · 141 pages](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)**

[Explorer les travaux pratiques](https://kimphuctran.github.io/automatic-control-theory/?lang=fr) · [Simulateur de stabilité](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=fr) · [Télécharger les TP](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Faites une prédiction, lancez la simulation et modifiez une hypothèse. Dans votre compte rendu, distinguez démonstration, vérification numérique et observation.

## Enseignement, rédaction et révision du manuel

Ces cours s’inscrivent dans les enseignements que j’ai élaborés de 2009 à août 2018, avant de rejoindre l’ENSAIT en septembre 2018. Après avoir enseigné la commande des systèmes et l’automatisation industrielle au Vietnam, j’ai enseigné Python et l’apprentissage automatique à l’Université Bretagne Sud. [Bilan des enseignements, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Premières notes de cours**

En 2009, alors que j’enseignais à l’université Phan Chau Trinh, dans la province de Quang Nam au Vietnam, j’ai rédigé mes premières notes pour le cours *Lý thuyết điều khiển tự động* (Théorie de la commande automatique).

**2009–2012 · Enseignement**

J’ai assuré ce cours de 2009 à 2012. Une question d’automatique classique traverse encore le manuel. Comment savoir si un système dont la réponse paraît satisfaisante restera stable lorsque le gain, la charge ou la période d’échantillonnage change ?

**2018–2024 · De l’automatique au calcul scientifique**

En 2018, j’ai rejoint l’ENSAIT à l’Université de Lille. Dans mes cours en cycle ingénieur, les élèves utilisent Python et l’apprentissage automatique pour prendre des décisions de production et de gestion des stocks. À Lille, j’enseigne *Machine Learning with Python* à l’école doctorale MADIS depuis 2023 et *Using Python for Research* à l’école doctorale ENGSYS depuis 2024.

**Décembre 2026 · Révision et enrichissement du manuscrit en anglais**

Le manuel anglais développe le cours en 25 chapitres. Il aborde la commande optimale et sous contraintes, les expériences en Python, l’apprentissage automatique et l’apprentissage par renforcement. Les étudiants étudient la stabilité de chaque nouvelle loi de commande. Les cinq derniers chapitres portent sur les robots industriels, les usines intelligentes, les véhicules autonomes, l’équilibre des robots humanoïdes et les chaînes logistiques.

Le travail éditorial a harmonisé les notations, les exemples numériques et les exercices. Chaque chapitre est accompagné d’un script Python et d’un carnet Jupyter. Les guides de travaux pratiques sont disponibles en anglais, français, néerlandais et vietnamien.

L’édition vietnamienne de 2026 reprend les 25 chapitres et les 100 exercices, avec des figures et des explications en vietnamien. Les deux éditions utilisent les mêmes programmes Python.

[Parcours d’enseignement](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Vérification des 25 scripts](https://github.com/kimphuctran/automatic-control-theory/actions/runs/51967839929)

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
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Régulation thermique** · Quand les pertes augmentent de 4 W, de combien chaque température d’équilibre varie-t-elle ? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Boucle de retour** · Quelle entrée d’essai révèle une inversion du signe du bruit de mesure dans l’équation de sortie ? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Zéros et dépassement** · Comment le déplacement du zéro de −4 à +4 modifie-t-il le mouvement initial ? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Lieu des racines** · Combien de pôles passent dans le demi-plan droit lorsque K passe de 5,9 à 6,1 ? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=25) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=28) | **Nyquist et retard** · Quel retard annule la marge de phase à la pulsation de coupure à 0 dB ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=30) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=33) | **Saturation de l’intégrateur** · Pourquoi le régulateur PI classique maintient-il la pleine puissance après la baisse de consigne à 12 s ? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=36) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=39) | **Placement de pôles** · Comment évolue la force maximale en valeur absolue quand les pôles passent de −3 et −2 à −6 et −4 ? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=40) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=44) | **Échantillonnage et stabilité** · Pourquoi le comportement du chariot change-t-il entre les périodes d’échantillonnage de 0,35 s et de 0,45 s ? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=44) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=49) | **Estimation de la vitesse** · De combien le filtre de Kalman réduit-il la racine de l’erreur quadratique moyenne sur la vitesse par rapport aux différences arrière ? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=54) | **Analyse locale de Lyapunov** · Pour un rayon de 1,5, quelle borne de décroissance de la fonction de Lyapunov déduit-on de la matrice P ? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=59) | **Retour optimal** · Quel écart sépare le coût minimal sur la grille de gains de la solution de Riccati ? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=64) | **Commande prédictive sous contraintes** · En partant de l’état 3, pourquoi les quatre commandes de la première séquence optimale valent-elles −1 ? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=70) | **Régulation thermique numérique** · Pour une période d’échantillonnage de 1 s, quel gain place le pôle discret en −1 ? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=68) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=75) | **Grilles de fréquences** · Un retard de 0,45 s dépasse-t-il le premier retard critique calculé à partir de la marge de phase ? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=72) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **Commande prédictive avec CVXPY** · Pourquoi une séquence de quatre commandes est-elle réalisable depuis 3 mais pas depuis 3,5 ? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=77) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=84) | **Identification de systèmes** · Comment le passage de l’amplitude d’excitation de 0 à 0,3 modifie-t-il le rang de la matrice de données et l’erreur de validation ? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=81) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Retour par réseau de neurones** · Comment le pôle local évolue-t-il si la constante de Lipschitz de la correction est majorée par 0,35 ? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=85) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Itération sur les politiques** · Avec un gain initial de 0,3, quel écart reste-t-il entre le gain appris et le gain LQR après six mises à jour ? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=89) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=97) | **Systèmes à commutation** · Comment le rayon spectral du produit sur deux pas évolue-t-il quand le coefficient hors diagonale passe de 0,4 à 0,8 ? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=93) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Filtrage des commandes** · Pour des perturbations bornées en valeur absolue par 0,08, quel est l’effet d’un facteur de contraction de 0,8 sur la valeur absolue de l’état final ? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=98) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Frottement d’une articulation robotique** · Pourquoi la compensation du frottement estimé augmente-t-elle l’énergie de l’articulation en l’absence de limitation ? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=103) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Ordonnancement en usine** · Comment la norme de l’erreur évolue-t-elle si chaque mode d’ordonnancement est maintenu pendant trois périodes ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=108) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Suivi de trajectoire d’un véhicule** · Pour un déplacement de 3 m par échantillon, quel effet un retard d’image d’un pas a-t-il sur le rayon spectral ? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=113) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Équilibre d’un robot humanoïde** · Avec une portée de 0,30 m, pourquoi les écarts initiaux de 0,20 m et de 0,21 m conduisent-ils à des résultats différents ? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=118) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Réapprovisionnement** · Comment la variance des commandes évolue-t-elle quand on remplace une prévision nulle par la prévision issue du modèle ajusté ? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
